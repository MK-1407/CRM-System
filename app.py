import os
import sqlite3
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, g
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-demo-secret")
app.config["DATABASE"] = os.environ.get("DATABASE_PATH", os.path.join(app.root_path, "crm.db"))

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db

@app.teardown_appcontext
def close_db(_error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

def init_db():
    db = get_db()
    db.executescript("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL CHECK(role IN ('admin','sales'))
    );
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT,
        phone TEXT,
        company TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS leads (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT,
        source TEXT,
        status TEXT NOT NULL DEFAULT 'New'
    );
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        due_date TEXT,
        priority TEXT NOT NULL DEFAULT 'Medium',
        status TEXT NOT NULL DEFAULT 'Pending'
    );
    CREATE TABLE IF NOT EXISTS interactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER NOT NULL,
        interaction_type TEXT NOT NULL,
        notes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(customer_id) REFERENCES customers(id) ON DELETE CASCADE
    );
    """)
    if not db.execute("SELECT id FROM users WHERE username='admin'").fetchone():
        db.execute("INSERT INTO users(username,password_hash,role) VALUES(?,?,?)",
                   ("admin", generate_password_hash("admin123"), "admin"))
    db.commit()

@app.before_request
def ensure_database():
    init_db()

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped

def admin_required(view):
    @wraps(view)
    @login_required
    def wrapped(*args, **kwargs):
        if session.get("role") != "admin":
            flash("Administrator access required.", "danger")
            return redirect(url_for("dashboard"))
        return view(*args, **kwargs)
    return wrapped

@app.route("/")
def index():
    return redirect(url_for("dashboard") if session.get("user_id") else url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = get_db().execute("SELECT * FROM users WHERE username=?", (request.form["username"].strip(),)).fetchone()
        if user and check_password_hash(user["password_hash"], request.form["password"]):
            session.clear()
            session.update(user_id=user["id"], username=user["username"], role=user["role"])
            return redirect(url_for("dashboard"))
        flash("Invalid username or password.", "danger")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/dashboard")
@login_required
def dashboard():
    db = get_db()
    stats = {
        "customers": db.execute("SELECT COUNT(*) FROM customers").fetchone()[0],
        "leads": db.execute("SELECT COUNT(*) FROM leads").fetchone()[0],
        "tasks": db.execute("SELECT COUNT(*) FROM tasks WHERE status!='Completed'").fetchone()[0],
        "interactions": db.execute("SELECT COUNT(*) FROM interactions").fetchone()[0],
    }
    return render_template("dashboard.html", stats=stats)

@app.route("/customers", methods=["GET", "POST"])
@login_required
def customers():
    db = get_db()
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name:
            flash("Customer name is required.", "danger")
        else:
            db.execute("INSERT INTO customers(name,email,phone,company) VALUES(?,?,?,?)",
                       (name, request.form.get("email","").strip(), request.form.get("phone","").strip(), request.form.get("company","").strip()))
            db.commit()
            flash("Customer added.", "success")
            return redirect(url_for("customers"))
    search = request.args.get("q", "").strip()
    rows = db.execute("SELECT * FROM customers WHERE name LIKE ? OR company LIKE ? ORDER BY id DESC",
                      (f"%{search}%", f"%{search}%")).fetchall()
    return render_template("customers.html", customers=rows, search=search)

@app.route("/customers/<int:customer_id>/delete", methods=["POST"])
@login_required
def delete_customer(customer_id):
    db = get_db()
    db.execute("DELETE FROM customers WHERE id=?", (customer_id,))
    db.commit()
    flash("Customer deleted.", "success")
    return redirect(url_for("customers"))

@app.route("/customers/<int:customer_id>/interaction", methods=["POST"])
@login_required
def add_interaction(customer_id):
    db = get_db()
    customer = db.execute("SELECT id FROM customers WHERE id=?", (customer_id,)).fetchone()
    if not customer:
        flash("Customer not found.", "danger")
        return redirect(url_for("customers"))
    db.execute("INSERT INTO interactions(customer_id,interaction_type,notes) VALUES(?,?,?)",
               (customer_id, request.form.get("interaction_type","Call"), request.form.get("notes","").strip()))
    db.commit()
    flash("Interaction recorded.", "success")
    return redirect(url_for("customers"))

@app.route("/leads", methods=["GET", "POST"])
@login_required
def leads():
    db = get_db()
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            db.execute("INSERT INTO leads(name,email,source,status) VALUES(?,?,?,?)",
                       (name, request.form.get("email","").strip(), request.form.get("source","").strip(), request.form.get("status","New")))
            db.commit()
            flash("Lead added.", "success")
            return redirect(url_for("leads"))
        flash("Lead name is required.", "danger")
    rows = db.execute("SELECT * FROM leads ORDER BY id DESC").fetchall()
    return render_template("leads.html", leads=rows)

@app.route("/leads/<int:lead_id>/convert", methods=["POST"])
@login_required
def convert_lead(lead_id):
    db = get_db()
    lead = db.execute("SELECT * FROM leads WHERE id=?", (lead_id,)).fetchone()
    if lead:
        db.execute("INSERT INTO customers(name,email) VALUES(?,?)", (lead["name"], lead["email"]))
        db.execute("DELETE FROM leads WHERE id=?", (lead_id,))
        db.commit()
        flash("Lead converted into a customer.", "success")
    return redirect(url_for("leads"))

@app.route("/tasks", methods=["GET", "POST"])
@login_required
def tasks():
    db = get_db()
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if title:
            db.execute("INSERT INTO tasks(title,due_date,priority) VALUES(?,?,?)",
                       (title, request.form.get("due_date",""), request.form.get("priority","Medium")))
            db.commit()
            flash("Task added.", "success")
            return redirect(url_for("tasks"))
        flash("Task title is required.", "danger")
    rows = db.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
    return render_template("tasks.html", tasks=rows)

@app.route("/tasks/<int:task_id>/complete", methods=["POST"])
@login_required
def complete_task(task_id):
    db = get_db()
    db.execute("UPDATE tasks SET status='Completed' WHERE id=?", (task_id,))
    db.commit()
    return redirect(url_for("tasks"))

@app.route("/admin/users", methods=["GET", "POST"])
@admin_required
def users():
    db = get_db()
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        role = request.form.get("role", "sales")
        if username and password and role in ("admin", "sales"):
            try:
                db.execute("INSERT INTO users(username,password_hash,role) VALUES(?,?,?)",
                           (username, generate_password_hash(password), role))
                db.commit()
                flash("User created.", "success")
            except sqlite3.IntegrityError:
                flash("Username already exists.", "danger")
        else:
            flash("Enter a username, password and valid role.", "danger")
    rows = db.execute("SELECT id,username,role FROM users ORDER BY id").fetchall()
    return render_template("users.html", users=rows)

if __name__ == "__main__":
    with app.app_context():
        init_db()
    app.run(debug=True)
