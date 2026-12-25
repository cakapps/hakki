[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

> Maschinell übersetzt, nicht überprüft.

# Hakkı

**Jarvis ist eine Geschichte. Hakkı ist echt.** Keine Rüstung, kein Hologramm, keine Samtstimme: ein Aufbau aus „CEO und Fachtischen" für Claude Code, der mit schlichten Textdateien läuft.

Du sagst den Auftrag einmal. Hakkı entscheidet, welcher Tisch, welche Sitzung und welcher Agent daran arbeitet, prüft das Ergebnis und liefert dir einen einzigen Bericht.

## Sparsam mit Tokens

Tokens sparen ist Hakkıs Heimspiel. Diese Regeln stehen in seinem Skill:

- Projektsitzungen laufen auf einem günstigeren Modell.
- Wenn das Nutzungslimit knapp wird, arbeiten die Sitzungen nacheinander; nie schreiben zwei in dieselbe Datei.
- Textfleißarbeit geht an kostenlose Modelle (`ucretsiz`).
- Lange Verläufe werden mit `/compact` gekürzt.
- Eine Sitzung bekommt eine kurze Nachricht mit genau einer Aufgabe.
- Das Ergebnis wird mit einem einzigen günstigen Befehl geprüft.

**Und Sprachsteuerung?** Ein Sprachassistent macht aus deinen Worten Text und schleppt dazu den Gesprächskontext mit, und das alles kostet Tokens. Hier tippst du den Auftrag: ein kurzer Satz, ohne Sprachschicht. Den Unterschied haben wir nicht gemessen, deshalb bekommst du von uns keine Prozentzahl.

## Zuerst lernt er dich kennen

Beim ersten Start stellt Hakkı bis zu sechs kurze Fragen, einzeln und alle überspringbar. Feste Rollen sind Hakkı, Personal und Prüfung. Personal schlägt die passenden fertigen Tische vor (oder legt einen neuen an): erst 2-3, bei mehr Bedarf alle, nacheinander. Nichts ohne deine Zustimmung; der nächste Tisch wartet auf den ersten Auftrag des vorigen. Überspringst du die Fragen oder sagst „später“, gibt es nur die drei festen Rollen. Die Antworten liegen in `~/.claude/skills/hakki/profil.md`, Dateien in `~/Hakki-isler`.

Bestehende Installation: erst die Installationsbefehle unten, dann im Repository diesen ausführen. Er ersetzt nur die `SKILL.md`-Dateien und sichert die alten als `SKILL.md.yedek`:

```bash
for f in skills/*/SKILL.md; do d=~/.claude/skills/${f#skills/}; [ -f "$d" ] && cp -n "$d" "$d.yedek"; cp "$f" "$d"; done
```

## Die Mannschaft: wer macht was

### So arbeitet Hakkı

1. **Nimmt den Auftrag an.** Fasst ihn in einem Satz neu; fragt nur einmal nach, wenn er wirklich unklar ist.
2. **Sichtet den Bestand.** Welche Tische, Sitzungen und Agenten gibt es?
3. **Plant.** Wer macht was, in welcher Reihenfolge, zu welchen ungefähren Kosten.
4. **Verteilt.** Sitzungen bekommen immer nur einen Auftrag gleichzeitig.
5. **Prüft.** Kritische und hohe Befunde prüft er selbst noch einmal im Code.
6. **Ein Bericht.** Was fertig ist, was wartet, welche Entscheidung bei dir liegt.

Fehlt ein Agent, schaut er erst bei den aktiven, dann in deinem eigenen Archiv (`~/.claude/agents-disabled`) und stellt den passenden ein. Gibt es keinen, schreibt er einen neuen, fragt dich aber vorher. Ein überflüssiger Agent geht bei der monatlichen Durchsicht zurück ins Archiv.

### Die Tische

| Tisch | Leitung | Aufgabe | So rufst du |
|---|---|---|---|
| Software | Kerem (`yazilim-masasi`) | Schreibt den Code auf einem eigenen Branch und testet ihn. | „Kerem, behebe diesen Fehler.“ |
| Bildung | Elif (`egitim-masasi`) | Unterrichtsmaterial, Prüfungsentwürfe, Briefe an Eltern und Schule. | „Elif, bereite die Stunde für morgen vor.“ |
| Hilfe | Hasan (`yardim-masasi`) | Stiftungsarbeit: Kampagnentexte, Spenderbriefe, Übersichten. Bewegt kein Geld. | „Hasan, entwirf einen Dankesbrief.“ |
| Finanzen | Nur (`finans-masasi`) | Einnahmen und Ausgaben erfassen und zusammenfassen. Keine Anlageberatung, keine Geldbewegung. | „Nur, fasse diesen Monat zusammen.“ |
| Sicherheit | Sina (`guvenlik-masasi`) | Lücken, geleakte Geheimnisse, Bezahlschranke, Härtung. Zuerst nur lesend. | “Sina, hat diese App eine Lücke?” |
| Design | Lale (`tasarim-masasi`) | Oberfläche, Markenbild, Barrierefreiheit, Diagramme. Schlägt erst eine Richtung vor. | “Lale, dieser Bildschirm sieht nach KI aus.” |
| Recht | Faruk (`hukuk-masasi`) | Entwürfe für Datenschutz, Bedingungen und Verträge. Keine Rechtsberatung. | “Faruk, schau dir die Datenschutzseite an.” |
| Audit | Zeynep (`denetim-masasi`) | Prüfung von vorn bis hinten: Architektur, Sicherheit, Bedienbarkeit, Tests. | “Zeynep, scanne diese Website.” |
| Produktion | Kamil (`youtube-masasi`) | Erstellt den Inhalt für alle Kanäle: Themen, Skripte, Titel, Vorschaubilder, SEO, Shorts. Lädt nicht hoch. | “Kamil, such mir eine Videoidee.” |
| Verteilung | Hilmi (`instagram-masasi`) | Lädt das fertige Paket auf alle Plattformen hoch und plant es ein; Kalender und Auswertung. Produziert nicht. | “Hilmi, lade die Pakete dieser Woche hoch.” |
| Kundensuche | Özer (`ozer-masasi`) | Du gibst eine Website, einen Katalog oder einen Ordner: er klärt, was verkauft wird, sucht mögliche Käufer und entwirft E-Mails und Antworten. Erfindet nie einen Preis. | “Özer, finde Kunden für diese Website.” |
| Personal und Repos | Rasim (`repo-masasi`) | Prüft fremde Werkzeuge auf Doppelung, Lizenz und Sicherheit; führt die Agentenliste. | “Rasim, nehmen wir dieses Repo?” |
| Marketing | Osman (`urun-masalari`) | Preise, Wettbewerber, Store-Seite, Entwürfe zum Start. | “Osman, schau dir den Preis an.” |
| Spiele | Selman (`urun-masalari`) | Spielschleife, Ökonomie, Levelverlauf. Fasst den Code nicht an. | “Selman, sind die Level zu schwer?” |

### Tischordnung

Hakkı gibt den Auftrag an den zuständigen Tisch, legt die Regeln fest und fragt das Ergebnis ab; selbst produziert oder lädt er nichts hoch.

Der Ablauf: **Produktion → Prüfung → Verteilung → Prüfung.** Der Produktionstisch (Kamil) erstellt den Inhalt für alle Kanäle; die Prüfagenten sehen ihn vor der Veröffentlichung an; der Verteilungstisch (Hilmi) lädt ihn auf alle Plattformen hoch; `dagitim-dogrulayici` prüft live die Gleichheit.

- Jeder Inhalt erscheint auf allen Plattformen; fehlt eine, gilt der Auftrag nicht als erledigt.
- Die Produktion markiert das Paket mit „TAM“ (vollständig). Ein TAM-Paket wird hochgeladen; ein unmarkiertes geht zurück an die Produktion.

### Die Agenten

| Agent | Aufgabe | Gerufen von |
|---|---|---|
| `kaynak-dogrulayici` | Prüft Schriftstellen, Zitate, Daten und Namen an den Quellen; ändert den Text nicht. | Produktion, Hakkı |
| `kullanici-test-uzmani` | Bedient die App im Simulator wie beim ersten Mal und hält mit Screenshots fest, wo es hakt. | Design, Spiele |
| `video-yapimcisi` | Baut aus einem freigegebenen Skript per Code ein Hochformatvideo mit Sprecher und Untertiteln. | Produktion |
| `video-elestirmeni` | Misst das Video vor der Veröffentlichung an 15 Punkten. | Produktion |
| `icerik-yazari` | Schreibt Aufhänger, Skripte, Beschreibungen und angeheftete Kommentare. | Produktion |
| `stil-danismani` | Schlägt 2-3 Stile für Video oder Grafik vor (Lemo-Opuscar wird separat installiert). | Produktion |
| `kamil-jr` | Sichtet einige Male pro Woche Trends und schreibt einen kurzen Bericht mit Quellen. | Produktion |
| `ozer-bulucu` | Sucht mögliche Käuferfirmen in öffentlichen Quellen und entfernt Doppelte. | Kundensuche |
| `ozer-cevap` | Entwirft die Antwort auf eine Kundenmail, nur mit Preisen aus der Preisdatei. | Kundensuche |
| `dagitim-dogrulayici` | Prüft, ob hochgeladene und geplante Inhalte auf allen Plattformen gleich sind, und listet leere Tage; nur lesend. | Verteilung, Hakkı |
| `panel-operatoru` | Pflegt das optionale lokale Social-Media-Panel und seine Zählskripte; rührt keine Konten an. | Hakkı |
| `yazilimci` | Erledigt einen Auftrag auf eigenem Branch mit Tests und Build; pusht nicht. | Software |
| `yukleyici` | Lädt ein von dir freigegebenes Paket hoch, plant es und prüft es in der Planungsliste. | Verteilung |

Manche Skills und Agenten, die die Tische nutzen, stammen von Dritten und liegen nicht in diesem Repository.

### Was Hakkı nicht tut

- Er postet und verschickt nichts in deinem Namen; er entwirft, du drückst auf "Senden".
- Er lädt keine App in einen Store hoch.
- Er macht keinen Force-Push.
- Er schreibt nirgends den Wert eines Geheimnisses oder Schlüssels hin.
- Er installiert nichts, bevor du "installieren" sagst.

Das sind Regeln in den Skill-Dateien, keine technische Sperre. Die Berechtigungen bleiben in deiner Hand.

## Was drin ist

Skill-Dateien, Agenten und Seiten sind auf Türkisch. Übersetzt sind nur die READMEs.

| Ordner | Inhalt |
|---|---|
| `skills/hakki/` | Der CEO-Skill, der gemeinsame Ablauf für „wenn es hakt", `duzeltmeler.py` (sammelt deine eigenen Nachrichten aus den Sitzungsprotokollen; ohne Modell, ohne Netz) |
| `skills/*-masasi/`, `skills/urun-masalari/` | Tische: Software, Bildung, Hilfe, Finanzen, Sicherheit, Design, Recht, Audit, YouTube, Instagram, Personal und Repos, Kundensuche, Marketing und Spiele |
| `agents/` | Quellenprüfer, Nutzertester, Videoproduzent und -kritiker, Texter, Stilberater, Kamil Jr., Kundensucher und Antwortschreiber, Verteilungsprüfer, Panel-Betreuer, Uploader |
| `sablonlar/` | Leere Vorlagen für Protokolle und Bewertungen, Auditstandards, Beispielregel „live schalten" |
| `sayfalar/` | Lokale HTML-Büroseiten mit Beispieldaten |
| `panel/` | Optionales Social-Media-Panel: geplante und veröffentlichte Inhalte und Zahlen für YouTube, Instagram, Facebook und X auf einer lokalen Seite. Öffnet mit Beispieldaten ohne Schlüssel. Einrichtung: [panel/KURULUM.md](panel/KURULUM.md) |
| `araclar/ucretsiz` | Ein kleines Skript, das Textfleißarbeit über einen lokalen Router an kostenlose Modelle schickt |

Regeln zum Abschauen: Agenten aus dem eigenen Archiv einstellen und wieder stilllegen, „wer prüft, produziert nicht", eine Stoppliste für alles, was sich nicht rückgängig machen lässt, und eine feste Reihenfolge, wenn es hakt.

## Installation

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

Optional: Lege `araclar/ucretsiz` nach `~/.local/bin/`. Dafür braucht es einen lokalen [OmniRoute](KAYNAKLAR.md)-Server und einen Schlüssel in `~/.config/ucretsiz.env`.

Ersetze dann die Platzhalter `<kök>` (dein Projektordner) und `<proje>` (ein Projekt) durch deine eigenen Pfade.

## Vor der Nutzung lesen

- `sablonlar/CLAUDE.md.ornek` kann Sitzungen erlauben, **ohne Rückfrage zu mergen und zu pushen**. Nicht ungelesen übernehmen.
- `duzeltmeler.py` liest alle Claude-Code-Sitzungsprotokolle auf deinem Rechner. Schicke die Ausgabe nirgendwohin.
- Der Rechtstisch gibt keine Rechtsberatung.
- Skills, Agenten und Werkzeuge von Dritten liegen nicht in diesem Repository; siehe [KAYNAKLAR.md](KAYNAKLAR.md). Sind sie installiert, nutzt Hakkı sie, sonst überspringt er sie.
- Einige Regeln setzen die Sitzungswerkzeuge der Claude-Desktop-App voraus (`list_sessions`, `send_message`).
- `masalar.html` und `ofis.html` laden Schriften von Google Fonts (SIL OFL). Für den Offline-Betrieb die `<link>`-Zeile löschen; dann greifen die Systemschriften.

## Nutzung in anderen Werkzeugen

Für Codex, Cursor, Antigravity, Gemini CLI und ChatGPT gibt es kurze Einstiegsdateien. Die Regeln der Tische gelten auch dort; Aufträge an andere Sitzungen gehen nur in Claude Code. Ausprobiert wurde nur Antigravity, mit einem einzigen Planungslauf. Einrichtung und Grenzen (auf Türkisch): [KURULUM-DIGER.md](KURULUM-DIGER.md).

## Datenschutz und Daten

- **Bei uns kommt nichts an.** Hakkı hat keinen Server, keine Telemetrie und keine Analyse; es sind Dateien auf deinem Rechner. Drei Dinge in diesem Repository greifen nach außen: Beim Öffnen von `masalar.html` oder `ofis.html` werden Schriften von Google Fonts geladen, `ucretsiz` arbeitet wie unten beschrieben, und das optionale Panel liest, wenn du es mit eigenen Schlüsseln einrichtest, deine Zahlen aus den APIs von YouTube und Meta. Für Werkzeuge von Dritten, die du installierst, und für das, was Claude für dich tut (Websuche, `git push`, verbundene Dienste), gelten deren eigene Bedingungen.
- **Was du tippst, geht an deinen KI-Anbieter.** Deine Nachrichten und die Dateien, die Claude liest, werden an den Anbieter deines Kontos gesendet (bei Claude: Anthropic) und unterliegen seinen Bedingungen.
- **`ucretsiz` ist freiwillig.** Das Skript verbindet sich nur mit einem Router auf deinem eigenen Rechner (`127.0.0.1`), und dieser leitet den Text an externe kostenlose Modelldienste weiter. Gib ihm keine Passwörter, Schlüssel oder personenbezogenen Daten. Es lehnt Dateinamen ab, die nach Geheimnisdateien aussehen, prüft aber den Inhalt nicht. Ist es installiert, können die Tische ihm von sich aus Textarbeit schicken.
- **Deine Protokolle bleiben auf deiner Platte.** `kayit.md`, `zevk.md` und `karne.md` sind lokale Dateien; liest Claude sie, geht ihr Inhalt wie alles andere an deinen Anbieter. Wenn du `~/.claude` in git führst, ergänze die `.gitignore` um:

```gitignore
kayit.md
zevk.md
karne.md
.son-tarama
skills/hakki/oneriler/
skills/hakki/devir/
skills/**/profil.md
skills/**/kadro.md
skills/hakki/denetim/
skills/hakki/sayfalar/
```

`duzeltmeler.py` liest deinen Sitzungsverlauf auf deinem Rechner und sendet selbst nichts; es schreibt nur den Zeitpunkt des letzten Durchlaufs in `.son-tarama`. Führt Hakkı es aber in einer Sitzung aus, wird die Ausgabe Teil des Gesprächs und geht damit an deinen Anbieter.

## Lizenz

MIT, siehe [LICENSE](LICENSE).

## Kontakt

Fragen und Rückmeldungen: [info@cakapps.com](mailto:info@cakapps.com) · GitHub Issues
