# Sosyal medya paneli (isteğe bağlı)

*[English below](#english)*

Hesaplarının planlanan ve yayınlanan içeriğini, takipçi ve görüntüleme sayılarını tek yerel sayfada gösterir: YouTube, Instagram, Facebook, X. Bir içerik bir platformda çıkıp ötekinde çıkmadıysa "Eksik" diye işaretler.

**Yapmadıkları:** gönderi yayınlamaz, zamanlamaz, yorum yazmaz, hesaplarına hiçbir şey yazmaz. Yalnız okur. Sayfa yalnız senin bilgisayarında açılır (`127.0.0.1`).

## Önce örneğe bak (anahtar gerekmez)
Python 3 yeterli, ek paket yok (sayım için ayrıca `curl`; macOS ve Windows'ta hazır gelir). Deponun içinden:

```bash
python3 panel/sunucu.py
```

Uydurma verili panel tarayıcıda açılır. Sunucusuz tek dosya istersen `python3 panel/build_panel.py`, sonra `panel/panel.html`.

## Kendi hesaplarınla kur
1. Paneli projelerinin yanına kopyala ve orada çalış (`<kök>` projeler klasörün):

```bash
cp -Rn panel <kök>/Panel && cd <kök>/Panel && cp -n ayar.ornek.json ayar.json && mkdir -p veri
```

2. `ayar.json` dosyasını doldur:
   - `platformlar`: kullanmadığını `false` yap. `meta`, Instagram ile Facebook'u birlikte açar.
   - `hesaplar`: her hesap için kısa `id`, görünen `ad`, içeriğin çıkması gereken `yerler`.
   - `youtube`: `@kullaniciadi` ya da kanal kimliği. `facebook_sayfa`: Facebook sayfasının kimliği; Instagram hesabı bu sayfaya bağlı olmalı.
3. İçeriklerini `veri/icerik.json` dosyasına yaz (elle ya da `panel-operatoru` ajanıyla). Örnek: `ornek-veri/icerik.json`.
   - `durum`: `hazır`, `planlı` ya da `yayında`. `tarih`: UTC, `2026-01-31T16:00:00Z` biçiminde; panel `saat_dilimi` ayarına göre gösterir.
   - YouTube'da `kimlik` video kimliğidir, sayılar onunla eşleşir. Instagram gönderisi önce `link`, sonra başlık, sonra yayın saatiyle (20 dakika) eşleşir. Yanlış eşleşme olursa `link` yaz.
4. `python3 sunucu.py` ile aç, "Şimdi yenile"ye bas.

`ayar.json`, `veri/` ve `panel.html` bu deponun `.gitignore` dosyasındadır. Kopyaladığın klasör başka bir git deposundaysa oraya da ekle.

## Sayılar nereden gelir

| Sayı | Kaynak | Anahtar |
|---|---|---|
| YouTube abone, görüntüleme, beğeni, yorum | YouTube Data API v3 | gerekir |
| Instagram takipçi ve son 50 gönderinin sayıları | Meta Graph API | gerekir |
| Facebook sayfa takipçisi | Meta Graph API | gerekir |
| Facebook gönderi sayıları | elle | yok |
| X | elle (sayım betiği yok) | yok |

Sayım kendiliğinden çalışmaz; "Şimdi yenile"ye basınca ya da `python3 youtube_canli.py`, `python3 meta_canli.py`, `python3 build_panel.py` sırasıyla çalışır. Yapay zekâ kullanmaz.

**Elle sayı:** `veri/elle.json` dosyasına yaz (örnek: `ornek-veri/elle.json`). Bütün platformlarda geçerlidir, yani paneli hiç anahtarsız da kullanabilirsin. API'den sayı gelirse o gösterilir; elle girilen "elle" diye işaretlenir.

## Anahtarlar
Anahtarı kendin alır, kendin kaydedersin. Sohbete yapıştırma; Hakkı ve ajanlar anahtar istemez.

- **YouTube:** [Google Cloud Console](https://console.cloud.google.com/) içinde proje aç, "YouTube Data API v3"ü etkinleştir, "Credentials" bölümünden API anahtarı oluştur ve anahtarı yalnız bu API ile sınırla.
- **Meta:** [Meta for Developers](https://developers.facebook.com/) içinde uygulama aç, Graph API Explorer'dan sayfanın bağlı olduğu hesapla erişim anahtarı al. Yalnız okuma izinleri: `pages_show_list`, `pages_read_engagement`, `instagram_basic`, `instagram_manage_insights`. Kısa ömürlü anahtar birkaç saatte, uzun ömürlüsü yaklaşık 60 günde biter; bitince yenile. Yayınlama izni verme.

Kaydet (komut değeri ayrıca sorar, komut geçmişine yazılmaz):

macOS:

```bash
security add-generic-password -U -a "$USER" -s panel-youtube-key -w
```

```bash
security add-generic-password -U -a "$USER" -s panel-meta-key -w
```

Linux (`secret-tool` kuruluysa):

```bash
secret-tool store --label="panel" service panel-youtube-key
```

```bash
secret-tool store --label="panel" service panel-meta-key
```

Windows ya da anahtar deposu yoksa: `PANEL_YOUTUBE_KEY` ve `PANEL_META_KEY` ortam değişkenleri. Ortam değişkeni varsa önce o okunur.

Anahtar yoksa sayım betiği nedenini yazıp durur, internete çıkmaz; panel elindeki sayılarla açılmaya devam eder.

## English
An optional local page that shows planned and published content and the numbers of your YouTube, Instagram, Facebook and X accounts, and flags content missing on a platform. It only reads: it never posts, schedules, comments or changes an account. The interface is in Turkish.

- **Try it without keys:** `python3 panel/sunucu.py` opens the panel with made-up sample data. Python 3 only, no packages.
- **Set it up:** copy `panel/` next to your projects, copy `ayar.ornek.json` to `ayar.json`, switch platforms on or off, list your accounts, and put your content in `veri/icerik.json` (see `ornek-veri/` for the format).
- **Numbers:** YouTube Data API v3 and Meta Graph API when you press the refresh button ("Şimdi yenile"). X numbers and Facebook post numbers are typed by hand into `veri/elle.json`; every platform can be filled in this way, so keys are optional.
- **Keys:** you create them yourself in Google Cloud Console and Meta for Developers (read-only permissions, listed above) and store them in your system keychain as `panel-youtube-key` and `panel-meta-key`, or in the environment variables `PANEL_YOUTUBE_KEY` and `PANEL_META_KEY`. Never paste a key into the chat.
- **Without a key** the counting script explains what is missing and stops before any network call.
