[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

> Maschinell übersetzt, nicht überprüft.

# Hakkı

**Jarvis ist eine Geschichte. Hakkı ist echt.** Keine Rüstung, kein Hologramm, keine Samtstimme: ein Aufbau aus „CEO und Fachtischen" für Claude Code, der mit schlichten Textdateien läuft.

Du sagst den Auftrag einmal. Hakkı entscheidet, welcher Tisch, welche Sitzung und welcher Agent daran arbeitet, prüft das Ergebnis und liefert dir einen einzigen Bericht.

## Sparsam mit Tokens

Tokens sparen ist Hakkıs Heimspiel. Diese Regeln stehen in seinem Skill:

- Projektsitzungen laufen auf einem günstigeren Modell.
- Es arbeitet immer nur eine Sitzung gleichzeitig.
- Textfleißarbeit geht an kostenlose Modelle (`ucretsiz`).
- Lange Verläufe werden mit `/compact` gekürzt.
- Eine Sitzung bekommt eine kurze Nachricht mit genau einer Aufgabe.
- Das Ergebnis wird mit einem einzigen günstigen Befehl geprüft.

**Und Sprachsteuerung?** Ein Sprachassistent macht aus deinen Worten Text und schleppt dazu den Gesprächskontext mit, und das alles kostet Tokens. Hier tippst du den Auftrag: ein kurzer Satz, ohne Sprachschicht. Den Unterschied haben wir nicht gemessen, deshalb bekommst du von uns keine Prozentzahl.

## Was drin ist

Skill-Dateien, Agenten und Seiten sind auf Türkisch. Übersetzt sind nur die READMEs.

| Ordner | Inhalt |
|---|---|
| `skills/hakki/` | Der CEO-Skill, der gemeinsame Ablauf für „wenn es hakt", `duzeltmeler.py` (sammelt deine eigenen Nachrichten aus den Sitzungsprotokollen; ohne Modell, ohne Netz) |
| `skills/*-masasi/`, `skills/urun-masalari/` | Tische: Sicherheit, Design, Recht, Audit, YouTube, Instagram, Personal und Repos, Marketing und Spiele |
| `agents/` | Quellenprüfer, Nutzertester, Videoproduzent und -kritiker, Texter, Stilberater, Kamil |
| `sablonlar/` | Leere Vorlagen für Protokolle und Bewertungen, Auditstandards, Beispielregel „live schalten" |
| `sayfalar/` | Lokale HTML-Büroseiten mit Beispieldaten |
| `araclar/ucretsiz` | Ein kleines Skript, das Textfleißarbeit über einen lokalen Router an kostenlose Modelle schickt |

Regeln zum Abschauen: Agenten aus dem eigenen Archiv einstellen und wieder stilllegen, „wer prüft, produziert nicht", eine Stoppliste für alles, was sich nicht rückgängig machen lässt, und eine feste Reihenfolge, wenn es hakt.

## Installation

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

Optional: Lege `araclar/ucretsiz` nach `~/.local/bin/`. Dafür braucht es einen lokalen [OmniRoute](KAYNAKLAR.md)-Server und einen Schlüssel in `~/.config/ucretsiz.env`.

Ersetze dann die Platzhalter `<kök>` (dein Projektordner) und `<proje>` (ein Projekt) durch deine eigenen Pfade.

## Vor der Nutzung lesen

- `sablonlar/CLAUDE.md.ornek` kann Sitzungen erlauben, **ohne Rückfrage zu mergen und zu pushen**. Nicht ungelesen übernehmen.
- `duzeltmeler.py` liest alle Claude-Code-Sitzungsprotokolle auf deinem Rechner. Schicke die Ausgabe nirgendwohin.
- Der Rechtstisch gibt keine Rechtsberatung.
- Skills, Agenten und Werkzeuge von Dritten liegen nicht in diesem Repository; siehe [KAYNAKLAR.md](KAYNAKLAR.md). Sind sie installiert, nutzt Hakkı sie, sonst überspringt er sie.
- Einige Regeln setzen die Sitzungswerkzeuge der Claude-Desktop-App voraus (`list_sessions`, `send_message`).
- `masalar.html` und `ofis.html` laden Schriften von Google Fonts (SIL OFL). Für den Offline-Betrieb die `<link>`-Zeile löschen; dann greifen die Systemschriften.

## Lizenz

MIT, siehe [LICENSE](LICENSE).
