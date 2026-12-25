[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

> Machine-translated, not reviewed.

# Hakkı

**Jarvis is a story. Hakkı is real.** No suit, no hologram, no velvet voice: a "CEO and desks" setup for Claude Code that runs on plain text files.

You state a job once. Hakkı decides which desk, which session and which agent will work on it, checks the result and gives you one report.

## Careful with tokens

Saving tokens is Hakkı's home turf. These rules are written into its skill:

- Project sessions run on a cheaper model.
- Sessions take turns when the usage limit is tight; two never write to the same file.
- Grunt text work goes to free models (`ucretsiz`).
- Long histories are shortened with `/compact`.
- A session gets a short message with a single job.
- Results are verified with one cheap command.

**Why not voice?** Voice assistants turn your speech into text and carry the conversation context along, and all of that costs tokens. Here you type the job instead: one short sentence, no voice layer. We have not measured the difference, so you get no percentage from us.

## First it gets to know you

On first run Hakkı asks up to six short questions, one at a time, all skippable: what you do, what eats your time, what you want to hand off, what it must never do without asking, your limit, and how you want answers. With your permission it looks only at the names of your project folders.

Every setup has three fixed roles: Hakkı (hands out work), Hiring (builds the roster) and Audit (checks). Hiring brings in the ready desk that matches your answer (you said video: Kamil produces, Lale checks the look, Hilmi publishes; you said code: Kerem writes it, Lale checks the look, Sina the security) and writes a new one only if none fits. It starts with 2-3 work desks; if you need more, it proposes them all and sets them up one by one. Nothing is set up without your approval, and the next desk waits for the previous one's first job. Two weeks later it proposes closing unused desks or opening missing ones. Say “yeniden tanışalım” (“let's get acquainted again”) to redo the questions. If you skip them or say “later”, only those three roles run. Unless you say otherwise, files live in `~/Hakki-isler`.

Your answers live in `~/.claude/skills/hakki/profil.md`; you can edit it. The desks below are ready-made examples. On an existing installation `cp -Rn` overwrites nothing: new desk files are added but your old `hakki` routing stays (the new desks ask before stepping in). For the new flow, run the install commands below first, then this from inside the repository; it replaces only the `SKILL.md` files and keeps the old ones as `SKILL.md.yedek` (restore your `<kök>` edits from there):

```bash
for f in skills/*/SKILL.md; do d=~/.claude/skills/${f#skills/}; [ -f "$d" ] && cp -n "$d" "$d.yedek"; cp "$f" "$d"; done
```

## The crew: who does what

### How Hakkı works

1. **Takes the job.** Restates it in one sentence; asks a single question only if it is truly unclear.
2. **Checks the inventory.** Which desks, sessions and agents are available?
3. **Plans.** Who does what, in which order, at roughly what cost.
4. **Hands it out.** Sessions get only one job at a time.
5. **Checks.** Re-verifies critical and high findings in the code itself.
6. **Reports once.** What is done, what is waiting, which decision is yours.

If an agent is missing, it looks at the active ones first, then in your own archive (`~/.claude/agents-disabled`) and hires the right one. If there is none, it writes a new agent, but asks you first. An agent that is no longer needed goes back to the archive at the monthly roster review.

### Desks

| Desk | Referee | What it does | Say this |
|---|---|---|---|
| Software | Kerem (`yazilim-masasi`) | Does the code, website and app work, on a separate branch with tests. Never approves its own work. | “Kerem, fix this bug.” |
| Education | Elif (`egitim-masasi`) | Lesson material, exam drafts, parent and school letters. | “Elif, prepare tomorrow’s lesson.” |
| Aid | Hasan (`yardim-masasi`) | Foundation work: campaign text, donor letters, record summaries. Never moves money. | “Hasan, draft a thank-you letter.” |
| Finance | Nur (`finans-masasi`) | Income and expense records and summaries. No investment advice, no money movement. | “Nur, summarise this month.” |
| Security | Sina (`guvenlik-masasi`) | Holes, leaked secrets, payment locks, hardening. Read-only first. | “Sina, is there a hole in this app?” |
| Design | Lale (`tasarim-masasi`) | Interface, brand consistency, accessibility, diagrams. Suggests a direction first. | “Lale, this screen looks AI-made.” |
| Legal | Faruk (`hukuk-masasi`) | Drafts privacy policies, terms and contracts. Not legal advice. | “Faruk, look at the privacy page.” |
| Audit | Zeynep (`denetim-masasi`) | End-to-end review: architecture, security, usability, tests. | “Zeynep, scan this site.” |
| Production | Kamil (`youtube-masasi`) | Produces the content for every channel: topics, scripts, titles, thumbnails, SEO, Shorts. Does not upload. | “Kamil, find me a video idea.” |
| Distribution | Hilmi (`instagram-masasi`) | Uploads and schedules the finished package on every platform; calendar and analytics. Does not produce. | “Hilmi, upload this week’s packages.” |
| Finding customers | Özer (`ozer-masasi`) | Give it a website, catalog or folder: it works out what is sold, finds possible buyers and drafts emails and replies. Never invents a price. | “Özer, find customers for this site.” |
| Hiring and repos | Rasim (`repo-masasi`) | Screens outside tools for overlap, license and safety; keeps the agent roster. | “Rasim, should we take this repo?” |
| Marketing | Osman (`urun-masalari`) | Pricing, competitors, store page, launch drafts. | “Osman, look at the price.” |
| Games | Selman (`urun-masalari`) | Game loop, economy, level flow. Does not touch the code. | “Selman, are the levels too hard?” |

### Desk order

Hakkı hands the job to its owner, sets the rules and asks for the result; it does not produce or upload anything itself.

The flow: **Production → Check → Distribution → Check.** The production desk (Kamil) prepares the content for every channel; the check agents look at it before release; the distribution desk (Hilmi) uploads it to every platform; `dagitim-dogrulayici` checks parity live.

- Every piece goes out on every platform; if one is missing, the job is not done.
- Production marks the package "TAM" (complete). A package marked TAM gets uploaded; an unmarked one goes back to production.

### Agents

| Agent | What it does | Called by |
|---|---|---|
| `kaynak-dogrulayici` | Checks scripture references, quotes, dates and names against sources; does not edit the text. | Production, Hakkı |
| `kullanici-test-uzmani` | Uses the app in a simulator like a first-time user and reports where it got stuck, with screenshots. | Design, Games |
| `video-yapimcisi` | Builds a voiced, subtitled vertical video in code from an approved script. | Production |
| `video-elestirmeni` | Measures a video against a 15-point list before publishing. | Production |
| `icerik-yazari` | Writes hooks, scripts, captions and pinned comments. | Production |
| `stil-danismani` | Suggests 2-3 styles for a video or visual (Lemo-Opuscar is installed separately). | Production |
| `kamil-jr` | Scans trends a few times a week and writes a short report with sources. | Production |
| `ozer-bulucu` | Finds possible buyer companies from public sources and removes duplicates. | Customers |
| `ozer-cevap` | Drafts a reply to one customer email, using only the prices in the price file. | Customers |
| `dagitim-dogrulayici` | Checks that uploaded and scheduled content is the same on every platform and lists empty days; read-only. | Distribution, Hakkı |
| `panel-operatoru` | Maintains the optional local social media panel and its counting scripts; does not touch accounts. | Hakkı |
| `yazilimci` | Does one work order on a separate branch, runs tests and the build; does not push. | Software |
| `yukleyici` | Uploads and schedules one package you approved, then checks it in the planned list. | Distribution |

Some skills and agents the desks use belong to third parties and do not ship in this repository.

### What Hakkı does not do

- Does not send posts or messages for you; it drafts, you press "Send".
- Does not upload apps to a store.
- Does not force push.
- Does not write secret or key values anywhere.
- Does not install a tool until you say "install".

These are rules written into the skill files, not a technical lock. Permission settings stay in your hands.

## What is inside

The skill files, agents and pages are written in Turkish. Only the READMEs are translated.

| Folder | Contents |
|---|---|
| `skills/hakki/` | The CEO skill, the shared "when stuck" routine, `duzeltmeler.py` (collects your own messages from session transcripts; no model, no network) |
| `skills/*-masasi/`, `skills/urun-masalari/` | Desks: software, education, aid, finance, security, design, legal, audit, YouTube, Instagram, hiring and repos, customer finding, marketing and games |
| `agents/` | Source checker, user tester, video producer and critic, content writer, style advisor, Kamil Jr., customer finder and reply writer, distribution verifier, panel operator, developer, uploader |
| `sablonlar/` | Empty logs and scorecards, audit standards, an example "ship it" rule |
| `sayfalar/` | Local HTML office pages with sample data |
| `panel/` | Optional social media panel: planned and published content and numbers for YouTube, Instagram, Facebook and X on one local page. Opens with sample data, no keys needed. Setup: [panel/KURULUM.md](panel/KURULUM.md) |
| `araclar/ucretsiz` | A small script that sends grunt text work to free models through a local router |

Rules worth stealing: hiring agents from your own archive and retiring them, "the checker does not produce", a stop list for actions that cannot be undone, and a fixed order for getting unstuck.

## Install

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

- **Nothing comes to us.** Hakkı has no server, no telemetry and no analytics; it is files on your computer. Three things in this repository reach outside: opening `masalar.html` or `ofis.html` loads fonts from Google Fonts, `ucretsiz` works as described below, and the optional panel, if you set it up with your own keys, reads your numbers from the YouTube and Meta APIs. Third-party tools you install, and what Claude does for you (web search, `git push`, connected services), follow their own terms.
- **What you type goes to your AI provider.** Your messages and the files Claude reads are sent to the provider of the account you use (Anthropic, if you use Claude) and fall under its terms.
- **`ucretsiz` is optional.** The script only connects to a router on your own computer (`127.0.0.1`), and that router forwards the text to external free model services. Do not give it passwords, keys or personal data. It refuses file names that look like secret files but does not inspect content. Once installed, the desks may send it grunt text work on their own.
- **Your logs stay on your disk.** `kayit.md`, `zevk.md` and `karne.md` are local files; when Claude reads them, their content goes to your provider like anything else. If you keep `~/.claude` in git, add this to its `.gitignore`:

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

`duzeltmeler.py` reads your session history on your computer and sends nothing itself; it only writes the time of the last scan to `.son-tarama`. But when Hakkı runs it inside a session, its output becomes part of the conversation and therefore goes to your provider.

## License

MIT, see [LICENSE](LICENSE).

## Contact

Questions and feedback: [info@cakapps.com](mailto:info@cakapps.com) · GitHub Issues
