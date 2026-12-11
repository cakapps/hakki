[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

> Machine-translated, not reviewed.

# Hakkı

**Jarvis is a story. Hakkı is real.** No suit, no hologram, no velvet voice: a "CEO and desks" setup for Claude Code that runs on plain text files.

You state a job once. Hakkı decides which desk, which session and which agent will work on it, checks the result and gives you one report.

## Careful with tokens

Saving tokens is Hakkı's home turf. These rules are written into its skill:

- Project sessions run on a cheaper model.
- Only one session works at a time.
- Grunt text work goes to free models (`ucretsiz`).
- Long histories are shortened with `/compact`.
- A session gets a short message with a single job.
- Results are verified with one cheap command.

**Why not voice?** Voice assistants turn your speech into text and carry the conversation context along, and all of that costs tokens. Here you type the job instead: one short sentence, no voice layer. We have not measured the difference, so you get no percentage from us.

## What is inside

The skill files, agents and pages are written in Turkish. Only the READMEs are translated.

| Folder | Contents |
|---|---|
| `skills/hakki/` | The CEO skill, the shared "when stuck" routine, `duzeltmeler.py` (collects your own messages from session transcripts; no model, no network) |
| `skills/*-masasi/`, `skills/urun-masalari/` | Desks: security, design, legal, audit, YouTube, Instagram, hiring and repos, marketing and games |
| `agents/` | Source checker, user tester, video producer and critic, content writer, style advisor, Kamil |
| `sablonlar/` | Empty logs and scorecards, audit standards, an example "ship it" rule |
| `sayfalar/` | Local HTML office pages with sample data |
| `araclar/ucretsiz` | A small script that sends grunt text work to free models through a local router |

Rules worth stealing: hiring agents from your own archive and retiring them, "the checker does not produce", a stop list for actions that cannot be undone, and a fixed order for getting unstuck.

## Install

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

Optional: put `araclar/ucretsiz` in `~/.local/bin/`. It needs a local [OmniRoute](KAYNAKLAR.md) server and a key in `~/.config/ucretsiz.env`.

Then replace the `<kök>` (your projects folder) and `<proje>` (one project) placeholders with your own paths.

## Read before you use it

- `sablonlar/CLAUDE.md.ornek` can let sessions **merge and push without asking**. Do not add it unread.
- `duzeltmeler.py` reads every Claude Code session transcript on your computer. Do not send its output anywhere.
- The legal desk does not give legal advice.
- Third-party skills, agents and tools are not in this repository; see [KAYNAKLAR.md](KAYNAKLAR.md). Hakkı uses them if you have them installed and skips them if you do not.
- Some rules depend on the session tools of the Claude desktop app (`list_sessions`, `send_message`).
- `masalar.html` and `ofis.html` load fonts from Google Fonts (SIL OFL). Delete the `<link>` line to work offline; system fonts take over.

## License

MIT, see [LICENSE](LICENSE).
