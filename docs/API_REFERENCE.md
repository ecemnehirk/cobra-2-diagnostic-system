# Cobra-2 Diagnostic System API Referansı

## Base URL

```
http://localhost:5000/api
```

## Authentication

Şu anda API kimlik doğrulaması gerektirmez. Üretim ortamı için v1.1 ile JWT token mekanizması eklenecektir.

---

## Endpoints

### 1. Sistem Sağlık Kontrolü

#### GET /health

Sistem durumunu kontrol et.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-05-17T10:30:00.000000",
  "version": "1.0.0"
}
```

**Status Code**: 200

---

### 2. Hata Kodları

#### GET /errors

Tüm hata kodlarını listele.

**Response:**
```json
{
  "success": true,
  "count": 10,
  "data": [
    {
      "code": "U2",
      "system": "AKDS",
      "description": "Sürücü ekranı (Display Unit) iletişim hatası",
      "severity": "CRITICAL",
      "created_at": "2026-05-17T10:30:00"
    },
    ...
  ]
}
```

**Status Code**: 200

---

#### GET /errors/{code}

Belirli bir hata kodu hakkında bilgi al.

**Parameters:**
- `code` (path): Hata kodu (örn: "U2")

**Response:**
```json
{
  "success": true,
  "data": {
    "code": "U2",
    "system": "AKDS",
    "description": "Sürücü ekranı (Display Unit) iletişim hatası",
    "severity": "CRITICAL",
    "created_at": "2026-05-17T10:30:00"
  }
}
```

**Status Code**: 200 (başarılı) | 404 (bulunamadı)

---

#### POST /errors/log

Yeni bir hata olayı kaydını oluştur.

**Request Body:**
```json
{
  "code": "U2",
  "vehicle_id": "COBRA-001",
  "description": "Sürücü ekranında AKDS hatası gözüktü",
  "timestamp": "2026-05-17T10:30:00"
}
```

**Required Fields:**
- `code`: Hata kodu
- `vehicle_id`: Araç kimliği

**Optional Fields:**
- `description`: Hata açıklaması
- `timestamp`: Hata oluş tarihi/saati (otomatik doldurulur)

**Response:**
```json
{
  "success": true,
  "message": "Hata başarıyla kaydedildi",
  "error_code": "U2",
  "timestamp": "2026-05-17T10:30:00"
}
```

**Status Code**: 201 (oluşturuldu) | 400 (hatalı istek) | 500 (sunucu hatası)

---

#### GET /errors/{code}/solutions

Belirli bir hata kodu için çözümleri al.

**Parameters:**
- `code` (path): Hata kodu

**Response:**
```json
{
  "success": true,
  "error_code": "U2",
  "error_description": "Sürücü ekranı (Display Unit) iletişim hatası",
  "solutions_count": 3,
  "solutions": [
    {
      "id": 1,
      "code": "U2",
      "title": "Sürücü ekranı bağlantı kontrolü",
      "description": "Sürücü ekranının CAN Bus bağlantısını kontrol edin",
      "steps": [
        "Cihazı kapatın",
        "CAN Bus bağlantı kablolarını kontrol edin",
        "Konnektörlerin sıkı olduğundan emin olun",
        "Cihazı yeniden başlatın",
        "Hata kodunu temizleyin"
      ],
      "difficulty": "EASY",
      "cost_estimate": 0,
      "time_estimate": "15 dakika",
      "success_rate": 0.85
    },
    ...
  ]
}
```

**Status Code**: 200 (başarılı) | 404 (hata kodu bulunamadı)

---

### 3. Bakım Kayıtları

#### GET /maintenance

Bakım kayıtlarını listele.

**Query Parameters:**
- `vehicle_id` (optional): Belirli bir araç için kayıtları filtrele

**Response:**
```json
{
  "success": true,
  "count": 5,
  "data": [
    {
      "id": 1,
      "vehicle_id": "COBRA-001",
      "service_type": "Oil Change",
      "description": "Motor yağı değiştirildi",
      "date": "2026-05-10",
      "cost": 150
    },
    ...
  ]
}
```

**Status Code**: 200

---

#### POST /maintenance

Yeni bir bakım kaydı ekle.

**Request Body:**
```json
{
  "vehicle_id": "COBRA-001",
  "service_type": "Oil Change",
  "description": "Motor yağı değiştirildi",
  "date": "2026-05-17T10:30:00",
  "cost": 150
}
```

**Required Fields:**
- `vehicle_id`: Araç kimliği
- `service_type`: Bakım türü
- `date`: Bakım tarihi

**Optional Fields:**
- `description`: Bakım açıklaması
- `cost`: Bakım maliyeti

**Response:**
```json
{
  "success": true,
  "message": "Bakım kaydı başarıyla eklendi"
}
```

**Status Code**: 201 (oluşturuldu) | 400 (hatalı istek)

---

## Error Responses

### Hatalı İstek (400)

```json
{
  "success": false,
  "error": "Gerekli alanlar: ['code', 'vehicle_id']"
}
```

### Bulunamadı (404)

```json
{
  "success": false,
  "error": "Hata kodu U2 bulunamadı"
}
```

### İç Sunucu Hatası (500)

```json
{
  "success": false,
  "error": "Veritabanı bağlantı hatası"
}
```

---

## Örnek İstekler

### cURL Örnekleri

```bash
# Tüm hataları listele
curl http://localhost:5000/api/errors

# U2 hatası hakkında bilgi al
curl http://localhost:5000/api/errors/U2

# U2 hatası için çözümleri al
curl http://localhost:5000/api/errors/U2/solutions

# Yeni hata kaydı oluştur
curl -X POST http://localhost:5000/api/errors/log \
  -H "Content-Type: application/json" \
  -d '{
    "code": "U2",
    "vehicle_id": "COBRA-001",
    "description": "Test hatası"
  }'

# Bakım kaydı ekle
curl -X POST http://localhost:5000/api/maintenance \
  -H "Content-Type: application/json" \
  -d '{
    "vehicle_id": "COBRA-001",
    "service_type": "Oil Change",
    "date": "2026-05-17",
    "cost": 150
  }'
```

### Python Örnekleri

```python
import requests
import json

# Base URL
BASE_URL = 'http://localhost:5000/api'

# Tüm hataları al
response = requests.get(f'{BASE_URL}/errors')
errors = response.json()
print(f"Toplam hata: {errors['count']}")

# U2 hatası çözümlerini al
response = requests.get(f'{BASE_URL}/errors/U2/solutions')
solutions = response.json()
print(f"U2 için çözüm sayısı: {solutions['solutions_count']}")

# Yeni hata kaydı oluştur
error_log = {
    'code': 'U2',
    'vehicle_id': 'COBRA-001',
    'description': 'Sürücü ekranında hata mesajı'
}
response = requests.post(f'{BASE_URL}/errors/log', json=error_log)
if response.status_code == 201:
    print("Hata başarıyla kaydedildi")
```

---

## Versioning

Şu anki versyon: **1.0.0**

Planlanan güncellemeler:
- v1.1: JWT kimlik doğrulaması
- v1.2: Gelişmiş raporlama
- v1.3: Mobil uygulaması
