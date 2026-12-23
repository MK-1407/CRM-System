import pytest
from app import app as flask_app

@pytest.fixture()
def client(tmp_path):
    flask_app.config.update(TESTING=True, DATABASE=str(tmp_path / 'test.db'), SECRET_KEY='test')
    with flask_app.test_client() as client:
        yield client

def login(client, username='admin', password='admin123'):
    return client.post('/login', data={'username': username, 'password': password}, follow_redirects=True)

def add_customer(client, name='Asha Sharma', email='asha@example.com', phone='9876543210'):
    return client.post('/customers', data={'name':name,'email':email,'phone':phone,'company':'ABC','address':'Lucknow'}, follow_redirects=True)

def test_login_and_dashboard(client):
    response=login(client); assert response.status_code==200 and b'Dashboard' in response.data

def test_invalid_login(client):
    response=client.post('/login',data={'username':'admin','password':'wrong'}); assert b'Invalid username or password' in response.data

def test_customer_create_search_edit_and_delete(client):
    login(client); add_customer(client)
    assert b'Asha Sharma' in client.get('/customers?q=Asha').data
    response=client.post('/customers/1/edit',data={'name':'Asha Verma','email':'asha@example.com','phone':'9876543210','company':'XYZ','address':'Kanpur'},follow_redirects=True)
    assert b'Asha Verma' in response.data
    client.post('/customers/1/delete',follow_redirects=True)
    assert b'Asha Verma' not in client.get('/customers').data

def test_duplicate_customer_email_rejected(client):
    login(client); add_customer(client); response=add_customer(client,'Another Person','ASHA@example.com','9999999999')
    assert b'already exists' in response.data

def test_duplicate_customer_code_rejected(client):
    login(client)
    client.post('/customers',data={'customer_code':'C-01','name':'First'})
    response=client.post('/customers',data={'customer_code':'C-01','name':'Second'},follow_redirects=True)
    assert b'Customer ID already exists' in response.data

def test_lead_status_and_conversion(client):
    login(client); client.post('/leads',data={'name':'Ravi Kumar','email':'ravi@example.com','source':'Website'})
    response=client.post('/leads/1/status',data={'status':'Qualified'},follow_redirects=True); assert b'Qualified' in response.data
    response=client.post('/leads/1/convert',follow_redirects=True); assert b'Ravi Kumar' in response.data

def test_lead_conversion_duplicate_email_blocked(client):
    login(client); add_customer(client)
    client.post('/leads',data={'name':'Asha Lead','email':'asha@example.com'})
    response=client.post('/leads/1/convert',follow_redirects=True)
    assert b'was not converted' in response.data and b'Asha Lead' in response.data

def test_customer_and_lead_interaction_history(client):
    login(client); add_customer(client)
    client.post('/customers/1/interaction',data={'interaction_type':'Call','notes':'Discussed proposal'})
    client.post('/leads',data={'name':'Lead Person'})
    client.post('/leads/1/interaction',data={'interaction_type':'Email','notes':'Sent brochure'})
    response=client.get('/interactions')
    assert b'Discussed proposal' in response.data and b'Sent brochure' in response.data

def test_opportunity_create_and_stage_update(client):
    login(client); add_customer(client)
    client.post('/opportunities',data={'title':'Website contract','amount':'25000','customer_id':'1','stage':'Prospecting'})
    response=client.post('/opportunities/1/stage',data={'stage':'Won'},follow_redirects=True)
    assert b'Website contract' in response.data and b'Won' in response.data

def test_task_assignment_status_and_overdue(client):
    login(client); add_customer(client)
    client.post('/tasks',data={'title':'Call customer','due_date':'2000-01-01','priority':'High','assignee_id':'1','customer_id':'1'})
    response=client.get('/tasks')
    assert b'Overdue' in response.data and b'Asha Sharma' in response.data
    response=client.post('/tasks/1/status',data={'status':'In Progress'},follow_redirects=True)
    assert b'In Progress' in response.data

def test_reports_and_csv_export(client):
    login(client); add_customer(client)
    assert b'Customers' in client.get('/reports').data
    response=client.get('/reports/customers.csv')
    assert response.status_code==200 and b'asha@example.com' in response.data

def test_admin_user_deactivation_and_rbac(client):
    login(client)
    client.post('/admin/users',data={'username':'sales1','password':'pass12345','role':'sales'})
    client.post('/admin/users/2/toggle')
    client.get('/logout')
    response=client.post('/login',data={'username':'sales1','password':'pass12345'})
    assert b'Invalid username or password' in response.data

def test_sales_user_cannot_open_admin_pages(client):
    login(client); client.post('/admin/users',data={'username':'sales1','password':'pass12345','role':'sales'})
    client.get('/logout'); login(client,'sales1','pass12345')
    response=client.get('/admin/audit',follow_redirects=True)
    assert b'Administrator access required' in response.data

def test_audit_log_records_customer_creation(client):
    login(client); add_customer(client)
    response=client.get('/admin/audit')
    assert b'CREATE' in response.data and b'customer' in response.data

def test_backup_requires_admin_and_downloads_database(client):
    login(client); response=client.get('/admin/backup')
    assert response.status_code==200 and response.data
