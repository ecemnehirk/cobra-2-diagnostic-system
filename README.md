# Cobra-2 4x4 Diagnostic System

Cobra-2 4x4 araçlarının hata teşhisi ve çözümü için kapsamlı bir uygulama.

## Özellikler

- 🔍 **Hata Tanımlama**: Tüm AKDS ve araç sistemleri için hata kodları
- 📊 **Hata Arşivi**: Geçmiş hataları ve çözümleri kaydet
- 💡 **Akıllı Çözüm Önerileri**: Hata kod tabanına göre otomatik çözüm
- 🔧 **Bakım Takibi**: Yapılan bakım işlemlerini kayıt altına al
- 📱 **REST API**: Mobil ve masaüstü uygulamalarla entegrasyon

## Teknoloji Stack

- **Backend**: Python 3.11+ with Flask
- **Database**: SQLite
- **API**: REST JSON
- **Testing**: pytest

## Kurulum

```bash
git clone https://github.com/ecemnehirk/cobra-2-diagnostic-system.git
cd cobra-2-diagnostic-system
pip install -r requirements.txt
python app.py
```

Uygulama `http://localhost:5000` adresinde çalışacaktır.

## API Endpoints

### Hata Kodlarını Getir
```
GET /api/errors
GET /api/errors/<code>
```

### Yeni Hata Kaydet
```
POST /api/errors/log
```

### Hata Çözüm Önerileri
```
GET /api/errors/<code>/solutions
```

### Bakım Kayıtları
```
GET /api/maintenance
POST /api/maintenance
```

## Hata Kodları Referansı

| Kod | Sistem | Açıklama | Çözüm |
|-----|--------|----------|-------|
| U2 | AKDS | Sürücü ekranı iletişim hatası | Bkz. Çözüm Kılavuzu |
| P0101 | Motor | Hava akış ölçer (MAF) arızası | MAF sensörü temizle/değiştir |
| P0128 | Motor | Soğutma sistemi arızası | Termostat kontrol et |
| U0101 | CAN Bus | Kaybolan iletişim | CAN bus bağlantısını kontrol et |

## Kullanım Örneği

```python
import requests

# U2 hatası hakkında bilgi al
response = requests.get('http://localhost:5000/api/errors/U2')
error_info = response.json()

# Yeni hata kaydet
new_error = {
    'code': 'U2',
    'description': 'Sürücü ekranında AKDS hatası',
    'timestamp': '2026-05-17T10:30:00',
    'vehicle_id': 'COBRA-001'
}
response = requests.post('http://localhost:5000/api/errors/log', json=new_error)

# Çözüm önerileri al
solutions = requests.get('http://localhost:5000/api/errors/U2/solutions')
```

## Dosya Yapısı

```
cobra-2-diagnostic-system/
├── app.py                 # Ana Flask uygulaması
├── database.py            # Veritabanı işlemleri
├── error_codes.py         # Hata kod tanımlamaları
├── solutions.py           # Çözüm veritabanı
├── requirements.txt       # Python bağımlılıkları
├── errors.db              # SQLite veritabanı
├── tests/
│   ├── test_api.py
│   ├── test_errors.py
│   └── test_solutions.py
└── docs/
    ├── API_REFERENCE.md
    ├── ERROR_CODES.md
    └── TROUBLESHOOTING.md
```

## Geliştirici Notu

Bu sistem aşağıdaki hata kategorilerini kapsar:
- **U Serisi (U0xxx, U1xxx, U2xxx)**: CAN Bus ve haberleşme hataları
- **P Serisi (P0xxx, P1xxx)**: Motor kontrol hataları
- **B Serisi**: Şasi ve gövde hataları
- **C Serisi**: Şasiye bağlı hataları

## Lisans

MIT License

## İletişim

Proje hakkında sorularınız için issue açınız.
