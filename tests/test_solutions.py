import pytest
from app import app
from database import init_db
from solutions import get_solutions_for_error, add_solution, get_easy_solutions

@pytest.fixture
def app_context():
    """Flask app context"""
    app.config['TESTING'] = True
    
    with app.app_context():
        init_db(app)
        yield app


def test_get_solutions_for_error(app_context):
    """Hataya çözüm getir"""
    solutions = get_solutions_for_error('U2')
    assert len(solutions) > 0
    assert all(s['code'] == 'U2' for s in solutions)


def test_add_solution(app_context):
    """Yeni çözüm ekle"""
    steps = ['Adım 1', 'Adım 2', 'Adım 3']
    success = add_solution(
        'U2',
        'Test Çözümü',
        'Test çözüm açıklaması',
        steps,
        'MEDIUM',
        100,
        '1 saat',
        0.85
    )
    assert success == True


def test_get_easy_solutions(app_context):
    """Kolay çözümleri getir"""
    easy_solutions = get_easy_solutions()
    assert all(s['difficulty'] == 'EASY' for s in easy_solutions)
