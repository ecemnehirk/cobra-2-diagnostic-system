import pytest
from app import app
from database import init_db
from error_codes import get_error_by_code, get_all_errors, add_error_code, get_critical_errors

@pytest.fixture
def app_context():
    """Flask app context"""
    app.config['TESTING'] = True
    
    with app.app_context():
        init_db(app)
        yield app


def test_get_error_by_code(app_context):
    """Hata kodunu getir"""
    error = get_error_by_code('U2')
    assert error is not None
    assert error['code'] == 'U2'
    assert error['system'] == 'AKDS'


def test_get_nonexistent_error(app_context):
    """Var olmayan hata kodunu getir"""
    error = get_error_by_code('NONEXISTENT')
    assert error is None


def test_get_all_errors(app_context):
    """Tüm hata kodlarını getir"""
    errors = get_all_errors()
    assert len(errors) > 0
    assert any(e['code'] == 'U2' for e in errors)


def test_add_error_code(app_context):
    """Yeni hata kodu ekle"""
    success = add_error_code('TEST001', 'Test System', 'Test Error', 'HIGH')
    assert success == True
    
    error = get_error_by_code('TEST001')
    assert error is not None
    assert error['description'] == 'Test Error'


def test_get_critical_errors(app_context):
    """Kritik hataları getir"""
    critical_errors = get_critical_errors()
    assert len(critical_errors) > 0
    assert all(e['severity'] == 'CRITICAL' for e in critical_errors)
