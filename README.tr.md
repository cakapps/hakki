[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

# Hakkı

**Jarvis bir hikâye, Hakkı gerçek.** Zırhı yok, hologramı yok, kadife sesi de yok. Claude Code için düz metin dosyalarıyla çalışan bir "CEO ve masalar" düzeni.

İşi bir kez söylersin. Hangi masanın, hangi oturumun, hangi ajanın çalışacağına Hakkı karar verir, sonucu denetler ve sana tek rapor getirir.

## Token'ın hesabını tutar

Tasarruf Hakkı'nın uzmanlık alanı. Skill'inde yazan kurallar şunlar:

- Proje oturumları ucuz modelde çalışır.
- Aynı anda tek oturum çalışır.
- Angarya metin işi ücretsiz modellere gider (`ucretsiz`).
- Uzayan geçmiş `/compact` ile kısaltılır.
- Oturuma kısa mesajla tek iş verilir.
- Sonuç tek ucuz komutla doğrulanır.

**Peki sesli kontrol?** Sesli asistan konuşmanı yazıya döker, konuşmanın bağlamını da yanında taşır. Bunların hepsi token demek. Burada işi yazarsın: kısa bir cümle, arada ses katmanı yok. Aradaki farkı ölçmedik, o yüzden bizden yüzde duymayacaksın.

## İçinde ne var

Skill dosyaları, ajanlar ve sayfalar Türkçe. Yalnız README'ler çevrildi.

| Klasör | İçerik |
|---|---|
| `skills/hakki/` | CEO skill'i, ortak "takılınca" sırası, `duzeltmeler.py` (kendi yazdığın mesajları oturum dökümlerinden toplar; model ve ağ kullanmaz) |
| `skills/*-masasi/`, `skills/urun-masalari/` | Masalar: güvenlik, tasarım, hukuk, denetim, YouTube, Instagram, İK ve repo, pazarlama ve oyun |
| `agents/` | Kaynak doğrulayıcı, kullanıcı test uzmanı, video yapımcısı ve eleştirmeni, içerik yazarı, stil danışmanı, Kamil |
| `sablonlar/` | Boş kayıt ve karne şablonları, denetim standartları, örnek "Canlıya al" kuralı |
| `sayfalar/` | Örnek verili, yerel HTML ofis sayfaları |
| `araclar/ucretsiz` | Angarya metin işini yerel bir yönlendiriciyle ücretsiz modele gönderen küçük betik |

Alıp kendi düzenine koyabileceğin kurallar: ajanı kendi arşivinden işe alıp pasife çekmek, "denetleyen üretmez", geri alınamayan işler için DUR listesi, takılınca izlenecek sıra.

## Kurulum

```bash
cp -Rn skills/* ~/.claude/skills/
```

```bash
cp -n agents/*.md ~/.claude/agents/
```

```bash
cp -Rn sayfalar sablonlar/kayit.md sablonlar/zevk.md sablonlar/karne.md ~/.claude/skills/hakki/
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

- **Bize veri gelmez.** Hakkı'nın sunucusu, telemetrisi, analitiği yok; bilgisayarında duran dosyalardan ibaret. Depoda dışarıya uzanan iki şey var: `masalar.html` ve `ofis.html` açılınca yazı tiplerini Google Fonts'tan yükler, `ucretsiz` de aşağıda anlatıldığı gibi çalışır. Kurduğun üçüncü taraf araçlar ve Claude'un senin için yaptıkları (web araması, `git push`, bağladığın servisler) kendi şartlarına tabidir.
- **Yazdıkların yapay zekâ sağlayıcına gider.** Mesajların ve Claude'un okuduğu dosyalar, kullandığın hesabın sağlayıcısına (Claude kullanıyorsan Anthropic) gönderilir ve onun şartlarına tabidir.
- **`ucretsiz` isteğe bağlı.** Betik yalnız kendi bilgisayarındaki yönlendiriciye (`127.0.0.1`) bağlanır, yönlendirici de metni dışarıdaki ücretsiz model servislerine iletir. Ona şifre, anahtar ya da kişisel veri verme. Sır dosyasına benzeyen dosya adlarını reddeder ama içeriği incelemez. Kurduysan masalar angarya metin işini kendiliğinden ona gönderebilir.
- **Kayıtlar diskinde durur.** `kayit.md`, `zevk.md` ve `karne.md` yerel dosyalardır. Claude bunları okuduğunda içerikleri her şey gibi sağlayıcına gider. `~/.claude` klasörünü git'te tutuyorsan `.gitignore` dosyasına şunları ekle:

```gitignore
kayit.md
zevk.md
karne.md
.son-tarama
skills/hakki/oneriler/
skills/hakki/denetim/
skills/hakki/sayfalar/
```

`duzeltmeler.py` oturum geçmişini bilgisayarında okur ve kendisi hiçbir yere bir şey göndermez; yalnız son taramanın zamanını `.son-tarama` dosyasına yazar. Ama Hakkı onu bir oturumda çalıştırırsa çıktısı konuşmaya girer, yani sağlayıcına gider.

## Lisans

MIT, bkz. [LICENSE](LICENSE).
