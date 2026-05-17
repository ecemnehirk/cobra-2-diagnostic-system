# To-Do List Uygulaması

Modern, responsive ve kullanıcı dostu bir görev yönetimi uygulaması.

## 🎯 Özellikler

### Core Özellikleri
- ✅ **Görev Yönetimi**: Görev ekleme, düzenleme, silme
- 💾 **Local Storage**: Tarayıcıda otomatik kaydetme
- 📊 **İstatistikler**: Toplam, tamamlanan, beklemede, tamamlanma oranı
- 🎯 **Kategoriler**: İş, Kişisel, Alışveriş, Sağlık, Diğer
- ⚡ **Öncelikler**: Yüksek, Orta, Düşük
- 📅 **Tarih Takibi**: Bitiş tarihleri ve oluşturma tarihleri
- 🔍 **Filtreler**: Kategori, Öncelik, Durum filtreleme
- 📝 **Açıklama**: Görevlere detaylı açıklama ekleme

### Gelişmiş Özellikler
- 🔄 **Sıralama**: Tarihe, Önceliğe, Kategoriye, Tamamlanmaya göre sırala
- 🗑️ **Toplu Silme**: Tamamlanan görevleri tek tıkla temizle
- 🎨 **Responsive Tasarım**: Mobile, Tablet, Desktop uyumlu
- ⏰ **Real-time Tarih/Saat**: Güncel tarih ve saat gösterimi
- 🔐 **Veri Güvenliği**: Tarayıcı kapalı olsa da veriler kalıcı

## 📋 Dosya Yapısı

```
todo-app/
├── index.html      # HTML yapısı
├── styles.css      # Stillendirme
├── app.js          # JavaScript mantığı
└── README.md       # Dokümantasyon
```

## 🚀 Kurulum ve Kullanım

### Tarayıcıda Açma

1. `index.html` dosyasını tarayıcıda aç
2. Veya yerel sunucu başlat:

```bash
# Python 3
python -m http.server 8000

# Python 2
python -m SimpleHTTPServer 8000

# Node.js
npx http-server
```

Ardından `http://localhost:8000/todo-app/` adresine git.

## 💡 Kullanım Rehberi

### Görev Ekleme
1. Üst bölümdeki metin kutusuna görev yazın
2. "Ekle" butonuna tıklayın veya Enter'a basın
3. Görev anında listeye eklenir

### Görev Düzenleme
1. Görev üzerine tıklayın veya "Düzenle" butonuna basın
2. Açılan modal penceresinde detayları güncelleyin
3. "Kaydet" butonuna tıklayın

### Görev Tamamlama
- Görevin solundaki checkbox'ı işaretleyin
- Görev tamamlanmış olarak işaretlenir

### Görev Silme
1. "Sil" (çöp kutusu) butonuna tıklayın
2. Onay istenir
3. Görev silinir

### Filtreleme
1. İstediğiniz filtreyi seçin
2. Kategori, Öncelik, Durum seçin
3. Görevler otomatik olarak filtrelenir

### Sıralama
- "Sırala" butonuna tıklayın
- Her tıklamada farklı kritere göre sırala:
  - 📅 Tarih (en yeni)
  - ⚡ Öncelik
  - 📂 Kategori
  - ✅ Tamamlanma Durumu

### Tamamlananları Temizle
1. Sağ üstteki çöp kutusu ikonuna tıklayın
2. Onay istenir
3. Tüm tamamlanan görevler silinir

## 💾 Veri Saklama

Uygulama tarayıcının Local Storage'ını kullanarak verileri kaydeder:

- **Otomatik Kaydetme**: Her görev değişikliğinde
- **Tarayıcı Kapatılsa Bile**: Veriler kalıcı olarak saklanır
- **Depolama Limiti**: Genellikle 5-10 MB
- **Temizleme**: Tarayıcı verilerini temizlersen silinir

```javascript
// Local Storage verisi
localStorage.getItem('tasks')  // Görevleri al
localStorage.setItem('tasks', JSON.stringify(tasks))  // Kaydet
localStorage.removeItem('tasks')  // Sil
```

## 🎨 Tasarım Özellikleri

- **Renk Teması**: Modern gradyan (Mor-Mavi)
- **Responsive**: Mobile-first tasar��m
- **Animasyonlar**: Yumuşak geçişler ve efektler
- **Erişilebilirlik**: ARIA etiketleri ve anlamlı HTML
- **Performans**: Hafif (CSS + Vanilla JS)

## 📱 Cihaz Desteği

- ✅ Desktop (1024px+)
- ✅ Tablet (768px - 1023px)
- ✅ Mobile (< 768px)
- ✅ Tüm modern tarayıcılar

## 🔍 Teknik Detaylar

### Veri Yapısı

```javascript
{
  id: 1234567890,           // Benzersiz kimlik
  title: "Görev başlığı",   // Görev adı
  description: "...",        // Detaylı açıklama
  category: "work",         // İş|personal|shopping|health|other
  priority: "high",         // high|medium|low
  dueDate: "2026-06-15",    // ISO format tarih
  completed: false,         // Tamamlanma durumu
  createdAt: "2026-05-17T...",    // Oluşturma tarihi
  completedAt: null         // Tamamlanma tarihi
}
```

### Sınıf Yapısı

```javascript
class TodoApp {
  constructor()        // Başlatma
  init()              // Uygulamayı hazırla
  addTask()           // Görev ekle
  editTask()          // Görev düzenle
  deleteTask()        // Görev sil
  toggleTask()        // Görev tamamla/tamamlanmadı yap
  applyFilters()      // Filtreleri uygula
  sortTasks()         // Görevleri sırala
  render()            // Ekranı güncelle
  saveTasks()         // Local Storage'a kaydet
  loadTasks()         // Local Storage'dan yükle
}
```

## 🐛 Sorun Giderme

### Görevler kaydedilmiyor
- Tarayıcının Local Storage izni verdiğinden emin olun
- Özel modda (Private/Incognito) çalışıyor musunuz?
- Tarayıcının konsol hatasını kontrol edin (F12)

### Görevler silindi
- Tarayıcı verilerinizi temizlediyseniz kaybolur
- Verileri Ayarlar > Gizlilik > Temizle'de geri yükleyebilmeniz var

### Filtreler çalışmıyor
- Sayfayı yenile (F5)
- Tarayıcı konsolunda hata var mı kontrol et

## 🔐 Güvenlik

- ✅ HTML injection koruması (XSS)
- ✅ Veri şifrelenmesi yok (tarayıcı yönetir)
- ✅ Sunucu iletişimi yok
- ✅ Tamamen istemci tarafı

## 📈 İyileştirmeler

Futuro planlar:
- [ ] Cloud senkronizasyonu
- [ ] Multi-device senkronizasyonu
- [ ] Drag & drop sıralaması
- [ ] Tekrarlayan görevler
- [ ] Zaman takibi
- [ ] Etiketler ve başlıklar
- [ ] Dışa aktarma (JSON, CSV)
- [ ] Karanlık mod
- [ ] Bildirimler

## 📄 Lisans

MIT License - Özgürce kullan, değiştir, paylaş

## 👨‍💻 Katkı

Geliştirmeleri destekleriz! Pull request gönder veya issue aç.

## 📞 İletişim

Sorularınız mı var? Issue açabilir ya da discussions kullanabilirsin.
