# Cobra-2 4x4 Hata Kodları Referansı

## Hata Kod Kategorileri

### U Serisi - CAN Bus ve Haberleşme Hataları

**U2 - Sürücü Ekranı Haberleşme Hatası**
- **Sistem**: AKDS (Anti-Knock Detection System)
- **Severity**: CRITICAL
- **Açıklama**: Sürücü ekranı (Display Unit) ile ana kontrol ünitesi arasında haberleşme kaybı
- **Belirtiler**: 
  - Sürücü ekranında AKDS uyarısı
  - Sistem hataları görüntülenemez
  - Bazı fonksiyonlar devre dışı kalabilir
- **Olası Sebepler**:
  - CAN Bus bağlantı sorunu
  - Konnektör kopması veya gevşekliği
  - Sürücü ekranı yazılım sorunu
  - Elektrik arızası
  - Sürücü ekranı donanım arızası

**U0101 - CAN Bus Arızası**
- **Sistem**: CAN Bus
- **Severity**: CRITICAL
- **Açıklama**: Araç CAN bus ağında iletişim kaybı
- **Belirtiler**:
  - Araç tepkisizliği
  - Gösterge panelinde uyarılar
  - Sistem fonksiyonlarının kısmi devre dışı kalması

### P Serisi - Motor Kontrol Hataları

**P0101 - Hava Akış Ölçer (MAF) Arızası**
- **Sistem**: Motor
- **Severity**: HIGH
- **Açıklama**: MAF sensörü anormal hava akışı ölçümü
- **Belirtiler**:
  - Check engine ışığı yanması
  - Motor gücünde düşüş
  - Hatalı yakıt ekonomisi
- **Çözüm**: MAF sensörünü temizle veya değiştir

**P0128 - Soğutma Sistemi Arızası**
- **Sistem**: Motor
- **Severity**: HIGH
- **Açıklama**: Motor soğutma sistemi beklenen sıcaklığa ulaşamıyor
- **Belirtiler**:
  - Motor aşırı ısınması
  - Check engine ışığı yanması
  - Anormal soğutma fanı çalışması
- **Çözüm**: Termostat kontrol ve değiştirilmesi

### B Serisi - Şasi ve Gövde Hataları

**B1001 - Araç Hız Sensörü Arızası**
- **Sistem**: Şasiye Bağlı
- **Severity**: MEDIUM
- **Açıklama**: Araç hızını ölçen sensörde arıza
- **Belirtiler**:
  - Hız göstergesi çalışmayabilir
  - Cruise control devre dışı
  - ABS/TCS sistemleri etkilenebilir

### C Serisi - Şasiye Bağlı Kontrol Hataları

**C0050 - ABS Sistem Arızası**
- **Sistem**: ABS
- **Severity**: HIGH
- **Açıklama**: Antilock Braking System çalışamıyor
- **Belirtiler**:
  - ABS ışığı gösterge panelinde yanması
  - Fren sistemi normal modda çalışır, ABS devre dışı
  - Tekerlek kilitleme riski artması

**C1234 - Aktif Süspansiyon Kontrol Hatası**
- **Sistem**: Süspansiyon
- **Severity**: MEDIUM
- **Açıklama**: Aktif süspansiyon sistemi arızası
- **Belirtiler**:
  - Araç yüksekliğinde değişiklik
  - Sürüş rahatlığında azalma
  - Kontrol sistemi devre dışı

## Hata Şiddeti Seviyeleri

| Seviye | Açıklama | Eylem |
|--------|----------|-------|
| CRITICAL | Araç güvenliği için tehdit | Hemen tamir et |
| HIGH | Önemli fonksiyon kaybı | Kısa sürede tamir et |
| MEDIUM | Konfor veya performans sorunu | Yakın zamanda tamir et |
| LOW | Küçük sorun | Bakım sırasında tamir et |

## Yeni Hata Kodu Ekleme

Sistemde yeni hata kodu eklemek için:

```python
from error_codes import add_error_code

add_error_code(
    'NEWCODE',
    'Sistem Adı',
    'Hata açıklaması',
    'Şiddeti' # CRITICAL, HIGH, MEDIUM, LOW
)
```
