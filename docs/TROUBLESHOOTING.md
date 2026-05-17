# Cobra-2 4x4 Sorun Giderme Kılavuzu

## U2 Hatası - Sürücü Ekranı İletişim Problemi

### Çözüm 1: Bağlantı Kontrolü (En Kolay Çözüm)

**Zorluk Seviyesi**: EASY  
**Tahmini Süre**: 15 dakika  
**Tahmini Maliyet**: 0 TL  
**Başarı Oranı**: %85

**Adımlar**:
1. Aracı kapatın ve anahtarı çıkarın
2. Sürücü ekranının arka kısmındaki CAN Bus bağlantı kablolarını bulun
3. Konnektörleri kontrol edin - gevşek veya hasarlı kable var mı?
4. Gevşek konnektörleri sıkı bir şekilde takın
5. Kablo izolasyonu hasarlı ise elektrik bandı ile sarın
6. Aracı başlatın ve hata kodunu kontrol edin
7. Hata devam ederse ilerleyin

### Çözüm 2: Yazılım Güncellemesi

**Zorluk Seviyesi**: MEDIUM  
**Tahmini Süre**: 30 dakika  
**Tahmini Maliyet**: 50 TL  
**Başarı Oranı**: %90

**Adımlar**:
1. Cobra-2 resmi web sitesinden en son sürücü ekranı yazılımını indirin
2. USB belleğe yazılım dosyasını kopyalayın
3. USB belleği sürücü ekranının USB portuna takın
4. Güncelleme menüsüne gidin
5. "Yazılım Güncelle" seçeneğini seçin
6. Güncelleme tamamlanana kadar (genellikle 5-10 dakika) bekleyin
7. Sistem otomatik olarak yeniden başlayacaktır
8. Sistem başladıktan sonra hata kontrol edin

### Çözüm 3: Sürücü Ekranı Değiştirilmesi

**Zorluk Seviyesi**: HARD  
**Tahmini Süre**: 2 saat  
**Tahmini Maliyet**: 800 TL  
**Başarı Oranı**: %95

**Adımlar**:
1. Aracı kapatın
2. Ön paneli çıkarın (4-8 tornavida)
3. Eski sürücü ekranının konnektörlerini çıkarın (2-3 konnektör)
4. Sabitleyici klipsleri çıkarın
5. Yeni sürücü ekranını yerleştirin
6. Konnektörleri güvenli bir şekilde takın
7. Sabitleyicileri sıkın
8. Ön paneli yeniden takın
9. Sistem ayarlarını yapılandırın
10. Tüm işlevleri test edin

---

## P0101 Hatası - MAF Sensörü Arızası

### Çözüm 1: MAF Sensörü Temizliği

**Zorluk Seviyesi**: MEDIUM  
**Tahmini Süre**: 30 dakika  
**Tahmini Maliyet**: 20 TL  
**Başarı Oranı**: %80

**Adımlar**:
1. Motor soğusun (en az 30 dakika)
2. Motor kapağını açın
3. Hava filtresi muhafazasını bulun (motor üst kısmında)
4. Hava filtresi kuvvetini açın
5. MAF sensörünü bulun (hava filtresi sonrası, motor giriş borusunda)
6. Konnektörü dikkatlice çıkarın
7. Tornavida ile MAF sensörünü çıkarın
8. MAF temizlik spreyi kullanarak sensörü temizleyin
9. 30 dakika kurumasını bekleyin
10. Sensörü yeniden takın
11. Konnektörü bağlayın
12. Hata kodunu kontrol edin

### Çözüm 2: MAF Sensörü Değiştirilmesi

**Zorluk Seviyesi**: HARD  
**Tahmini Süre**: 1.5 saat  
**Tahmini Maliyet**: 300 TL  
**Başarı Oranı**: %92

**Adımlar**:
1. Motor soğusun
2. Hava filtresi muhafazasını açın
3. Eski MAF sensörü konnektörünü çıkarın
4. Sensörü tornavida ile sökün
5. Yeni MAF sensörünü takın (aynı yönde olduğundan emin olun)
6. Tornavida ile sıkın
7. Konnektörü takın
8. Hata kodunu temizleyin
9. Motor testini yapın

---

## Genel Sorun Giderme İpuçları

### Hata Kodu Temizleme

```python
import requests

# API üzerinden hata kaydı silinebilir
# (Henüz sistem güncellemesinde - v1.1 için planlandı)
```

### Düşük Başarı Oranı Çözümü

Eğer önerilen çözüm başarısız olursa:

1. **Sorunu Tanımla**: Hata tekrar mı gözüktü? Sürüş performansı etkilendi mi?
2. **Alternatif Çözümü Dene**: Farklı bir yaklaşım dene
3. **Profesyonel Yardım**: Sorun devam ederse Cobra-2 yetkili servisine git
4. **Sistem Güncellemesi**: Yazılım sorunu olabilirse resmi güncellemeleri kontrol et

### Önleyici Bakım

- **Aylık**: Hava filtresi kontrolü, hata kodları taraması
- **3 Ayda Bir**: Basınç sensörleri kontrolü
- **6 Ayda Bir**: CAN Bus bağlantıları kontrolü
- **Yıllık**: Tam sistem diagnostik taraması
