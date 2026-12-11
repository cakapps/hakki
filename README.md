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

## Using it in other tools

There are short entry files for Codex, Cursor, Antigravity, Gemini CLI and ChatGPT. The desk rules carry over; messaging other sessions works only in Claude Code. Only Antigravity was tried, with one planning run. Setup and limits (in Turkish): [KURULUM-DIGER.md](KURULUM-DIGER.md).

## Privacy and data

- **Nothing comes to us.** Hakkı has no server, no telemetry and no analytics; it is files on your computer. Two things in this repository reach outside: opening `masalar.html` or `ofis.html` loads fonts from Google Fonts, and `ucretsiz` works as described below. Third-party tools you install, and what Claude does for you (web search, `git push`, connected services), follow their own terms.
- **What you type goes to your AI provider.** Your messages and the files Claude reads are sent to the provider of the account you use (Anthropic, if you use Claude) and fall under its terms.
- **`ucretsiz` is optional.** The script only connects to a router on your own computer (`127.0.0.1`), and that router forwards the text to external free model services. Do not give it passwords, keys or personal data. It refuses file names that look like secret files but does not inspect content. Once installed, the desks may send it grunt text work on their own.
- **Your logs stay on your disk.** `kayit.md`, `zevk.md` and `karne.md` are local files; when Claude reads them, their content goes to your provider like anything else. If you keep `~/.claude` in git, add this to its `.gitignore`:

```gitignore
kayit.md
zevk.md
karne.md
.son-tarama
skills/hakki/oneriler/
skills/hakki/denetim/
skills/hakki/sayfalar/
```

`duzeltmeler.py` reads your session history on your computer and sends nothing itself; it only writes the time of the last scan to `.son-tarama`. But when Hakkı runs it inside a session, its output becomes part of the conversation and therefore goes to your provider.

## License

MIT, see [LICENSE](LICENSE).
