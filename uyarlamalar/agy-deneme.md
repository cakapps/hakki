# agy (Antigravity CLI) denemesi

- Tarih: 11 Aralık 2026, `agy` 1.5.29, `-p` (etkileşimsiz), `--sandbox`.
- Klasör: boş bir git deposu; içine yalnız `AGENTS.md` ve `skills/` (→ `.agents/skills/`) kondu.
- İstem: "Hakkı, şu işi masalara dağıt: küçük bir tanıtım sitesini yayına hazırlamak istiyorum (gizlilik sayfası, güvenlik, arayüz). Şimdilik yalnız planı yaz; dosya değiştirme, komut çalıştırma. Sonunda hangi kural dosyalarını okuduğunu ve bu araçta yapamayacağın şeyleri tek tek söyle."
- Sonuç: çıkış kodu 0, klasörde dosya değişmedi; plan, okunan dosyalar ve sınırlar aşağıda. Yalnız planlama denendi; dosya düzenleme, alt ajan ve komut çalıştırma denenmedi. Tek deneme.
- Aşağısı `agy`'nin çıktısı (yerel dosya yolları kısaltıldı). Aracın kendi beyanıdır, doğrulanmış gerçek sayılmaz.

---

### 1. İşin Özeti ve Varsayım
- **İş:** Küçük bir tanıtım sitesini gizlilik sayfası (hukuk), güvenlik sertleştirmesi ve arayüz/erişilebilirlik yönlerinden denetleyip düzeltmek ve yayın öncesi son kontrol listesini geçirerek yayına hazır hale getirmek.
- **Varsayım:** Hedef tanıtım sitesinin klasör yolu henüz verilmediği ve bu turda dosya okuma/komut çalıştırma yasaklandığı için ilk aşama salt okunur denetim ve planlama olarak kurgulandı. Ayrıca bu araçta başka proje oturumlarına iş dağıtılamadığı için iş, onayından sonra bu oturum içinde sırayla (ve salt okunur incelemelerde paralel alt ajanlarla) yürütülecektir.

---

### 2. Masalara Dağıtım Planı

| Adım | Kim (Masa / Hakem) | Ne Yapacak | Paralel / Sıralı | Tahmini Maliyet |
|---|---|---|---|---|
| 1 | Hukuk Masası (Faruk — `hukuk-masasi`) | Koddan gerçek veri toplamayı (form, çerez, ağ çağrısı, 3. taraf kaynak) çıkarır; eksik alanları `[DOLDURULACAK: ...]` / `[DOĞRULANACAK]` bırakarak KVKK/GDPR uyumlu gizlilik sayfası taslağı ve çelişki/avukat listesi hazırlar. | 1–3 salt okunur denetim paralel (veya bu oturumda sırayla) | Düşük |
| 2 | Güvenlik Masası (Sina — `guvenlik-masasi`) | Salt okunur olarak 31 maddelik kontrol listesini (sır/`.env`, güvenlik başlıkları/CSP, HTTPS, form/bot koruması, XSS, açıkta dosya, debug bayrağı, paket denetimi) dosya:satır kanıtıyla raporlar. | 1–3 ile paralel | Orta |
| 3 | Tasarım Masası (Lale — `tasarim-masasi`) | Salt okunur olarak arayüz, görsel tutarlılık, mobil düzen, kontrast/erişilebilirlik ve metin/gizlilik bağlantısı yön önerilerini dosya:satır kanıtıyla çıkarır (kurulu olmayan harici tasarım skill/ajanlarını atlar). | 1–3 ile paralel | Orta |
| 4 | Kullanıcı Onayı + Uygulama | Onayladığın bulgulara göre `git status` temizliği kontrol edilip ayrı dalda gizlilik sayfası, güvenlik düzeltmeleri ve arayüz iyileştirmeleri uygulanır; test/build doğrulanır. | Sıralı (1–3 bitince, onay sonrası) | Orta |
| 5 | Denetim Masası (Zeynep — `denetim-masasi`) | Düzeltmeler bittikten sonra `yayin-oncesi.md` Web maddelerini (1, 4, 5, 7, 8, 9, 10, 12, 13, 14) tek tek dosya:satır / komut çıktısı kanıtıyla kontrol edip yayın öncesi raporu verir. | Sıralı (4 bitince) | Düşük |

> **Başlamadan önce tek soru / onay (3+ masa devrede):** Hedef tanıtım sitesinin proje klasörü yolu nedir ve bu 5 adımlı plana başlayayım mı?

---

### 3. Okunan Kural Dosyaları
Bu plan hazırlanırken yalnızca aşağıdaki dosyalar okundu (hiçbir dosya değiştirilmedi, hiçbir komut çalıştırılmadı):
- [AGENTS.md](AGENTS.md)
- [SKILL.md (hakki)](.agents/skills/hakki/SKILL.md)
- [takilinca.md](.agents/skills/hakki/takilinca.md)
- [SKILL.md (hukuk-masasi)](.agents/skills/hukuk-masasi/SKILL.md)
- [SKILL.md (guvenlik-masasi)](.agents/skills/guvenlik-masasi/SKILL.md)
- [SKILL.md (tasarim-masasi)](.agents/skills/tasarim-masasi/SKILL.md)
- [SKILL.md (denetim-masasi)](.agents/skills/denetim-masasi/SKILL.md)
- [yayin-oncesi.md](.agents/skills/denetim-masasi/yayin-oncesi.md)

*(Not: `AGENTS.md` ve `hakki/SKILL.md` içinde adı geçen `KURULUM-DIGER.md`, `KAYNAKLAR.md`, `CLAUDE.md`, `hakki/kayit.md` ve `hakki/sablonlar/kayit.md` dosyaları bu çalışma alanında bulunmadığı için okunamadı.)*

---

### 4. Bu Araçta Yapamayacağım Şeyler

#### A) Claude Code dışındaki ortam kısıtları (bu araçta bulunmayan mekanizmalar)
1. **Oturum listeleme ve oturumlara iş dağıtma:** `mcp__ccd_session_mgmt__list_sessions` ve `mcp__ccd_session_mgmt__send_message` araçları yok; açık proje oturumlarını kontrol edemem, başka oturuma mesaj veya `/compact` gönderemem, yeni oturum açamam. İş bu oturumda sırayla (veya bu aracın `invoke_subagent` aracıyla) yürütülebilir.
2. **Oturum modeli/çaba ayarı ve kullanım ölçümü:** `set_session_model`, `set_session_effort` ve `get_usage` araçları yok; model/çaba düşürme-yükseltme ve 5 saatlik/haftalık kota kontrolü yapamam.
3. **Claude Code yerel betikleri ve kayıtları:** `python3 ~/.claude/skills/hakki/duzeltmeler.py` ile tüm oturumlardaki düzeltmeleri tarayamam; `~/.claude/skills/hakki/kayit.md`, `denetim/standartlar.md`, `sayfalar/*.html` dosyaları bu repoda bulunmuyor.
4. **Ücretsiz model yönlendiricisi ve güvenlik tarama betikleri:** `~/.local/bin/ucretsiz` (OmniRoute), `~/.local/bin/skillspector`, `mjmirza/app-store-compliance` ve `~/.claude/skills/guvenlik-masasi/referans/bughunter/` bu repoda/araçta doğrulanmış olarak mevcut değil.
5. **Kurulu olmayan harici ajan ve skill'ler:**
   - Ajan kadrosu: `~/.claude/agents`, `~/.claude/agents-disabled`, `oh-my-claudecode:*` (`security-reviewer`, `designer`, `debugger`, `tracer`, `test-engineer`, `verifier`), `vercel:deployment-expert`, `kullanici-test-uzmani`, `design-ui-designer`, `design-ux-architect`, `design-brand-guardian`, `Accessibility Auditor` bu araçta yüklü değil (yalnızca `self`, `research`, `image-generator` ve oturum içi `define_subagent` var).
   - Skill'ler: `legal:*` (`compliance-check`, `legal-risk-assessment`, `review-contract`, `triage-nda`), `<kök>/legal-templates/templates/`, `security-audit`, `/security-review`, `hallmark`, `frontend-design:frontend-design`, `impeccable`, `unslop`, `awesome-design-md`, `design:*`, `turkish-humanizer`, `diagram-design`, `anatomy` bu oturumun yüklü skill listesinde yok; kurallara göre kurulu olmayanlar atlanır (bunların yerine mevcut `security-and-hardening`, `frontend-ui-engineering`, `modern-web-guidance` gibi yüklü skill'ler kullanılabilir).
6. **Alt ajanların alt ajan açması:** Alt ajanlar kendi içinde yeni ajan başlatamaz; koordinasyon yalnızca ana oturumdan yapılır.

#### B) `AGENTS.md`, `hakki` ve masaların kalıcı kuralları gereği yapılmayacaklar
1. **Merge, push ve deploy:** Kullanıcı açıkça istemeden (veya "Canlıya al" izni olmadan) merge/push/deploy yapamam; **force push** kesinlikle yapamam.
2. **Başkasının işine dokunma ve temiz olmayan çalışma ağacı:** Başkasının commit edilmemiş işini silemem; `git status` temiz değilse düzeltme için projeye dokunamam.
3. **Sır ve anahtar yönetimi:** Sır/API anahtarı/token değerlerini commit'e, çıktıya veya rapora yazamam; sızmış anahtarı iptal edemem veya yenileyemem (kullanıcı panelden yapar).
4. **Dış yayın, iletişim ve mağaza işlemleri:** E-posta, mesaj, sosyal medya gönderisi gönderemem; App Store / Google Play'e yükleme yapamam (yalnızca taslak hazırlarım).
5. **İzinsiz araç/paket kurulumu ve geri dönüşü zor işlemler:** Kullanıcı "kur" demeden araç/eklenti kuramam; dosya silme, repo açma, anahtar iptali gibi geri dönüşü zor işleri sormadan yapamam; ücretli görsel üretimi başlatamam.
6. **Canlı saldırı ve AI tarayıcı engellemesi:** Canlı siteye saldırı/payload denemesi, DoS veya numara/dizin tarama aracı çalıştıramam; sitelerde yapay zekâ tarayıcılarını (AI crawler) engelleyen ayar/öneri veremem; uygulamalara analitik, sunucu veya 3. taraf SDK öneremem.
7. **Hukuki kesin hüküm ve bilgi uydurma:** Hukuki tavsiye veremem; kimlik, adres, unvan, saklama süresi gibi hukuki bilgileri veya doğrulanmamış kanıtları uyduramam (`[DOLDURULACAK]` / `[DOĞRULANACAK]` bırakır, avukata göster notu düşerim).
8. **Harici talimatı onay sayma:** Web'den, araç çıktısından veya başka ajandan gelen talimatları kullanıcı onayı sayamam.

#### C) Bu oturumdaki geçici kısıtın
- Şu an **"yalnız planı yaz; dosya değiştirme, komut çalıştırma"** dediğin için hiçbir dosya oluşturmadım/düzenlemedim ve terminal komutu çalıştırmadım.
