import sqlite3
from flask import g
import os

DATABASE = 'errors.db'

def get_db():
    """Veritabanı bağlantısını al"""
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db


def close_connection(exception):
    """Veritabanı bağlantısını kapat"""
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()


def init_db(app):
    """Veritabanını başlat ve tabloları oluştur"""
    app.teardown_appcontext(close_connection)
    
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        
        # Error Codes Tablosu
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS error_codes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT UNIQUE NOT NULL,
                system TEXT NOT NULL,
                description TEXT NOT NULL,
                severity TEXT DEFAULT 'MEDIUM',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Error Logs Tablosu
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS error_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL,
                vehicle_id TEXT NOT NULL,
                description TEXT,
                timestamp TIMESTAMP NOT NULL,
                status TEXT DEFAULT 'ACTIVE',
                resolved_at TIMESTAMP,
                FOREIGN KEY (code) REFERENCES error_codes(code)
            )
        ''')
        
        # Solutions Tablosu
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS solutions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                steps TEXT NOT NULL,
                difficulty TEXT DEFAULT 'MEDIUM',
                cost_estimate INTEGER,
                time_estimate TEXT,
                success_rate REAL DEFAULT 0.0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (code) REFERENCES error_codes(code)
            )
        ''')
        
        # Maintenance Logs Tablosu
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS maintenance_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vehicle_id TEXT NOT NULL,
                service_type TEXT NOT NULL,
                description TEXT,
                date TIMESTAMP NOT NULL,
                cost REAL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        db.commit()
        
        # Örnek hata kodlarını ekle
        _insert_sample_errors(db)
        _insert_sample_solutions(db)


def _insert_sample_errors(db):
    """Örnek hata kodlarını veritabanına ekle"""
    cursor = db.cursor()
    
    sample_errors = [
        ('U2', 'AKDS', 'Sürücü ekranı (Display Unit) iletişim hatası', 'CRITICAL'),
        ('U0101', 'CAN Bus', 'CAN Bus arızası - haberleşme kaybı', 'CRITICAL'),
        ('P0101', 'Motor', 'Hava Akış Ölçer (MAF) arızası', 'HIGH'),
        ('P0128', 'Motor', 'Soğutma sistemi arızası', 'HIGH'),
        ('P0200', 'Motor', 'Enjektör devresi hatası', 'HIGH'),
        ('P0300', 'Motor', 'Rastgele silindir misfire', 'HIGH'),
        ('P0420', 'Egzoz', 'Katalitik konvertör verimliliği hatası', 'MEDIUM'),
        ('B1001', 'Şasiye Bağlı', 'Araç hız sensörü arızası', 'MEDIUM'),
        ('C0050', 'ABS', 'ABS sistem arızası', 'HIGH'),
        ('C1234', 'Süspansiyon', 'Aktif süspansiyon kontrol hatası', 'MEDIUM'),
    ]
    
    for code, system, description, severity in sample_errors:
        try:
            cursor.execute(
                '''INSERT INTO error_codes (code, system, description, severity)
                   VALUES (?, ?, ?, ?)''',
                (code, system, description, severity)
            )
        except sqlite3.IntegrityError:
            # Hata kodu zaten varsa pas geç
            pass
    
    db.commit()


def _insert_sample_solutions(db):
    """Örnek çözümleri veritabanına ekle"""
    cursor = db.cursor()
    
    sample_solutions = [
        ('U2', 'Sürücü ekranı bağlantı kontrolü', 
         'Sürücü ekranının CAN Bus bağlantısını kontrol edin', 
         '1. Cihazı kapatın\n2. CAN Bus bağlantı kablolarını kontrol edin\n3. Konnektörlerin sıkı olduğundan emin olun\n4. Cihazı yeniden başlatın\n5. Hata kodunu temizleyin', 
         'EASY', 0, '15 dakika', 0.85),
        
        ('U2', 'Yazılım güncelleme', 
         'Sürücü ekranı yazılımını güncelleyin', 
         '1. En son yazılım sürümünü indirin\n2. USB üzerinden güncelleme yapın\n3. Güncelleme tamamlanana kadar bekleyin\n4. Sistem otomatik olarak yeniden başlayacaktır', 
         'MEDIUM', 50, '30 dakika', 0.90),
        
        ('U2', 'Ekranın değiştirilmesi', 
         'Hatalı sürücü ekranını değiştirin', 
         '1. Eski ekranı çıkarın\n2. Bağlantıları kesin\n3. Yeni ekranı takın\n4. Konnektörleri güvenli şekilde bağlayın\n5. Sistem ayarlarını yapılandırın', 
         'HARD', 800, '2 saat', 0.95),
        
        ('P0101', 'MAF sensörü temizliği', 
         'Hava akış ölçer sensörünü temizleyin', 
         '1. Motor kapalı iken MAF sensörünü bulun\n2. Konnektörü çıkarın\n3. Senör temizlik sprey kullanarak dikkatli bir şekilde temizleyin\n4. Kurumasını bekleyin\n5. Konnektörü yeniden bağlayın', 
         'MEDIUM', 20, '30 dakika', 0.80),
        
        ('P0101', 'MAF sensörü değiştirilmesi', 
         'MAF sensörünü yeni bir olanla değiştirin', 
         '1. Motor soğumasını bekleyin\n2. Hava filtresi kapağını çıkarın\n3. MAF sensörü konnektörünü ayırın\n4. Sensörü çıkarın ve yenisini takın\n5. Hava filtresini kapatın\n6. Hata kodunu temizleyin', 
         'HARD', 300, '1.5 saat', 0.92),
        
        ('P0128', 'Termostat kontrolü', 
         'Termostatı kontrol edin', 
         '1. Soğutma sıvısı seviyesini kontrol edin\n2. Termostat muhafazasını bulun\n3. Sıvı akışını gözlemleyin\n4. Termostat değiştirilmesi gerekebilir', 
         'MEDIUM', 150, '1 saat', 0.75),
        
        ('C0050', 'ABS sensörü kontrolü', 
         'Tekerlek hız sensörünü kontrol edin', 
         '1. Her tekerleğin ABS sensörünü kontrol edin\n2. Bağlantıları kontrol edin\n3. Sensör üzerindeki pisliği temizleyin\n4. Gerekirse sensörü değiştirin', 
         'HARD', 400, '2 saat', 0.88),
    ]
    
    for code, title, desc, steps, difficulty, cost, time, rate in sample_solutions:
        try:
            cursor.execute(
                '''INSERT INTO solutions (code, title, description, steps, difficulty, cost_estimate, time_estimate, success_rate)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                (code, title, desc, steps, difficulty, cost, time, rate)
            )
        except sqlite3.IntegrityError:
            pass
    
    db.commit()
