[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

> Traduction réalisée par un modèle, non relue.

# Hakkı

**Jarvis, c'est une histoire. Hakkı, c'est pour de vrai.** Pas d'armure, pas d'hologramme, pas de voix de velours : une organisation « PDG et bureaux » pour Claude Code, qui tourne avec de simples fichiers texte.

Vous demandez le travail une seule fois. Hakkı décide quel bureau, quelle session et quel agent s'en chargent, vérifie le résultat et vous remet un seul rapport.

## Économe en tokens

Économiser les tokens, c'est la spécialité de Hakkı. Ces règles sont écrites dans son skill :

- Les sessions de projet tournent sur un modèle moins cher.
- Une seule session travaille à la fois.
- Les corvées de texte partent vers des modèles gratuits (`ucretsiz`).
- Les longs historiques sont raccourcis avec `/compact`.
- Une session reçoit un message court avec une seule tâche.
- Le résultat est vérifié avec une seule commande peu coûteuse.

**Et la voix ?** Un assistant vocal transforme votre parole en texte et transporte en plus le contexte de la conversation, et tout cela coûte des tokens. Ici, vous écrivez la demande : une phrase courte, sans couche vocale. Nous n'avons pas mesuré l'écart, vous n'aurez donc aucun pourcentage de notre part.

## Ce qu'il y a dedans

Les fichiers de skills, les agents et les pages sont en turc. Seuls les README sont traduits.

| Dossier | Contenu |
|---|---|
| `skills/hakki/` | Le skill du PDG, la routine commune « quand ça bloque », `duzeltmeler.py` (rassemble vos propres messages à partir des transcriptions ; sans modèle ni réseau) |
| `skills/*-masasi/`, `skills/urun-masalari/` | Bureaux : sécurité, design, juridique, audit, YouTube, Instagram, recrutement et dépôts, marketing et jeux |
| `agents/` | Vérificateur de sources, testeur utilisateur, producteur et critique vidéo, rédacteur, conseiller de style, Kamil |
| `sablonlar/` | Modèles vides de journaux et de notes, standards d'audit, exemple de règle « mise en production » |
| `sayfalar/` | Pages HTML locales du bureau, avec des données d'exemple |
| `araclar/ucretsiz` | Un petit script qui envoie les corvées de texte à des modèles gratuits via un routeur local |

Des règles à reprendre : recruter des agents dans votre propre archive puis les mettre au repos, « celui qui contrôle ne produit pas », une liste d'arrêt pour ce qui ne peut pas être annulé, et un ordre fixe pour se débloquer.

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

Facultatif : placez `araclar/ucretsiz` dans `~/.local/bin/`. Il lui faut un serveur [OmniRoute](KAYNAKLAR.md) local et une clé dans `~/.config/ucretsiz.env`.

Remplacez ensuite les repères `<kök>` (votre dossier de projets) et `<proje>` (un projet) par vos propres chemins.

## À lire avant utilisation

- `sablonlar/CLAUDE.md.ornek` peut autoriser les sessions à faire **merge et push sans demander**. Ne l'ajoutez pas sans l'avoir lu.
- `duzeltmeler.py` lit toutes les transcriptions Claude Code de votre ordinateur. N'envoyez sa sortie nulle part.
- Le bureau juridique ne donne pas de conseil juridique.
- Les skills, agents et outils tiers ne sont pas dans ce dépôt ; voir [KAYNAKLAR.md](KAYNAKLAR.md). S'ils sont installés, Hakkı les utilise ; sinon il les ignore.
- Certaines règles dépendent des outils de session de l'application de bureau Claude (`list_sessions`, `send_message`).
- `masalar.html` et `ofis.html` chargent des polices depuis Google Fonts (SIL OFL). Supprimez la ligne `<link>` pour travailler hors ligne ; les polices système prennent le relais.

## Utilisation dans d'autres outils

De courts fichiers d'entrée existent pour Codex, Cursor, Antigravity, Gemini CLI et ChatGPT. Les règles des bureaux suivent ; envoyer du travail à d'autres sessions ne fonctionne que dans Claude Code. Seul Antigravity a été essayé, avec un unique test de planification. Installation et limites (en turc) : [KURULUM-DIGER.md](KURULUM-DIGER.md).

## Confidentialité et données

- **Rien ne nous parvient.** Hakkı n'a ni serveur, ni télémétrie, ni mesure d'audience ; ce sont des fichiers sur votre ordinateur. Deux éléments de ce dépôt sortent vers l'extérieur : l'ouverture de `masalar.html` ou `ofis.html` charge des polices depuis Google Fonts, et `ucretsiz` fonctionne comme décrit ci-dessous. Les outils tiers que vous installez et ce que Claude fait pour vous (recherche web, `git push`, services connectés) relèvent de leurs propres conditions.
- **Ce que vous écrivez va chez votre fournisseur d'IA.** Vos messages et les fichiers lus par Claude sont envoyés au fournisseur du compte que vous utilisez (Anthropic si vous utilisez Claude) et relèvent de ses conditions.
- **`ucretsiz` est facultatif.** Le script se connecte uniquement à un routeur sur votre propre ordinateur (`127.0.0.1`), qui transmet le texte à des services externes de modèles gratuits. Ne lui confiez ni mots de passe, ni clés, ni données personnelles. Il refuse les noms de fichiers qui ressemblent à des fichiers secrets, mais n'examine pas le contenu. Une fois installé, les bureaux peuvent lui envoyer des corvées de texte d'eux-mêmes.
- **Vos journaux restent sur votre disque.** `kayit.md`, `zevk.md` et `karne.md` sont des fichiers locaux ; quand Claude les lit, leur contenu part chez votre fournisseur comme le reste. Si vous versionnez `~/.claude` avec git, ajoutez ceci à son `.gitignore` :

```gitignore
kayit.md
zevk.md
karne.md
.son-tarama
skills/hakki/oneriler/
skills/hakki/denetim/
skills/hakki/sayfalar/
```

`duzeltmeler.py` lit votre historique de sessions sur votre ordinateur et n'envoie rien lui-même ; il écrit seulement l'heure du dernier passage dans `.son-tarama`. Mais quand Hakkı l'exécute dans une session, sa sortie entre dans la conversation et part donc chez votre fournisseur.

## Licence

MIT, voir [LICENSE](LICENSE).
