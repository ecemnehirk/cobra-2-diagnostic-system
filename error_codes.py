from database import get_db

def get_error_by_code(code):
    """Belirli bir hata kodunu getir"""
    db = get_db()
    cursor = db.cursor()
    
    cursor.execute(
        '''SELECT code, system, description, severity, created_at
           FROM error_codes WHERE code = ?''',
        (code.upper(),)
    )
    
    row = cursor.fetchone()
    if not row:
        return None
    
    return {
        'code': row[0],
        'system': row[1],
        'description': row[2],
        'severity': row[3],
        'created_at': row[4]
    }


def get_all_errors():
    """Tüm hata kodlarını getir"""
    db = get_db()
    cursor = db.cursor()
    
    cursor.execute(
        '''SELECT code, system, description, severity, created_at
           FROM error_codes ORDER BY severity DESC, code ASC'''
    )
    
    errors = []
    for row in cursor.fetchall():
        errors.append({
            'code': row[0],
            'system': row[1],
            'description': row[2],
            'severity': row[3],
            'created_at': row[4]
        })
    
    return errors


def get_errors_by_system(system):
    """Belirli bir sisteme ait hata kodlarını getir"""
    db = get_db()
    cursor = db.cursor()
    
    cursor.execute(
        '''SELECT code, system, description, severity, created_at
           FROM error_codes WHERE system = ? ORDER BY code ASC''',
        (system,)
    )
    
    errors = []
    for row in cursor.fetchall():
        errors.append({
            'code': row[0],
            'system': row[1],
            'description': row[2],
            'severity': row[3],
            'created_at': row[4]
        })
    
    return errors


def get_critical_errors():
    """Kritik seviyesi hataları getir"""
    db = get_db()
    cursor = db.cursor()
    
    cursor.execute(
        '''SELECT code, system, description, severity, created_at
           FROM error_codes WHERE severity = 'CRITICAL' ORDER BY code ASC'''
    )
    
    errors = []
    for row in cursor.fetchall():
        errors.append({
            'code': row[0],
            'system': row[1],
            'description': row[2],
            'severity': row[3],
            'created_at': row[4]
        })
    
    return errors


def add_error_code(code, system, description, severity='MEDIUM'):
    """Yeni bir hata kodu ekle"""
    db = get_db()
    cursor = db.cursor()
    
    try:
        cursor.execute(
            '''INSERT INTO error_codes (code, system, description, severity)
               VALUES (?, ?, ?, ?)''',
            (code.upper(), system, description, severity)
        )
        db.commit()
        return True
    except Exception as e:
        print(f"Hata: {e}")
        return False
