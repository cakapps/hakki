# Hakkı

Claude Code için "CEO + masalar" düzeni: işi bir kez söylersin, Hakkı hangi masanın, hangi oturumun ve hangi ajanın çalışacağına karar verir, sonucu denetler, tek rapor verir.

## Neler var

| Klasör | İçerik |
|---|---|
| `skills/hakki/` | CEO skill'i, ortak "takılınca" sırası, `duzeltmeler.py` (senin yazdığın mesajları oturum dökümlerinden toplar; model ve ağ kullanmaz) |
| `skills/*-masasi/`, `skills/urun-masalari/` | Masalar: güvenlik, tasarım, hukuk, denetim, YouTube, Instagram, İK/repo, pazarlama ve oyun |
| `agents/` | Kaynak doğrulayıcı, kullanıcı test uzmanı, video yapımcısı ve eleştirmeni, içerik yazarı, stil danışmanı, Kamil |
| `sablonlar/` | Boş kayıt, zevk, karne, kadro, repo kaydı; denetim standartları; "Canlıya al" kuralı örneği |
| `sayfalar/` | Yerel HTML ofis sayfaları (örnek veriyle) |
| `araclar/ucretsiz` | Angarya metin işini yerel bir yönlendirici üzerinden ücretsiz modele gönderen küçük betik |

Öne çıkan kurallar: oturumlara tek tek iş verme, tasarruf kuralları, arşivden ajan çağırma ve pasife alma, "denetleyen üretmez" komisyon düzeni, DUR listesi, takılınca sırası.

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

İsteğe bağlı: `araclar/ucretsiz` dosyasını `~/.local/bin/` altına koy. Yerel bir [OmniRoute](KAYNAKLAR.md) sunucusu ve `~/.config/ucretsiz.env` içinde anahtar ister.

Sonra metinlerdeki `<kök>` ve `<proje>` yer tutucularını kendi klasörlerinle değiştir.

## Dikkat

- `sablonlar/CLAUDE.md.ornek` oturumlara **sormadan merge ve push** izni verebilir. Okumadan ekleme.
- `duzeltmeler.py` bilgisayarındaki tüm Claude Code oturum dökümlerini okur; çıktısını dışarı gönderme.
- Hukuk masası hukuki tavsiye vermez.
- Üçüncü taraf skill, ajan ve araçlar bu depoda yoktur; adları ve lisansları [KAYNAKLAR.md](KAYNAKLAR.md) içinde. Kuruluysa Hakkı onları da kullanır, değilse o satırı atlar.
- Bazı kurallar masaüstü uygulamasının oturum araçlarına (`list_sessions`, `send_message`) dayanır.
- `masalar.html` ve `ofis.html` yazı tiplerini Google Fonts'tan yükler (SIL OFL); internetsiz kullanımda ya da istemiyorsan `<link>` satırını sil, sistem fontu devreye girer.

## English

Hakkı is a "CEO and desks" setup for Claude Code, written in Turkish. You state a job once; a main-session skill picks the desk (security, design, legal, audit, YouTube, Instagram, tooling, marketing/game), hands work to sessions one at a time, "hires" agents from your own archive, checks the results and reports once. Third-party skills and agents are not included; see `KAYNAKLAR.md`. Review `sablonlar/CLAUDE.md.ornek` before using it, since it can grant unattended merge and push.

License: MIT (see `LICENSE`).
