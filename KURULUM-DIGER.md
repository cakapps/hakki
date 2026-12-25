# Diğer araçlarda kurulum

*English: setup notes for Codex, Cursor, Antigravity, Gemini CLI and ChatGPT. The rules and skill files are in Turkish. Only Antigravity was tried (one planning run); the others are untested.*

Kuralların tek kaynağı `skills/`. `AGENTS.md`, `GEMINI.md` ve `.cursor/rules/hakki.mdc` ona işaret eden kısa giriş dosyalarıdır. Aşağıdaki biçimler 11 Aralık 2026'da resmi belgelerden okundu; araçlar sık değişiyor.

| Araç | Durum |
|---|---|
| Claude Code | asıl hedef ([README](README.md)) |
| Antigravity CLI (`agy`) | denendi, yalnız planlama: [sonuç](uyarlamalar/agy-deneme.md) |
| Codex | test edilmedi |
| Cursor | test edilmedi |
| Gemini CLI | test edilmedi |
| ChatGPT | test edilmedi |

## Ortak yol: proje klasörüne kur
Codex, Cursor, Antigravity ve Gemini CLI'ın dördü de belgelerinde `.agents/skills/` klasörünü okuduğunu söylüyor. Bu depoyu indir, sonra deponun içinden (`<proje>` kendi proje klasörün):

```bash
mkdir -p <proje>/.agents/skills && cp -Rn skills/* <proje>/.agents/skills/
```

```bash
cp -n AGENTS.md <proje>/
```

Projende zaten `AGENTS.md` varsa `cp -n` üzerine yazmaz; içeriği elle ekle.

## Codex
- Skill'ler: `.agents/skills/` (depo) ya da `~/.agents/skills/` (kullanıcı). `$` yazarak ya da `/skills` ile çağrılır.
- Talimat: proje kökünden çalışma klasörüne kadar `AGENTS.md`; genel için `~/.codex/AGENTS.md`. Toplam sınır varsayılan 32 KiB.
- Belgeler: [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [skill](https://learn.chatgpt.com/docs/build-skills) · [alt ajanlar](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [agents.md](https://agents.md/)

## Cursor
11 Aralık 2026'da `cursor.com/docs` adresleri `docs.grok.com/build` adresine yönlendiriyordu; sayfalar ürünü "Grok Build" diye adlandırıyor ve `.cursor/` yollarını okuyor.
- `AGENTS.md` (kök ve alt klasörler), `.cursor/rules/*.mdc` (`description`, `globs`, `alwaysApply`).
- Skill'ler: `.agents/skills/` ya da `.cursor/skills/`; belgeye göre `.claude/skills/` de okunur.

```bash
mkdir -p <proje>/.cursor/rules && cp -n .cursor/rules/hakki.mdc <proje>/.cursor/rules/
```

- Belgeler: [kurallar](https://docs.grok.com/build/agents-window/rules) · [skill](https://docs.grok.com/build/agents-window/skills) · [alt ajanlar](https://docs.grok.com/build/agents-window/subagents)

## Antigravity (`agy`)
- Talimat: `AGENTS.md`, `GEMINI.md` ya da `.agents/rules/*.md`. Skill'ler: `.agents/skills/`; genel için `~/.gemini/config/skills/`.
- Belgeye göre kural dosyası ve skill gövdesi için 24 KB sınırı var; bu depodaki dosyalar altında.
- `agents/` klasörünü olduğu gibi kopyalama: dosyalardaki araç adları Claude'a özgü ve belge, yanlış araç adının alt ajanı kilitleyebileceğini söylüyor.
- Belgeler: [kurallar](https://antigravity.google/docs/rules-workflows) · [skill](https://antigravity.google/docs/skills) · [alt ajanlar](https://antigravity.google/docs/subagents) · [etkileşimsiz kullanım](https://antigravity.google/docs/cli/headless)

## Gemini CLI
Google'ın [duyurusuna](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/) göre Gemini CLI 18 Haziran 2026'dan beri ücretsiz ve bireysel abonelik (AI Pro, Ultra) kullanıcılarına hizmet vermiyor; kurumsal lisans ve ücretli API anahtarıyla sürüyor. Diğerleri için Antigravity.

Uzantı olarak (`gemini-extension.json`; `skills/` kendiliğinden gelir):

```bash
gemini extensions install https://github.com/cakapps/hakki
```

Uzantı `agents/` klasörünü de alt ajan olarak yüklemeye çalışır (belgede önizleme özelliği). O dosyalar Claude için yazıldı; yüklenmeyebilir, denenmedi.

Ayrı `.gemini/commands/*.toml` komutu eklenmedi; skill'ler yeterli.
- Belgeler: [GEMINI.md](https://geminicli.com/docs/cli/gemini-md/) · [uzantılar](https://geminicli.com/docs/extensions/reference/) · [komutlar](https://geminicli.com/docs/cli/custom-commands/) · [skill](https://geminicli.com/docs/cli/skills/)

## ChatGPT
Dosya biçimi yok, kopyala yapıştır:
1. Bir Project aç, "Project settings" içindeki "Instructions" alanına [uyarlamalar/chatgpt-talimat.md](uyarlamalar/chatgpt-talimat.md) metnini yapıştır.
2. İstersen ilgili `SKILL.md` dosyalarını projeye dosya olarak ekle.

- Karakter sınırı resmi yardım sayfalarında bulunamadı. Metin yaklaşık 2.200 karakter; kutu kabul etmezse kısalt.
- Custom GPT yolu önerilmez: OpenAI yardım sayfasına göre kişisel hesaplarda yeni GPT açılamıyor ve GPT'ler emekliye ayrılıyor.
- Skill yükleme yardım sayfasına göre yalnız bazı kurumsal planlarda (Business, Enterprise, Healthcare, Edu) var; bu depoyla denenmedi.
- Belgeler: [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [GPT'ler](https://help.openai.com/en/articles/8554397-creating-a-gpt) · [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## Ne çalışır, ne çalışmaz
"Var" aracın belgesinde böyle bir özellik olduğu anlamına gelir, Hakkı ile denendiği anlamına değil.

| Özellik | Claude Code | Codex | Cursor | Antigravity | Gemini CLI | ChatGPT |
|---|---|---|---|---|---|---|
| Kural ve masa mantığı | evet | beklenir | beklenir | denendi (planlama) | beklenir | talimat metniyle |
| `skills/` dosyaları | evet | var | var | denendi (okudu) | var | dosya olarak ekle |
| Alt ajan | evet | var (kendi TOML biçimi) | var | var | önizleme | doğrulanmadı |
| Bu depodaki `agents/` dosyaları | evet | doğrudan değil | denenmedi | olduğu gibi kullanma | denenmedi | hayır |
| Oturum listeleme, başka oturuma iş yollama | yalnız Claude Code (masaüstü) | hayır* | hayır* | hayır* | hayır* | hayır |
| Oturum açma, oturum modelini değiştirme, kullanım ölçme | yalnız Claude Code | Hakkı bunu yapmaz | Hakkı bunu yapmaz | Hakkı bunu yapmaz | Hakkı bunu yapmaz | hayır |
| `duzeltmeler.py` | yalnız Claude Code | hayır | hayır | hayır | hayır | hayır |
| `ucretsiz` (yerel yönlendirici ister) | evet | komut çalıştırabiliyorsa, denenmedi | aynı | aynı | aynı | hayır |
| "Canlıya al" kalıcı izni | isteğe bağlı | `AGENTS.md`: yalnız istenince | aynı | aynı | aynı | hayır |

Oturum açamayan araçlarda masa düzeninin nasıl yürüdüğü: [skills/hakki/masa-duzeni.md](skills/hakki/masa-duzeni.md), bölüm 5 (denenmedi).

\* Okunan belgelerde, ayrı oturumlar arasında Hakkı'nın kullanabileceği bir mesajlaşma bulunamadı. Bazı araçlar kendi alt ajanlarıyla oturum içinde mesajlaşabiliyor.

Masalardaki üçüncü taraf skill'ler ([KAYNAKLAR.md](KAYNAKLAR.md)) bu araçlarda ayrıca kurulur ve çalışıp çalışmadıkları doğrulanmadı. Gizlilik: yazdıkların ve aracın okuduğu dosyalar o aracın sağlayıcısına gider.
