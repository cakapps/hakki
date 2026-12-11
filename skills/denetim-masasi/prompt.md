# Denetim promptu (Cline / Kilo Code / Antigravity / başka araç)

Kullanım: `<KLASÖR_YOLU>` yerine projenin tam yolunu yaz, tek proje için tek oturum aç. Mod: Cline Plan, Kilo Ask/Architect, Antigravity Planning. Kod DEĞİŞTİRTME, sadece rapor yazdır. Gerekirse sonuna projeye özel ek notlar ekle (ör. şu dosyaya özellikle bak).

---

```
Rol: Kıdemli yazılım mimarı + uygulama güvenliği uzmanı + UX/UI denetçisi + QA mühendisisin.

Görev: "<KLASÖR_YOLU>" klasöründeki projeyi HER açıdan tara ve rapor üret.

KURALLAR
- SALT OKUNUR: hiçbir dosyayı değiştirme, silme, taşıma. Tek yazacağın dosya: <KLASÖR_YOLU>/AUDIT-RAPOR.md
- node_modules, .git, build/dist çıktıları, graphify-out ve *.zip içeriklerini atla (zip'lerin sadece varlığını/boyutunu not et).
- Bulduğun gizli bilgileri (anahtar, parola, token, recovery code) raporda ASLA açık yazma; sadece dosya:satır ve türünü ver, değeri maskele (ör. sk_live_****).
- Her bulgu için KANIT zorunlu: dosya yolu:satır + ilgili kod parçası (en fazla 5 satır). Kanıtı olmayanı "varsayım" diye ayrı işaretle, gerçek bulgu gibi sunma.
- Tahmin etme, dosyayı gerçekten oku. Emin olmadığın yerde "doğrulanamadı" yaz.
- Kapsam dışı kalan veya okuyamadığın dosyaları raporun sonunda listele.

ADIM 0 – KEŞİF
Teknoloji yığınını, giriş noktalarını, bağımlılıkları, build/deploy akışını, harici servisleri (Supabase, Vercel, Cloudflare, Capacitor vb.) ve veri akışını çıkar. Kısa bir mimari özet yaz.

ADIM 1 – TARAMA ALANLARI (hepsini sırayla yap)
1. GÜVENLİK (OWASP Top 10 + mobil/PWA)
   - Sabit yazılmış sırlar: API key, service_role key, token, parola, recovery code, .env, keystore (git'e/zip'e/deploy klasörüne sızmış mı?)
   - XSS (innerHTML, eval, document.write, kullanıcı girdisinin DOM'a yazılması), CSRF, injection (SQL/NoSQL/komut)
   - Kimlik doğrulama/yetkilendirme, oturum yönetimi, IDOR
   - Supabase: RLS politikaları (açık tablo var mı?), anon key ile neler yapılabiliyor, SQL dosyalarındaki grant/policy hataları
   - Güvenlik başlıkları (CSP, HSTS, X-Frame-Options, CORS), cookie bayrakları, HTTPS zorunluluğu
   - Yerel depolama: hassas veri (para/cüzdan/kişisel) localStorage/IndexedDB/SharedPreferences'ta şifresiz mi?
   - Service worker / manifest riskleri, cache zehirlenmesi
   - Android: AndroidManifest izinleri, exported component, debuggable, allowBackup, cleartext traffic, signing config, Capacitor ayarları (allowNavigation, server.url)
   - Flutter/Swift: release derlemesinde obfuscate (--obfuscate --split-debug-info), debug sembolleri, kilit/ödeme (IAP) doğrulaması cihazdaki düz bayrağa mı bağlı, şifreli depolama anahtarı nerede
   - Formlar: bot koruması (Turnstile/ALTCHA), oran sınırı, girdi doğrulaması
   - Bağımlılık zafiyetleri (package.json / lock dosyaları; bilinen CVE'ler, eski sürümler, kullanılmayan paketler)
2. KOD HATALARI VE MANTIK
   - Sözdizimi/çalışma zamanı hataları, null/undefined, race condition, async/await hataları, yakalanmayan promise
   - Para/sayı hesaplamaları (float yuvarlama, para birimi, negatif/sıfır, tarih-saat dilimi)
   - Kenar durumlar, hata yönetimi eksikliği, sessizce yutulan hatalar
   - Ölü kod, tekrar eden kod, kullanılmayan dosya/değişken, TODO/FIXME/hack
3. MİMARİ VE KOD KALİTESİ
   - Katmanlama, modülerlik, tek dosyaya yığılmış mantık, global state, bağımlılık yönü
   - Okunabilirlik, adlandırma tutarlılığı, yorum kalitesi
   - Konfigürasyon yönetimi (dev/prod ayrımı), environment değişkenleri
4. TASARIM / UX / ERİŞİLEBİLİRLİK
   - Responsive davranış (mobil/tablet/masaüstü), dokunma hedefi boyutu, safe-area
   - Tutarlı renk/tipografi/boşluk, karanlık mod, boş/yükleniyor/hata durumları
   - WCAG 2.1 AA: kontrast, alt metin, klavye erişimi, odak göstergesi, aria, form etiketleri
   - Metin/çeviri tutarlılığı (i18n eksik anahtarlar, RTL, hardcoded string)
5. PERFORMANS
   - Büyük/optimize edilmemiş görseller ve asset'ler, gereksiz bağımlılık, bundle boyutu
   - Render-blocking kaynaklar, cache stratejisi, gereksiz ağ çağrıları, bellek sızıntısı, N+1 sorgu
6. PWA / MOBİL / WEB (varsa)
   - manifest.json, service worker, offline davranış, kurulabilirlik, ikon setleri
   - SEO: title/meta/canonical/hreflang, sitemap, robots, 404, yönlendirmeler, kırık link
   - Store hazırlığı: sürüm kodları, gizlilik politikası, izin açıklamaları
7. TEST, BUILD VE DEPLOY
   - Mevcut testler: ne kapsıyor, ne kapsamıyor, çalışır durumda mı
   - Build/deploy script'leri (deploy.sh vb.): tehlikeli komutlar, sırların sızması, geri alma planı
   - Yedekleme/veri kaybı riskleri (eski-kayitlar, SQL migration'ları, zip yedekleri)
8. VERİ VE GİZLİLİK
   - Toplanan kişisel veri, saklama süresi, KVKK/GDPR uyumu, üçüncü taraf takipçiler
   - Veri dışa aktarma/silme imkanı

ADIM 2 – ÇALIŞTIRILABİLİR KONTROLLER (sadece salt okunur / zararsız olanlar)
Varsa: `npm audit`, lint, tip kontrolü, mevcut test komutu. Veri yazan, deploy eden, ağa değişiklik gönderen komutu ASLA çalıştırma. Çalıştıramadığını belirt.

ADIM 3 – RAPOR (AUDIT-RAPOR.md)
Bölümler:
1. Yönetici özeti (5 satır: genel durum, en kritik 3 sorun, genel puan /10)
2. Mimari özet
3. Bulgu tablosu: ID | Önem (KRİTİK/YÜKSEK/ORTA/DÜŞÜK/BİLGİ) | Kategori | Dosya:satır | Sorun | Etki | Önerilen düzeltme | Zorluk (S/M/L)
4. Önem sırasına göre ilk 10 düzeltme için adım adım yol haritası
5. İyi yapılanlar (korunmalı)
6. Kapsam dışı kalanlar / doğrulanamayanlar

Bitirdiğinde sadece şunu yaz: bulgu sayısı (önem bazında) ve rapor dosyasının yolu. Düzeltme YAPMA; düzeltme için benden ayrıca onay bekle.
```
