import os, sqlite3, csv, io
from datetime import date
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, g, Response, send_file
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config.update(SECRET_KEY=os.environ.get('SECRET_KEY', 'change-this-demo-secret'), DATABASE=os.environ.get('DATABASE_PATH', os.path.join(app.root_path, 'crm.db')))

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(app.config['DATABASE'])
        g.db.row_factory = sqlite3.Row
        g.db.execute('PRAGMA foreign_keys=ON')
    return g.db

@app.teardown_appcontext
def close_db(_error=None):
    db = g.pop('db', None)
    if db: db.close()

def add_column(db, table, definition):
    name = definition.split()[0]
    if name not in [r['name'] for r in db.execute(f'PRAGMA table_info({table})')]:
        db.execute(f'ALTER TABLE {table} ADD COLUMN {definition}')

def init_db():
    db = get_db()
    db.executescript('''
    CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL, role TEXT NOT NULL CHECK(role IN ('admin','sales')), active INTEGER NOT NULL DEFAULT 1);
    CREATE TABLE IF NOT EXISTS customers(id INTEGER PRIMARY KEY AUTOINCREMENT, customer_code TEXT UNIQUE, name TEXT NOT NULL, email TEXT, phone TEXT, company TEXT, address TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS leads(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, email TEXT, source TEXT, status TEXT NOT NULL DEFAULT 'New', created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS interactions(id INTEGER PRIMARY KEY AUTOINCREMENT, customer_id INTEGER, lead_id INTEGER, user_id INTEGER, interaction_type TEXT NOT NULL, notes TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(customer_id) REFERENCES customers(id) ON DELETE CASCADE, FOREIGN KEY(lead_id) REFERENCES leads(id) ON DELETE CASCADE, FOREIGN KEY(user_id) REFERENCES users(id));
    CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, due_date TEXT, priority TEXT NOT NULL DEFAULT 'Medium', status TEXT NOT NULL DEFAULT 'Pending', assignee_id INTEGER, customer_id INTEGER, lead_id INTEGER, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(assignee_id) REFERENCES users(id), FOREIGN KEY(customer_id) REFERENCES customers(id) ON DELETE SET NULL, FOREIGN KEY(lead_id) REFERENCES leads(id) ON DELETE SET NULL);
    CREATE TABLE IF NOT EXISTS opportunities(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, customer_id INTEGER, lead_id INTEGER, amount REAL NOT NULL DEFAULT 0, stage TEXT NOT NULL DEFAULT 'Prospecting', expected_close TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(customer_id) REFERENCES customers(id) ON DELETE SET NULL, FOREIGN KEY(lead_id) REFERENCES leads(id) ON DELETE SET NULL);
    CREATE TABLE IF NOT EXISTS audit_logs(id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, action TEXT NOT NULL, entity TEXT NOT NULL, entity_id INTEGER, details TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(user_id) REFERENCES users(id));
    ''')
    # Migrate databases created by the earlier MVP. Its interactions.customer_id
    # was NOT NULL, so rebuild that table to support lead-linked interactions.
    interaction_info = list(db.execute('PRAGMA table_info(interactions)'))
    customer_col = next((col for col in interaction_info if col['name'] == 'customer_id'), None)
    if customer_col and customer_col['notnull']:
        db.execute('ALTER TABLE interactions RENAME TO interactions_legacy')
        db.execute('''CREATE TABLE interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT, customer_id INTEGER, lead_id INTEGER,
            user_id INTEGER, interaction_type TEXT NOT NULL, notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(customer_id) REFERENCES customers(id) ON DELETE CASCADE,
            FOREIGN KEY(lead_id) REFERENCES leads(id) ON DELETE CASCADE,
            FOREIGN KEY(user_id) REFERENCES users(id))''')
        db.execute('''INSERT INTO interactions(id,customer_id,interaction_type,notes,created_at)
                      SELECT id,customer_id,interaction_type,notes,created_at FROM interactions_legacy''')
        db.execute('DROP TABLE interactions_legacy')
    add_column(db, 'users', 'active INTEGER NOT NULL DEFAULT 1')
    add_column(db, 'customers', 'customer_code TEXT')
    add_column(db, 'customers', 'address TEXT')
    add_column(db, 'leads', 'created_at TIMESTAMP')
    add_column(db, 'interactions', 'lead_id INTEGER REFERENCES leads(id) ON DELETE CASCADE')
    add_column(db, 'interactions', 'user_id INTEGER REFERENCES users(id)')
    add_column(db, 'tasks', 'assignee_id INTEGER REFERENCES users(id)')
    add_column(db, 'tasks', 'customer_id INTEGER REFERENCES customers(id) ON DELETE SET NULL')
    add_column(db, 'tasks', 'lead_id INTEGER REFERENCES leads(id) ON DELETE SET NULL')
    add_column(db, 'tasks', 'created_at TIMESTAMP')
    db.execute('CREATE UNIQUE INDEX IF NOT EXISTS idx_customer_code ON customers(customer_code) WHERE customer_code IS NOT NULL')
    if not db.execute("SELECT id FROM users WHERE username='admin'").fetchone():
        db.execute('INSERT INTO users(username,password_hash,role) VALUES(?,?,?)', ('admin', generate_password_hash('admin123'), 'admin'))
    db.commit()

@app.before_request
def ensure_database(): init_db()

def login_required(view):
    @wraps(view)
    def wrapped(*a, **kw):
        if 'user_id' not in session: return redirect(url_for('login'))
        return view(*a, **kw)
    return wrapped

def admin_required(view):
    @wraps(view)
    @login_required
    def wrapped(*a, **kw):
        if session.get('role') != 'admin': flash('Administrator access required.', 'danger'); return redirect(url_for('dashboard'))
        return view(*a, **kw)
    return wrapped

def audit(action, entity, entity_id=None, details=''):
    get_db().execute('INSERT INTO audit_logs(user_id,action,entity,entity_id,details) VALUES(?,?,?,?,?)', (session.get('user_id'), action, entity, entity_id, details))

def safe_redirect(endpoint): return redirect(url_for(endpoint))

@app.route('/')
def index(): return redirect(url_for('dashboard') if session.get('user_id') else url_for('login'))

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        u=get_db().execute('SELECT * FROM users WHERE username=? AND active=1', (request.form.get('username','').strip(),)).fetchone()
        if u and check_password_hash(u['password_hash'], request.form.get('password','')):
            session.clear(); session.update(user_id=u['id'], username=u['username'], role=u['role']); return redirect(url_for('dashboard'))
        flash('Invalid username or password.', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout(): session.clear(); return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    db=get_db(); stats={k:db.execute(q).fetchone()[0] for k,q in {'customers':'SELECT COUNT(*) FROM customers','leads':'SELECT COUNT(*) FROM leads','tasks':"SELECT COUNT(*) FROM tasks WHERE status!='Completed'",'interactions':'SELECT COUNT(*) FROM interactions','opportunities':'SELECT COUNT(*) FROM opportunities'}.items()}
    stats['overdue']=db.execute("SELECT COUNT(*) FROM tasks WHERE status!='Completed' AND due_date!='' AND due_date < ?",(date.today().isoformat(),)).fetchone()[0]
    return render_template('dashboard.html', stats=stats)

@app.route('/customers', methods=['GET','POST'])
@login_required
def customers():
    db=get_db()
    if request.method=='POST':
        name=request.form.get('name','').strip(); email=request.form.get('email','').strip().lower(); phone=request.form.get('phone','').strip(); code=request.form.get('customer_code','').strip() or None
        if not name: flash('Customer name is required.','danger')
        elif (email and db.execute('SELECT id FROM customers WHERE lower(email)=?',(email,)).fetchone()) or (phone and db.execute('SELECT id FROM customers WHERE phone=?',(phone,)).fetchone()): flash('A customer with this email or phone already exists.','danger')
        else:
            try:
                cur=db.execute('INSERT INTO customers(customer_code,name,email,phone,company,address) VALUES(?,?,?,?,?,?)',(code,name,email,phone,request.form.get('company','').strip(),request.form.get('address','').strip()))
                audit('CREATE','customer',cur.lastrowid,name); db.commit(); flash('Customer added.','success'); return redirect(url_for('customers'))
            except sqlite3.IntegrityError: flash('Customer ID already exists.','danger')
    q=request.args.get('q','').strip(); rows=db.execute('SELECT * FROM customers WHERE name LIKE ? OR company LIKE ? OR email LIKE ? OR phone LIKE ? ORDER BY id DESC',(f'%{q}%',)*4).fetchall()
    return render_template('customers.html', customers=rows, search=q)

@app.route('/customers/<int:cid>/edit',methods=['GET','POST'])
@login_required
def edit_customer(cid):
    db=get_db(); c=db.execute('SELECT * FROM customers WHERE id=?',(cid,)).fetchone()
    if not c: flash('Customer not found.','danger'); return redirect(url_for('customers'))
    if request.method=='POST':
        name=request.form.get('name','').strip(); email=request.form.get('email','').strip().lower(); phone=request.form.get('phone','').strip()
        duplicate=db.execute("SELECT id FROM customers WHERE id!=? AND ((?!='' AND lower(email)=?) OR (?!='' AND phone=?))",(cid,email,email,phone,phone)).fetchone()
        if not name or duplicate: flash('Name is required and email/phone must be unique.','danger')
        else:
            db.execute('UPDATE customers SET customer_code=?,name=?,email=?,phone=?,company=?,address=? WHERE id=?',(request.form.get('customer_code','').strip() or None,name,email,phone,request.form.get('company','').strip(),request.form.get('address','').strip(),cid)); audit('UPDATE','customer',cid,name); db.commit(); flash('Customer updated.','success'); return redirect(url_for('customers'))
    return render_template('edit_customer.html',customer=c)

@app.route('/customers/<int:cid>/delete',methods=['POST'])
@login_required
def delete_customer(cid):
    db=get_db(); db.execute('DELETE FROM customers WHERE id=?',(cid,)); audit('DELETE','customer',cid); db.commit(); flash('Customer deleted.','success'); return redirect(url_for('customers'))

@app.route('/customers/<int:cid>/interaction',methods=['POST'])
@login_required
def add_interaction(cid):
    db=get_db()
    if not db.execute('SELECT id FROM customers WHERE id=?',(cid,)).fetchone(): flash('Customer not found.','danger')
    else:
        cur=db.execute('INSERT INTO interactions(customer_id,user_id,interaction_type,notes) VALUES(?,?,?,?)',(cid,session['user_id'],request.form.get('interaction_type','Call'),request.form.get('notes','').strip())); audit('CREATE','interaction',cur.lastrowid,'customer '+str(cid)); db.commit(); flash('Interaction recorded.','success')
    return redirect(url_for('customers'))

@app.route('/interactions')
@login_required
def interactions():
    rows=get_db().execute('SELECT i.*,c.name customer,l.name lead,u.username FROM interactions i LEFT JOIN customers c ON c.id=i.customer_id LEFT JOIN leads l ON l.id=i.lead_id LEFT JOIN users u ON u.id=i.user_id ORDER BY i.id DESC').fetchall()
    return render_template('interactions.html',interactions=rows)

@app.route('/leads',methods=['GET','POST'])
@login_required
def leads():
    db=get_db()
    if request.method=='POST':
        name=request.form.get('name','').strip()
        if name:
            cur=db.execute('INSERT INTO leads(name,email,source,status) VALUES(?,?,?,?)',(name,request.form.get('email','').strip(),request.form.get('source','').strip(),'New')); audit('CREATE','lead',cur.lastrowid,name); db.commit(); flash('Lead added.','success'); return redirect(url_for('leads'))
        flash('Lead name is required.','danger')
    return render_template('leads.html',leads=db.execute('SELECT * FROM leads ORDER BY id DESC').fetchall())

@app.route('/leads/<int:lid>/status',methods=['POST'])
@login_required
def update_lead_status(lid):
    status=request.form.get('status'); allowed={'New','Contacted','Qualified','Lost'}
    if status not in allowed: flash('Invalid lead status.','danger')
    else:
        db=get_db(); db.execute('UPDATE leads SET status=? WHERE id=?',(status,lid)); audit('UPDATE','lead',lid,'status='+status); db.commit(); flash('Lead status updated.','success')
    return redirect(url_for('leads'))

@app.route('/leads/<int:lid>/interaction',methods=['POST'])
@login_required
def add_lead_interaction(lid):
    db=get_db()
    if db.execute('SELECT id FROM leads WHERE id=?',(lid,)).fetchone():
        cur=db.execute('INSERT INTO interactions(lead_id,user_id,interaction_type,notes) VALUES(?,?,?,?)',(lid,session['user_id'],request.form.get('interaction_type','Call'),request.form.get('notes','').strip())); audit('CREATE','interaction',cur.lastrowid,'lead '+str(lid)); db.commit(); flash('Lead interaction recorded.','success')
    return redirect(url_for('leads'))

@app.route('/leads/<int:lid>/convert',methods=['POST'])
@login_required
def convert_lead(lid):
    db=get_db(); lead=db.execute('SELECT * FROM leads WHERE id=?',(lid,)).fetchone()
    if lead:
        duplicate=lead['email'] and db.execute('SELECT id FROM customers WHERE lower(email)=lower(?)',(lead['email'],)).fetchone()
        if duplicate: flash('A customer with this email already exists; lead was not converted.','danger')
        else:
            cur=db.execute('INSERT INTO customers(name,email) VALUES(?,?)',(lead['name'],lead['email'])); db.execute('UPDATE interactions SET customer_id=?,lead_id=NULL WHERE lead_id=?',(cur.lastrowid,lid)); db.execute('UPDATE tasks SET customer_id=?,lead_id=NULL WHERE lead_id=?',(cur.lastrowid,lid)); db.execute('UPDATE opportunities SET customer_id=?,lead_id=NULL WHERE lead_id=?',(cur.lastrowid,lid)); db.execute('DELETE FROM leads WHERE id=?',(lid,)); audit('CONVERT','lead',lid,'customer '+str(cur.lastrowid)); db.commit(); flash('Lead converted into a customer.','success'); return redirect(url_for('customers'))
    return redirect(url_for('leads'))

@app.route('/opportunities',methods=['GET','POST'])
@login_required
def opportunities():
    db=get_db()
    if request.method=='POST':
        title=request.form.get('title','').strip(); amount=request.form.get('amount','0')
        try:
            if not title or float(amount)<0: raise ValueError()
            cur=db.execute('INSERT INTO opportunities(title,customer_id,lead_id,amount,stage,expected_close) VALUES(?,?,?,?,?,?)',(title,request.form.get('customer_id') or None,request.form.get('lead_id') or None,float(amount),request.form.get('stage','Prospecting'),request.form.get('expected_close',''))); audit('CREATE','opportunity',cur.lastrowid,title); db.commit(); flash('Opportunity created.','success'); return redirect(url_for('opportunities'))
        except (ValueError,sqlite3.IntegrityError): flash('Enter a valid title and non-negative amount.','danger')
    return render_template('opportunities.html',opportunities=db.execute('SELECT o.*,c.name customer,l.name lead FROM opportunities o LEFT JOIN customers c ON c.id=o.customer_id LEFT JOIN leads l ON l.id=o.lead_id ORDER BY o.id DESC').fetchall(),customers=db.execute('SELECT id,name FROM customers').fetchall(),leads=db.execute('SELECT id,name FROM leads').fetchall())

@app.route('/opportunities/<int:oid>/stage',methods=['POST'])
@login_required
def update_opportunity_stage(oid):
    stage=request.form.get('stage'); allowed={'Prospecting','Proposal','Negotiation','Won','Lost'}
    if stage in allowed:
        db=get_db(); db.execute('UPDATE opportunities SET stage=? WHERE id=?',(stage,oid)); audit('UPDATE','opportunity',oid,'stage='+stage); db.commit(); flash('Opportunity stage updated.','success')
    else: flash('Invalid opportunity stage.','danger')
    return redirect(url_for('opportunities'))

@app.route('/tasks',methods=['GET','POST'])
@login_required
def tasks():
    db=get_db()
    if request.method=='POST':
        title=request.form.get('title','').strip()
        if title:
            cur=db.execute('INSERT INTO tasks(title,due_date,priority,assignee_id,customer_id,lead_id) VALUES(?,?,?,?,?,?)',(title,request.form.get('due_date',''),request.form.get('priority','Medium'),request.form.get('assignee_id') or session['user_id'],request.form.get('customer_id') or None,request.form.get('lead_id') or None)); audit('CREATE','task',cur.lastrowid,title); db.commit(); flash('Task added.','success'); return redirect(url_for('tasks'))
        flash('Task title is required.','danger')
    rows=db.execute("SELECT t.*,u.username,c.name customer,l.name lead,CASE WHEN t.status!='Completed' AND t.due_date!='' AND t.due_date < ? THEN 1 ELSE 0 END overdue FROM tasks t LEFT JOIN users u ON u.id=t.assignee_id LEFT JOIN customers c ON c.id=t.customer_id LEFT JOIN leads l ON l.id=t.lead_id ORDER BY t.id DESC",(date.today().isoformat(),)).fetchall()
    return render_template('tasks.html',tasks=rows,users=db.execute('SELECT id,username FROM users WHERE active=1').fetchall(),customers=db.execute('SELECT id,name FROM customers').fetchall(),leads=db.execute('SELECT id,name FROM leads').fetchall())

@app.route('/tasks/<int:tid>/status',methods=['POST'])
@login_required
def update_task_status(tid):
    status=request.form.get('status')
    if status in {'Pending','In Progress','Completed'}:
        db=get_db(); db.execute('UPDATE tasks SET status=? WHERE id=?',(status,tid)); audit('UPDATE','task',tid,'status='+status); db.commit()
    return redirect(url_for('tasks'))

@app.route('/admin/users',methods=['GET','POST'])
@admin_required
def users():
    db=get_db()
    if request.method=='POST':
        username=request.form.get('username','').strip(); password=request.form.get('password',''); role=request.form.get('role','sales')
        if username and len(password)>=8 and role in {'admin','sales'}:
            try:
                cur=db.execute('INSERT INTO users(username,password_hash,role) VALUES(?,?,?)',(username,generate_password_hash(password),role)); audit('CREATE','user',cur.lastrowid,username); db.commit(); flash('User created.','success')
            except sqlite3.IntegrityError: flash('Username already exists.','danger')
        else: flash('Use a username, valid role and password of at least 8 characters.','danger')
    return render_template('users.html',users=db.execute('SELECT id,username,role,active FROM users ORDER BY id').fetchall())

@app.route('/admin/users/<int:uid>/toggle',methods=['POST'])
@admin_required
def toggle_user(uid):
    db=get_db(); u=db.execute('SELECT * FROM users WHERE id=?',(uid,)).fetchone()
    if u and uid!=session['user_id']:
        db.execute('UPDATE users SET active=? WHERE id=?',(0 if u['active'] else 1,uid)); audit('UPDATE','user',uid,'active toggled'); db.commit(); flash('User status changed.','success')
    else: flash('You cannot deactivate your own account.','danger')
    return redirect(url_for('users'))

@app.route('/reports')
@login_required
def reports():
    db=get_db(); data={'customers':db.execute('SELECT COUNT(*) FROM customers').fetchone()[0],'leads':db.execute('SELECT COUNT(*) FROM leads').fetchone()[0],'won':db.execute("SELECT COUNT(*) FROM opportunities WHERE stage='Won'").fetchone()[0],'pipeline':db.execute("SELECT COALESCE(SUM(amount),0) FROM opportunities WHERE stage NOT IN ('Won','Lost')").fetchone()[0],'overdue':db.execute("SELECT COUNT(*) FROM tasks WHERE status!='Completed' AND due_date!='' AND due_date<?",(date.today().isoformat(),)).fetchone()[0]}
    return render_template('reports.html',data=data)

@app.route('/reports/customers.csv')
@login_required
def export_customers():
    rows=get_db().execute('SELECT customer_code,name,email,phone,company,address,created_at FROM customers ORDER BY id').fetchall(); out=io.StringIO(); w=csv.writer(out); w.writerow(['Customer ID','Name','Email','Phone','Company','Address','Created']); w.writerows([tuple(r) for r in rows]); return Response('\ufeff'+out.getvalue(),mimetype='text/csv',headers={'Content-Disposition':'attachment; filename=customers.csv'})

@app.route('/admin/audit')
@admin_required
def audit_log():
    rows=get_db().execute('SELECT a.*,u.username FROM audit_logs a LEFT JOIN users u ON u.id=a.user_id ORDER BY a.id DESC LIMIT 250').fetchall(); return render_template('audit.html',logs=rows)

@app.route('/admin/backup')
@admin_required
def backup_database():
    db=get_db(); target=app.config['DATABASE']+'.backup'; dest=sqlite3.connect(target)
    try: db.backup(dest)
    finally: dest.close()
    return send_file(target,as_attachment=True,download_name='crm-backup.sqlite3',mimetype='application/vnd.sqlite3')

if __name__=='__main__':
    with app.app_context(): init_db()
    app.run(debug=os.environ.get('FLASK_DEBUG')=='1')
