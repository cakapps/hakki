[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

> Traduction réalisée par un modèle, non relue.

# Hakkı

**Jarvis, c'est une histoire. Hakkı, c'est pour de vrai.** Pas d'armure, pas d'hologramme, pas de voix de velours : une organisation « PDG et bureaux » pour Claude Code, qui tourne avec de simples fichiers texte.

Vous demandez le travail une seule fois. Hakkı décide quel bureau, quelle session et quel agent s'en chargent, vérifie le résultat et vous remet un seul rapport.

## Économe en tokens

Économiser les tokens, c'est la spécialité de Hakkı. Ces règles sont écrites dans son skill :

- Les sessions de projet tournent sur un modèle moins cher.
- Quand la limite d'usage est serrée, les sessions travaillent à tour de rôle ; deux n'écrivent jamais dans le même fichier.
- Les corvées de texte partent vers des modèles gratuits (`ucretsiz`).
- Les longs historiques sont raccourcis avec `/compact`.
- Une session reçoit un message court avec une seule tâche.
- Le résultat est vérifié avec une seule commande peu coûteuse.

**Et la voix ?** Un assistant vocal transforme votre parole en texte et transporte en plus le contexte de la conversation, et tout cela coûte des tokens. Ici, vous écrivez la demande : une phrase courte, sans couche vocale. Nous n'avons pas mesuré l'écart, vous n'aurez donc aucun pourcentage de notre part.

## D'abord, il fait connaissance

Au premier lancement, Hakkı pose jusqu'à six courtes questions, une à une, toutes facultatives. Trois rôles sont fixes : Hakkı, Recrutement et Audit. Recrutement propose les bureaux prêts qui conviennent (ou en crée un) : d'abord 2-3, puis tous s'il en faut plus, un par un. Rien sans votre accord ; le suivant attend la première tâche du précédent. Si vous passez les questions ou dites « plus tard », il ne reste que les trois rôles fixes. Les réponses sont dans `~/.claude/skills/hakki/profil.md`, les fichiers dans `~/Hakki-isler`.

Installation existante : lancez d'abord les commandes d'installation ci-dessous, puis celle-ci dans le dépôt. Elle ne remplace que les `SKILL.md` et garde les anciens en `SKILL.md.yedek` :

```bash
for f in skills/*/SKILL.md; do d=~/.claude/skills/${f#skills/}; [ -f "$d" ] && cp -n "$d" "$d.yedek"; cp "$f" "$d"; done
```

## L'équipe : qui fait quoi

### Comment Hakkı travaille

1. **Il prend la demande.** Il la reformule en une phrase ; une seule question, et seulement si c'est vraiment flou.
2. **Il fait l'inventaire.** Quels bureaux, sessions et agents sont disponibles ?
3. **Il planifie.** Qui fait quoi, dans quel ordre, à quel coût approximatif.
4. **Il distribue.** Les sessions reçoivent une seule tâche à la fois.
5. **Il contrôle.** Les constats critiques et élevés, il les revérifie lui-même dans le code.
6. **Un seul rapport.** Ce qui est fait, ce qui attend, la décision qui vous revient.

S'il manque un agent, il regarde d'abord les actifs, puis votre propre archive (`~/.claude/agents-disabled`) et recrute le bon. S'il n'y en a pas, il en écrit un nouveau, mais vous demande d'abord. L'agent devenu inutile retourne à l'archive lors de la revue mensuelle.

### Les bureaux

| Bureau | Arbitre | Ce qu'il fait | Dites-lui |
|---|---|---|---|
| Logiciel | Kerem (`yazilim-masasi`) | Écrit le code sur une branche à part et le teste. | « Kerem, corrige ce bogue. » |
| Éducation | Elif (`egitim-masasi`) | Supports de cours, projets d'examen, courriers aux familles et à l'école. | « Elif, prépare le cours de demain. » |
| Entraide | Hasan (`yardim-masasi`) | Fondations : textes de campagne, courriers aux donateurs, synthèses. Aucun mouvement d'argent. | « Hasan, rédige un remerciement. » |
| Finances | Nur (`finans-masasi`) | Suivi des recettes et dépenses. Ni conseil en placement ni mouvement d'argent. | « Nur, résume ce mois. » |
| Sécurité | Sina (`guvenlik-masasi`) | Failles, secrets qui fuient, verrou de paiement, durcissement. Lecture seule d'abord. | «Sina, il y a une faille dans cette appli ?» |
| Design | Lale (`tasarim-masasi`) | Interface, cohérence de marque, accessibilité, schémas. Propose d'abord une direction. | «Lale, cet écran fait « généré par IA ».» |
| Juridique | Faruk (`hukuk-masasi`) | Brouillons de confidentialité, conditions et contrats. Pas un conseil juridique. | «Faruk, regarde la page de confidentialité.» |
| Audit | Zeynep (`denetim-masasi`) | Revue de bout en bout : architecture, sécurité, ergonomie, tests. | «Zeynep, passe ce site au crible.» |
| Production | Kamil (`youtube-masasi`) | Produit le contenu de toutes les chaînes : sujets, scripts, titres, miniatures, SEO, Shorts. Ne publie rien. | «Kamil, trouve-moi une idée de vidéo.» |
| Distribution | Hilmi (`instagram-masasi`) | Met en ligne et programme le paquet terminé sur toutes les plateformes ; calendrier et suivi. Ne produit pas. | «Hilmi, mets en ligne les paquets de la semaine.» |
| Recherche de clients | Özer (`ozer-masasi`) | Donnez-lui un site, un catalogue ou un dossier : il comprend ce qui est vendu, cherche des acheteurs possibles et rédige des brouillons de mails et de réponses. N'invente jamais un prix. | «Özer, trouve des clients pour ce site.» |
| Recrutement et dépôts | Rasim (`repo-masasi`) | Filtre les outils externes : doublon, licence, sécurité ; tient l'effectif des agents. | «Rasim, on prend ce dépôt ?» |
| Marketing | Osman (`urun-masalari`) | Prix, concurrents, fiche de boutique, brouillons de lancement. | «Osman, regarde le prix.» |
| Jeux | Selman (`urun-masalari`) | Boucle de jeu, économie, rythme des niveaux. Ne touche pas au code. | «Selman, les niveaux sont-ils trop durs ?» |

### Organisation des bureaux

Hakkı confie le travail à son responsable, fixe les règles et demande le résultat ; il ne produit ni ne met en ligne lui-même.

Le déroulé : **Production → Contrôle → Distribution → Contrôle.** Le bureau de production (Kamil) prépare le contenu de toutes les chaînes ; les agents de contrôle le regardent avant la sortie ; le bureau de distribution (Hilmi) le met en ligne sur toutes les plateformes ; `dagitim-dogrulayici` vérifie en direct que tout est identique.

- Chaque contenu sort sur toutes les plateformes ; s'il en manque une, le travail n'est pas terminé.
- La production marque le paquet « TAM » (complet). Un paquet marqué TAM est mis en ligne ; sinon il retourne à la production.

### Les agents

| Agent | Ce qu'il fait | Appelé par |
|---|---|---|
| `kaynak-dogrulayici` | Vérifie versets, citations, dates et noms à la source ; ne modifie pas le texte. | Production, Hakkı |
| `kullanici-test-uzmani` | Utilise l'appli dans un simulateur comme un nouveau venu et note, captures à l'appui, où ça coince. | Design, Jeux |
| `video-yapimcisi` | Produit par code une vidéo verticale, avec voix et sous-titres, à partir d'un script validé. | Production |
| `video-elestirmeni` | Passe la vidéo à une liste de 15 points avant publication. | Production |
| `icerik-yazari` | Écrit accroches, scripts, descriptions et commentaires épinglés. | Production |
| `stil-danismani` | Propose 2-3 styles pour une vidéo ou un visuel (Lemo-Opuscar s'installe à part). | Production |
| `kamil-jr` | Parcourt les tendances quelques fois par semaine et écrit un court rapport avec sources. | Production |
| `ozer-bulucu` | Cherche des entreprises acheteuses possibles dans des sources publiques et retire les doublons. | Recherche de clients |
| `ozer-cevap` | Rédige la réponse à un mail client avec les seuls prix du fichier de prix. | Recherche de clients |
| `dagitim-dogrulayici` | Vérifie que le contenu mis en ligne et programmé est identique sur toutes les plateformes et liste les jours vides ; lecture seule. | Distribution, Hakkı |
| `panel-operatoru` | Entretient le panneau local facultatif des réseaux sociaux et ses scripts de comptage ; ne touche pas aux comptes. | Hakkı |
| `yazilimci` | Traite une demande sur une branche à part, avec tests et build ; ne pousse pas. | Logiciel |
| `yukleyici` | Met en ligne et programme un paquet que vous avez approuvé, puis le vérifie dans la liste des publications programmées. | Distribution |

Certains skills et agents utilisés par les bureaux appartiennent à des tiers et ne sont pas fournis dans ce dépôt.

### Ce que Hakkı ne fait pas

- Il ne publie ni n'envoie rien à votre place ; il rédige, vous appuyez sur « Envoyer ».
- Il ne téléverse pas d'appli sur une boutique.
- Il ne fait pas de force push.
- Il n'écrit nulle part la valeur d'un secret ou d'une clé.
- Il n'installe aucun outil tant que vous n'avez pas dit « installe ».

Ce sont des règles écrites dans les fichiers de skills, pas un verrou technique. Les autorisations restent entre vos mains.

## Ce qu'il y a dedans

Les fichiers de skills, les agents et les pages sont en turc. Seuls les README sont traduits.

| Dossier | Contenu |
|---|---|
| `skills/hakki/` | Le skill du PDG, la routine commune « quand ça bloque », `duzeltmeler.py` (rassemble vos propres messages à partir des transcriptions ; sans modèle ni réseau) |
| `skills/*-masasi/`, `skills/urun-masalari/` | Bureaux : logiciel, éducation, entraide, finances, sécurité, design, juridique, audit, YouTube, Instagram, recrutement et dépôts, recherche de clients, marketing et jeux |
| `agents/` | Vérificateur de sources, testeur utilisateur, producteur et critique vidéo, rédacteur, conseiller de style, Kamil Jr., chercheur de clients et rédacteur de réponses, vérificateur de distribution, opérateur du panneau, téléverseur |
| `sablonlar/` | Modèles vides de journaux et de notes, standards d'audit, exemple de règle « mise en production » |
| `sayfalar/` | Pages HTML locales du bureau, avec des données d'exemple |
| `panel/` | Panneau facultatif des réseaux sociaux : contenus programmés et publiés et chiffres de YouTube, Instagram, Facebook et X sur une seule page locale. S'ouvre avec des données d'exemple, sans clé. Installation : [panel/KURULUM.md](panel/KURULUM.md) |
| `araclar/ucretsiz` | Un petit script qui envoie les corvées de texte à des modèles gratuits via un routeur local |

Des règles à reprendre : recruter des agents dans votre propre archive puis les mettre au repos, « celui qui contrôle ne produit pas », une liste d'arrêt pour ce qui ne peut pas être annulé, et un ordre fixe pour se débloquer.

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

- **Rien ne nous parvient.** Hakkı n'a ni serveur, ni télémétrie, ni mesure d'audience ; ce sont des fichiers sur votre ordinateur. Trois éléments de ce dépôt sortent vers l'extérieur : l'ouverture de `masalar.html` ou `ofis.html` charge des polices depuis Google Fonts, `ucretsiz` fonctionne comme décrit ci-dessous, et le panneau facultatif, si vous le configurez avec vos propres clés, lit vos chiffres depuis les API de YouTube et de Meta. Les outils tiers que vous installez et ce que Claude fait pour vous (recherche web, `git push`, services connectés) relèvent de leurs propres conditions.
- **Ce que vous écrivez va chez votre fournisseur d'IA.** Vos messages et les fichiers lus par Claude sont envoyés au fournisseur du compte que vous utilisez (Anthropic si vous utilisez Claude) et relèvent de ses conditions.
- **`ucretsiz` est facultatif.** Le script se connecte uniquement à un routeur sur votre propre ordinateur (`127.0.0.1`), qui transmet le texte à des services externes de modèles gratuits. Ne lui confiez ni mots de passe, ni clés, ni données personnelles. Il refuse les noms de fichiers qui ressemblent à des fichiers secrets, mais n'examine pas le contenu. Une fois installé, les bureaux peuvent lui envoyer des corvées de texte d'eux-mêmes.
- **Vos journaux restent sur votre disque.** `kayit.md`, `zevk.md` et `karne.md` sont des fichiers locaux ; quand Claude les lit, leur contenu part chez votre fournisseur comme le reste. Si vous versionnez `~/.claude` avec git, ajoutez ceci à son `.gitignore` :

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

`duzeltmeler.py` lit votre historique de sessions sur votre ordinateur et n'envoie rien lui-même ; il écrit seulement l'heure du dernier passage dans `.son-tarama`. Mais quand Hakkı l'exécute dans une session, sa sortie entre dans la conversation et part donc chez votre fournisseur.

## Licence

MIT, voir [LICENSE](LICENSE).

## Contact

Questions et retours: [info@cakapps.com](mailto:info@cakapps.com) · GitHub Issues
