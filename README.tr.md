[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

# Hakkı

**Jarvis bir hikâye, Hakkı gerçek.** Zırhı yok, hologramı yok, kadife sesi de yok. Claude Code için düz metin dosyalarıyla çalışan bir "CEO ve masalar" düzeni.

İşi bir kez söylersin. Hangi masanın, hangi oturumun, hangi ajanın çalışacağına Hakkı karar verir, sonucu denetler ve sana tek rapor getirir.

## Token'ın hesabını tutar

Tasarruf Hakkı'nın uzmanlık alanı. Skill'inde yazan kurallar şunlar:

- Proje oturumları ucuz modelde çalışır.
- Kullanım limiti azalınca oturumlar sırayla çalışır; iki oturum aynı dosyaya yazmaz.
- Angarya metin işi ücretsiz modellere gider (`ucretsiz`).
- Uzayan geçmiş `/compact` ile kısaltılır.
- Oturuma kısa mesajla tek iş verilir.
- Sonuç tek ucuz komutla doğrulanır.

**Peki sesli kontrol?** Sesli asistan konuşmanı yazıya döker, konuşmanın bağlamını da yanında taşır. Bunların hepsi token demek. Burada işi yazarsın: kısa bir cümle, arada ses katmanı yok. Aradaki farkı ölçmedik, o yüzden bizden yüzde duymayacaksın.

## Önce seni tanır

İlk açılışta Hakkı teker teker en çok altı kısa soru sorar (hepsi atlanabilir): ne iş yapıyorsun, vaktini ne alıyor, neyi devretmek istersin, neyi sormadan yapmasın, sınırın ne, nasıl cevap istersin. İzin verirsen yalnız proje klasörlerinin adlarına bakar.

Her kurulumda üç sabit rol vardır: Hakkı (dağıtır), İK (kadroyu kurar), Denetim (bakar). İK cevabına uyan hazır masayı getirir (video dedin: Kamil hazırlar, Lale görünüşüne bakar, Hilmi paylaşır; kod dedin: Kerem yazar, Lale görünüşüne, Sina güvenliğine bakar), uyan yoksa yenisini yazar. 2-3 masayla başlar; ihtiyacın çoksa hepsini önerip sırayla kurar. Onaylamadan kurulmaz, her masanın ilk işi bitmeden sıradaki açılmaz. İki hafta sonra kullanılmayanı kapatmayı, eksik olanı açmayı önerir. Anketi atlarsan ya da “sonra” dersen yalnız bu üçü çalışır. Dosyalar aksini söylemedikçe `~/Hakki-isler` altında tutulur. “Yeniden tanışalım” dersen sorular yenilenir.

Cevaplar `~/.claude/skills/hakki/profil.md` dosyasında durur, elle değiştirebilirsin. Aşağıdaki masalar hazır örnektir. Daha önce kurduysan `cp -Rn` var olan dosyayı ezmez: yeni masa dosyaları eklenir ama eski `hakki` yönlendirmesi sürer (yeni masalar kendiliğinden işe girmeden önce sorar). Yeni akış için önce aşağıdaki kurulum komutlarını, sonra depo içinden şunu çalıştır; yalnız `SKILL.md` dosyalarını değiştirir, eskisini `SKILL.md.yedek` olarak saklar (`<kök>` düzeltmelerini oradan geri al):

```bash
for f in skills/*/SKILL.md; do d=~/.claude/skills/${f#skills/}; [ -f "$d" ] && cp -n "$d" "$d.yedek"; cp "$f" "$d"; done
```

## Kadro: kim ne yapar

### Hakkı nasıl çalışır

1. **İşi alır.** Tek cümleyle yeniden yazar; gerçekten belirsizse tek soru sorar.
2. **Envantere bakar.** Elinde hangi masa, oturum ve ajan var?
3. **Plan yapar.** Kim, ne yapacak, hangi sırayla, aşağı yukarı kaça.
4. **Dağıtır.** Oturumlara aynı anda yalnız bir iş gider.
5. **Denetler.** Kritik ve yüksek bulguyu kodda kendisi yeniden doğrular.
6. **Tek rapor verir.** Ne bitti, ne bekliyor, hangi karar sende.

Ajan eksikse önce eldekilere, sonra senin arşivine (`~/.claude/agents-disabled`) bakar ve uygun olanı işe alır. Orada da yoksa yenisini yazar, ama önce sana sorar. Gereksizleşen ajan aylık kadro bakışında arşive döner.

### Masalar

| Masa | Hakem | Ne yapar | Şöyle seslen |
|---|---|---|---|
| Yazılım | Kerem (`yazilim-masasi`) | Kod, site ve uygulama işini yapar; ayrı dalda, testle. Kendi işini onaylamaz. | “Kerem, şu hatayı düzelt.” |
| Eğitim | Elif (`egitim-masasi`) | Ders materyali, sınav taslağı, veli ve okul yazışması. | “Elif, yarınki dersi hazırla.” |
| Yardım | Hasan (`yardim-masasi`) | Vakıf işleri: kampanya metni, bağışçı yazısı, kayıt özeti. Para hareketi yok. | “Hasan, teşekkür yazısı hazırla.” |
| Finans | Nur (`finans-masasi`) | Gelir gider kaydı ve özet. Yatırım tavsiyesi ve para hareketi yok. | “Nur, bu ayı özetle.” |
| Güvenlik | Sina (`guvenlik-masasi`) | Açık, sır sızıntısı, ödeme kilidi, sertleştirme. Önce yalnız okur. | “Sina, şu uygulamada açık var mı?” |
| Tasarım | Lale (`tasarim-masasi`) | Arayüz, marka tutarlılığı, erişilebilirlik, diyagram. Önce yön önerir. | “Lale, bu ekran yapay zekâ işi gibi duruyor.” |
| Hukuk | Faruk (`hukuk-masasi`) | Gizlilik politikası, kullanım şartları, sözleşme taslağı. Hukuki tavsiye değildir. | “Faruk, gizlilik sayfasına bak.” |
| Denetim | Zeynep (`denetim-masasi`) | Baştan sona tarama: mimari, güvenlik, kullanılabilirlik, test. | “Zeynep, bu siteyi tara.” |
| Üretim | Kamil (`youtube-masasi`) | Bütün kanalların içeriğini üretir: konu, senaryo, başlık, kapak, SEO, Shorts. Yüklemez. | “Kamil, video fikri bul.” |
| Dağıtım | Hilmi (`instagram-masasi`) | Hazır paketi bütün platformlara yükler, zamanlar; takvim ve analiz. Üretmez. | “Hilmi, bu haftanın paketlerini yükle.” |
| Müşteri bulma | Özer (`ozer-masasi`) | Site, katalog ya da klasör verirsin: ne satıldığını çıkarır, alıcı firma bulur, mail ve cevap taslağı hazırlar. Fiyat uydurmaz. | “Özer, bu siteye müşteri bul.” |
| İK ve repo | Rasim (`repo-masasi`) | Dış araç için tekrar, lisans ve güvenlik süzgeci; ajan kadrosu. | “Rasim, bu repoyu alalım mı?” |
| Pazarlama | Osman (`urun-masalari`) | Fiyat, rakipler, mağaza sayfası, lansman taslakları. | “Osman, fiyata bir bak.” |
| Oyun | Selman (`urun-masalari`) | Oyun döngüsü, ekonomi, bölüm akışı. Koda dokunmaz. | “Selman, bölümler çok mu zor?” |

### Masa düzeni

Hakkı işi sahibine verir, kuralı koyar, sonucu sorgular; kendisi üretmez, yüklemez.

Akış: **Üretim → Kontrol → Dağıtım → Kontrol.** Üretim masası (Kamil) bütün kanalların içeriğini hazırlar; kontrol ajanları yayından önce bakar; dağıtım masası (Hilmi) bütün platformlara yükler; `dagitim-dogrulayici` canlıda eşitliği denetler.

- Her içerik bütün platformlarda çıkar; biri eksikse iş bitmiş sayılmaz.
- Üretim paketi "TAM" diye işaretler. TAM işaretli paket yüklenir; işaretsiz paket üretime geri döner.

### Ajanlar

| Ajan | Ne yapar | Kim çağırır |
|---|---|---|
| `kaynak-dogrulayici` | Ayet, hadis, alıntı, tarih ve isimleri kaynaktan kontrol eder; metni değiştirmez. | Üretim, Hakkı |
| `kullanici-test-uzmani` | Uygulamayı simülatörde ilk kez açan biri gibi kullanır, takıldığı yeri ekran görüntüsüyle yazar. | Tasarım, Oyun |
| `video-yapimcisi` | Onaylı senaryodan kodla seslendirmeli, altyazılı dikey video üretir. | Üretim |
| `video-elestirmeni` | Videoyu yayından önce 15 maddelik listeyle ölçer. | Üretim |
| `icerik-yazari` | Kanca, senaryo, açıklama ve sabit yorum yazar. | Üretim |
| `stil-danismani` | Videoya ya da görsele 2-3 stil önerir (Lemo-Opuscar ayrıca kurulur). | Üretim |
| `kamil-jr` | Haftada birkaç kez trendleri tarar, kaynaklı kısa rapor yazar. | Üretim |
| `ozer-bulucu` | Herkese açık kaynaklardan alıcı olabilecek firmaları bulur, tekrarları atar. | Müşteri bulma |
| `ozer-cevap` | Tek müşteri mailine cevap taslağı yazar; rakamı yalnız fiyat dosyasından alır. | Müşteri bulma |
| `dagitim-dogrulayici` | Yüklenen ve zamanlanan içeriğin bütün platformlarda eşit olup olmadığına bakar, boş günleri listeler; yalnız okur. | Dağıtım, Hakkı |
| `panel-operatoru` | İsteğe bağlı yerel sosyal medya panelinin ve sayım betiklerinin bakımını yapar; hesaplara dokunmaz. | Hakkı |
| `yazilimci` | Tek iş emrini ayrı dalda yapar, test ve derlemeyi çalıştırır; push etmez. | Yazılım |
| `yukleyici` | Onayladığın tek paketi yükler, zamanlar ve planlı listeden doğrular. | Dağıtım |

Masaların kullandığı bazı skill ve ajanlar üçüncü tarafa ait, bu depoda gelmez.

### Hakkı'nın yapmadıkları

- Senin adına gönderi ya da mesaj yollamaz; taslağı hazırlar, "Gönder"e sen basarsın.
- Mağazaya uygulama yüklemez.
- Force push yapmaz.
- Sır ya da anahtar değerini hiçbir yere yazmaz.
- Sen "kur" demeden araç kurmaz.

Bunlar skill dosyalarına yazılmış kurallar, teknik bir kilit değil. İzin ayarları yine senin elinde.

## İçinde ne var

Skill dosyaları, ajanlar ve sayfalar Türkçe. Yalnız README'ler çevrildi.

| Klasör | İçerik |
|---|---|
| `skills/hakki/` | CEO skill'i, ortak "takılınca" sırası, `duzeltmeler.py` (kendi yazdığın mesajları oturum dökümlerinden toplar; model ve ağ kullanmaz) |
| `skills/*-masasi/`, `skills/urun-masalari/` | Masalar: yazılım, eğitim, yardım, finans, güvenlik, tasarım, hukuk, denetim, YouTube, Instagram, İK ve repo, müşteri bulma, pazarlama ve oyun |
| `agents/` | Kaynak doğrulayıcı, kullanıcı test uzmanı, video yapımcısı ve eleştirmeni, içerik yazarı, stil danışmanı, Kamil Jr., firma bulucu ve cevap yazarı, dağıtım doğrulayıcı, panel operatörü, yazılımcı, yükleyici |
| `sablonlar/` | Boş kayıt ve karne şablonları, denetim standartları, örnek "Canlıya al" kuralı |
| `sayfalar/` | Örnek verili, yerel HTML ofis sayfaları |
| `panel/` | İsteğe bağlı sosyal medya paneli: YouTube, Instagram, Facebook ve X'te planlanan ve yayınlanan içerik ile sayılar tek yerel sayfada. Örnek veriyle anahtarsız açılır. Kurulum: [panel/KURULUM.md](panel/KURULUM.md) |
| `araclar/ucretsiz` | Angarya metin işini yerel bir yönlendiriciyle ücretsiz modele gönderen küçük betik |

Alıp kendi düzenine koyabileceğin kurallar: ajanı kendi arşivinden işe alıp pasife çekmek, "denetleyen üretmez", geri alınamayan işler için DUR listesi, takılınca izlenecek sıra.

## Kurulum

```bash
mkdir -p ~/.claude/skills ~/.claude/agents
```

```bash
cp -Rn skills/* ~/.claude/skills/
```

```bash
cp -n agents/*.md ~/.claude/agents/
```

```bash
cp -Rn sayfalar sablonlar/kayit.md sablonlar/zevk.md sablonlar/karne.md sablonlar/gorev-takvimi.md sablonlar/devir.md ~/.claude/skills/hakki/
```

```bash
mkdir -p ~/.claude/skills/hakki/denetim ~/.claude/skills/hakki/oneriler && cp -n sablonlar/standartlar.md ~/.claude/skills/hakki/denetim/
```

```bash
cp -n sablonlar/repo-kayit.md ~/.claude/skills/repo-masasi/kayit.md; cp -n sablonlar/kadro.md ~/.claude/skills/repo-masasi/
```

İsteğe bağlı: `araclar/ucretsiz` dosyasını `~/.local/bin/` altına koy. Yerel bir [OmniRoute](KAYNAKLAR.md) sunucusu ve `~/.config/ucretsiz.env` içinde bir anahtar ister.

Sonra metinlerdeki `<kök>` (projelerinin klasörü) ve `<proje>` (tek proje) yer tutucularını kendi yollarınla değiştir.

## Kullanmadan önce oku

- `sablonlar/CLAUDE.md.ornek` oturumlara **sormadan merge ve push** izni verebilir. Okumadan ekleme.
- `duzeltmeler.py` bilgisayarındaki bütün Claude Code oturum dökümlerini okur. Çıktısını dışarı gönderme.
- Hukuk masası hukuki tavsiye vermez.
- Üçüncü taraf skill, ajan ve araçlar bu depoda yok; listesi [KAYNAKLAR.md](KAYNAKLAR.md) içinde. Kuruluysa Hakkı onları da kullanır, değilse atlar.
- Bazı kurallar Claude masaüstü uygulamasının oturum araçlarına (`list_sessions`, `send_message`) dayanır.
- `masalar.html` ve `ofis.html` yazı tiplerini Google Fonts'tan yükler (SIL OFL). İnternetsiz kullanacaksan `<link>` satırını sil, sistem fontu devreye girer.

## Diğer araçlarda kullanım

Codex, Cursor, Antigravity, Gemini CLI ve ChatGPT için kısa giriş dosyaları var. Masa kuralları oralara da taşınır; başka oturuma iş yollamak yalnız Claude Code'da çalışır. Denenen tek araç Antigravity, o da tek bir planlama denemesiyle. Kurulum ve sınırlar: [KURULUM-DIGER.md](KURULUM-DIGER.md).

## Gizlilik ve veri

- **Bize veri gelmez.** Hakkı'nın sunucusu, telemetrisi, analitiği yok; bilgisayarında duran dosyalardan ibaret. Depoda dışarıya uzanan üç şey var: `masalar.html` ve `ofis.html` açılınca yazı tiplerini Google Fonts'tan yükler, `ucretsiz` aşağıda anlatıldığı gibi çalışır, isteğe bağlı panel de kendi anahtarlarınla kurarsan sayılarını YouTube ve Meta API'lerinden okur. Kurduğun üçüncü taraf araçlar ve Claude'un senin için yaptıkları (web araması, `git push`, bağladığın servisler) kendi şartlarına tabidir.
- **Yazdıkların yapay zekâ sağlayıcına gider.** Mesajların ve Claude'un okuduğu dosyalar, kullandığın hesabın sağlayıcısına (Claude kullanıyorsan Anthropic) gönderilir ve onun şartlarına tabidir.
- **`ucretsiz` isteğe bağlı.** Betik yalnız kendi bilgisayarındaki yönlendiriciye (`127.0.0.1`) bağlanır, yönlendirici de metni dışarıdaki ücretsiz model servislerine iletir. Ona şifre, anahtar ya da kişisel veri verme. Sır dosyasına benzeyen dosya adlarını reddeder ama içeriği incelemez. Kurduysan masalar angarya metin işini kendiliğinden ona gönderebilir.
- **Kayıtlar diskinde durur.** `kayit.md`, `zevk.md` ve `karne.md` yerel dosyalardır. Claude bunları okuduğunda içerikleri her şey gibi sağlayıcına gider. `~/.claude` klasörünü git'te tutuyorsan `.gitignore` dosyasına şunları ekle:

```gitignore
kayit.md
profil.md
kadro.md
zevk.md
karne.md
.son-tarama
skills/hakki/oneriler/
skills/hakki/devir/
skills/hakki/denetim/
skills/hakki/sayfalar/
```

`duzeltmeler.py` oturum geçmişini bilgisayarında okur ve kendisi hiçbir yere bir şey göndermez; yalnız son taramanın zamanını `.son-tarama` dosyasına yazar. Ama Hakkı onu bir oturumda çalıştırırsa çıktısı konuşmaya girer, yani sağlayıcına gider.

## Lisans

MIT, bkz. [LICENSE](LICENSE).

## İletişim

Soru ve geri bildirim: [info@cakapps.com](mailto:info@cakapps.com) · GitHub Issues
