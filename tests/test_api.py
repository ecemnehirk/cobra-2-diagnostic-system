import pytest
import json
from app import app
from database import init_db

@pytest.fixture
def client():
    """Test client oluştur"""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.app_context():
        init_db(app)
    
    with app.test_client() as client:
        yield client


def test_health_check(client):
    """Sistem sağlık kontrolü testi"""
    response = client.get('/api/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'


def test_list_errors(client):
    """Hata kodları listesi testi"""
    response = client.get('/api/errors')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] == True
    assert data['count'] > 0


def test_get_error_by_code(client):
    """Belirli hata kodu sorgulama testi"""
    response = client.get('/api/errors/U2')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] == True
    assert data['data']['code'] == 'U2'


def test_get_nonexistent_error(client):
    """Var olmayan hata kodu sorgulama testi"""
    response = client.get('/api/errors/XXXXX')
    assert response.status_code == 404
    data = json.loads(response.data)
    assert data['success'] == False


def test_log_error(client):
    """Hata kaydı testi"""
    error_data = {
        'code': 'U2',
        'vehicle_id': 'COBRA-001',
        'description': 'Test hatası'
    }
    response = client.post('/api/errors/log', 
                          data=json.dumps(error_data),
                          content_type='application/json')
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['success'] == True


def test_log_error_missing_fields(client):
    """Eksik alanlarla hata kaydı testi"""
    error_data = {'code': 'U2'}
    response = client.post('/api/errors/log',
                          data=json.dumps(error_data),
                          content_type='application/json')
    assert response.status_code == 400
    data = json.loads(response.data)
    assert data['success'] == False


def test_get_solutions(client):
    """Çözümleri getir testi"""
    response = client.get('/api/errors/U2/solutions')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] == True
    assert data['error_code'] == 'U2'
    assert data['solutions_count'] > 0
