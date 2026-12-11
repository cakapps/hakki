[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

> Traducción hecha por un modelo, sin revisar.

# Hakkı

**Jarvis es un cuento. Hakkı es real.** Sin armadura, sin holograma y sin voz aterciopelada: un sistema de "CEO y mesas" para Claude Code que funciona con simples archivos de texto.

Dices el encargo una sola vez. Hakkı decide qué mesa, qué sesión y qué agente lo harán, revisa el resultado y te entrega un único informe.

## Cuidado con los tokens

Ahorrar tokens es el terreno de Hakkı. Estas reglas están escritas en su skill:

- Las sesiones de proyecto usan un modelo más barato.
- Solo trabaja una sesión a la vez.
- El trabajo de texto pesado va a modelos gratuitos (`ucretsiz`).
- Los historiales largos se acortan con `/compact`.
- A cada sesión le llega un mensaje corto con una sola tarea.
- El resultado se verifica con un solo comando barato.

**¿Y por qué no por voz?** Un asistente de voz convierte lo que dices en texto y además arrastra el contexto de la conversación, y todo eso cuesta tokens. Aquí escribes el encargo: una frase corta, sin capa de voz. No hemos medido la diferencia, así que no te vamos a dar ningún porcentaje.

## Qué hay dentro

Los archivos de skills, los agentes y las páginas están en turco. Solo se han traducido los README.

| Carpeta | Contenido |
|---|---|
| `skills/hakki/` | El skill del CEO, la rutina común para cuando algo se atasca, `duzeltmeler.py` (recoge tus propios mensajes de las transcripciones; sin modelo y sin red) |
| `skills/*-masasi/`, `skills/urun-masalari/` | Mesas: seguridad, diseño, legal, auditoría, YouTube, Instagram, contratación y repositorios, marketing y juegos |
| `agents/` | Verificador de fuentes, probador de usuario, productor y crítico de vídeo, redactor, asesor de estilo, Kamil |
| `sablonlar/` | Plantillas vacías de registro y puntuación, estándares de auditoría, ejemplo de regla "a producción" |
| `sayfalar/` | Páginas HTML locales de la oficina, con datos de ejemplo |
| `araclar/ucretsiz` | Un pequeño script que envía el trabajo de texto pesado a modelos gratuitos a través de un enrutador local |

Reglas que merece la pena copiar: contratar agentes de tu propio archivo y retirarlos, "quien revisa no produce", una lista de alto para lo que no se puede deshacer y un orden fijo para desatascarse.

## Instalación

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

Opcional: pon `araclar/ucretsiz` en `~/.local/bin/`. Necesita un servidor [OmniRoute](KAYNAKLAR.md) local y una clave en `~/.config/ucretsiz.env`.

Después sustituye los marcadores `<kök>` (tu carpeta de proyectos) y `<proje>` (un proyecto) por tus propias rutas.

## Léelo antes de usarlo

- `sablonlar/CLAUDE.md.ornek` puede permitir que las sesiones hagan **merge y push sin preguntar**. No lo añadas sin leerlo.
- `duzeltmeler.py` lee todas las transcripciones de Claude Code de tu ordenador. No envíes su salida a ningún sitio.
- La mesa legal no da asesoramiento jurídico.
- Los skills, agentes y herramientas de terceros no están en este repositorio; consulta [KAYNAKLAR.md](KAYNAKLAR.md). Si los tienes instalados, Hakkı los usa; si no, se los salta.
- Algunas reglas dependen de las herramientas de sesión de la aplicación de escritorio de Claude (`list_sessions`, `send_message`).
- `masalar.html` y `ofis.html` cargan fuentes de Google Fonts (SIL OFL). Borra la línea `<link>` para trabajar sin conexión; entran las fuentes del sistema.

## Licencia

MIT, ver [LICENSE](LICENSE).
