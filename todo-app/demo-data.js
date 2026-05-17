/**
 * Demo verisi için yardımcı fonksiyon
 * İlk kez açan kullanıcılar için örnek görevler oluşturur
 */

function loadDemoTasks() {
    const demoTasks = [
        {
            id: Date.now() - 5000,
            title: "Proje sunumunu hazırla",
            description: "Cuma günü yapılacak proje sunumu için slaytları ve ek materyalleri hazırla",
            category: "work",
            priority: "high",
            dueDate: "2026-05-20",
            completed: false,
            createdAt: new Date(Date.now() - 86400000).toISOString(),
            completedAt: null
        },
        {
            id: Date.now() - 4000,
            title: "Alışveriş listesi",
            description: "Marketterden al: Süt, ekmek, peynir, sebzeler",
            category: "shopping",
            priority: "medium",
            dueDate: "2026-05-18",
            completed: false,
            createdAt: new Date(Date.now() - 172800000).toISOString(),
            completedAt: null
        },
        {
            id: Date.now() - 3000,
            title: "Doktor randevusu",
            description: "Göz doktoru randevusu: Adres - Merkez Göz Kliniği",
            category: "health",
            priority: "high",
            dueDate: "2026-05-22",
            completed: false,
            createdAt: new Date(Date.now() - 259200000).toISOString(),
            completedAt: null
        },
        {
            id: Date.now() - 2000,
            title: "E-posta gönder",
            description: "Müşterilere aylık raporu gönder",
            category: "work",
            priority: "medium",
            dueDate: "2026-05-19",
            completed: true,
            createdAt: new Date(Date.now() - 345600000).toISOString(),
            completedAt: new Date(Date.now() - 3600000).toISOString()
        },
        {
            id: Date.now() - 1000,
            title: "Kitap oku",
            description: "\"Hayatın Anlamı\" kitabının 50. sayfasını oku",
            category: "personal",
            priority: "low",
            dueDate: "2026-05-25",
            completed: false,
            createdAt: new Date(Date.now() - 432000000).toISOString(),
            completedAt: null
        }
    ];

    // Eğer Local Storage'da veri yoksa demo veriyi yükle
    if (!localStorage.getItem('tasks')) {
        localStorage.setItem('tasks', JSON.stringify(demoTasks));
        location.reload();
    }
}

// Sayfanın başında çalıştır
loadDemoTasks();
