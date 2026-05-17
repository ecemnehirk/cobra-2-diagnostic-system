from database import get_db

def get_solutions_for_error(code):
    """Belirli bir hata kodu için çözümleri getir"""
    db = get_db()
    cursor = db.cursor()
    
    cursor.execute(
        '''SELECT id, code, title, description, steps, difficulty, cost_estimate, time_estimate, success_rate
           FROM solutions WHERE code = ? ORDER BY success_rate DESC''',
        (code.upper(),)
    )
    
    solutions = []
    for row in cursor.fetchall():
        solutions.append({
            'id': row[0],
            'code': row[1],
            'title': row[2],
            'description': row[3],
            'steps': row[4].split('\n'),
            'difficulty': row[5],
            'cost_estimate': row[6],
            'time_estimate': row[7],
            'success_rate': row[8]
        })
    
    return solutions


def add_solution(code, title, description, steps, difficulty='MEDIUM', cost=0, time_estimate='', success_rate=0.0):
    """Belirli bir hata kodu için yeni çözüm ekle"""
    db = get_db()
    cursor = db.cursor()
    
    try:
        # Steps'i string'e çevir
        if isinstance(steps, list):
            steps_str = '\n'.join(steps)
        else:
            steps_str = steps
        
        cursor.execute(
            '''INSERT INTO solutions (code, title, description, steps, difficulty, cost_estimate, time_estimate, success_rate)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
            (code.upper(), title, description, steps_str, difficulty, cost, time_estimate, success_rate)
        )
        db.commit()
        return True
    except Exception as e:
        print(f"Hata: {e}")
        return False


def get_all_solutions():
    """Tüm çözümleri getir"""
    db = get_db()
    cursor = db.cursor()
    
    cursor.execute(
        '''SELECT id, code, title, description, steps, difficulty, cost_estimate, time_estimate, success_rate
           FROM solutions ORDER BY success_rate DESC, code ASC'''
    )
    
    solutions = []
    for row in cursor.fetchall():
        solutions.append({
            'id': row[0],
            'code': row[1],
            'title': row[2],
            'description': row[3],
            'steps': row[4].split('\n'),
            'difficulty': row[5],
            'cost_estimate': row[6],
            'time_estimate': row[7],
            'success_rate': row[8]
        })
    
    return solutions


def get_easy_solutions():
    """Kolay çözümleri getir (DIY)"""
    db = get_db()
    cursor = db.cursor()
    
    cursor.execute(
        '''SELECT id, code, title, description, steps, difficulty, cost_estimate, time_estimate, success_rate
           FROM solutions WHERE difficulty = 'EASY' ORDER BY success_rate DESC'''
    )
    
    solutions = []
    for row in cursor.fetchall():
        solutions.append({
            'id': row[0],
            'code': row[1],
            'title': row[2],
            'description': row[3],
            'steps': row[4].split('\n'),
            'difficulty': row[5],
            'cost_estimate': row[6],
            'time_estimate': row[7],
            'success_rate': row[8]
        })
    
    return solutions
