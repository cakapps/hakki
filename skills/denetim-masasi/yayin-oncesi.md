# Yayın öncesi kontrol listesi

Fikir: shiplaunchpad/launchpad README'sindeki başlıklar; maddeler yeniden yazıldı, metin kopyalanmadı (o paket tescillidir), eklenti kurulmadı.

Kullanım: "yayına hazır mı", "yayın öncesi", lansman işlerinde her maddeyi projeye uyan kadarıyla geç; "var / yok / uygulanmaz / kullanıcıda" + kanıt (dosya:satır ya da komut çıktısı). Kanıt yoksa "[DOĞRULANACAK]". Salt okunur: düzeltme ve panel işlemi ayrıca onay ister, mağaza yüklemesi her zaman kullanıcıda.

| # | Madde | Mobil | Web | Not |
|---|---|---|---|---|
| 1 | Test, analiz ve release derlemesi yeşil | x | x | `flutter analyze` + test; `npm test` / build |
| 2 | Sürüm ve derleme numarası artırılmış | x | | mağazadaki son sürümden büyük |
| 3 | İmzalama hazır; anahtar yedeği var | x | | `*.jks`, `key.properties`, sertifika git'te yok; yedek kullanıcıda |
| 4 | Sırlar kasada ya da ortam değişkeninde; yayın ortamında tanımlı | x | x | değer yazılmaz; ayrıntı güvenlik masası 1, 2, 26 |
| 5 | Güvenlik listesi geçildi, yayında debug kapalı | x | x | güvenlik masasının 31 maddesi |
| 6 | Deneme kanalında gerçek cihazda denendi | x | | TestFlight / Play iç test; ödeme dalları iç testsiz merge edilmez |
| 7 | Önizleme adresinde denendi; geri dönüş yolu belli | x | x | web: Vercel önizleme; mobil: önceki sürümün SHA'sı not |
| 8 | Çökme takibi | x | x | uygulamalarda SDK yok: Play Console vitals, Xcode Organizer. Web'de sunucu logları |
| 9 | Analitik | | x | çevrimdışı uygulamalarda uygulanmaz; web'de ayrı kullanıcı kararı + çerez onayı |
| 10 | Erişilebilirlik uyarısı (uptime) | | x | sunucusu/sitesi olanlarda; panel kullanıcıda |
| 11 | Mağaza evrakı: gizlilik linki, Data Safety / App Privacy, yaş derecesi, ekran görüntüleri, açıklama, gerekiyorsa demo hesap | x | | hukuk + tasarım masası; red taraması güvenlik masasındaki app-store-compliance |
| 12 | Gizlilik ve şartlar sayfaları yayında, gerçek davranışla uyumlu | x | x | hukuk masası |
| 13 | SEO: Search Console, sitemap, Bing, robots, İşletme Profili, mobil, hız | | x | AI tarayıcıları engellenmez |
| 14 | Harcama uyarısı ve yedek | | x | panel, kullanıcıda |
