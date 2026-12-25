[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

> Traducción hecha por un modelo, sin revisar.

# Hakkı

**Jarvis es un cuento. Hakkı es real.** Sin armadura, sin holograma y sin voz aterciopelada: un sistema de "CEO y mesas" para Claude Code que funciona con simples archivos de texto.

Dices el encargo una sola vez. Hakkı decide qué mesa, qué sesión y qué agente lo harán, revisa el resultado y te entrega un único informe.

## Cuidado con los tokens

Ahorrar tokens es el terreno de Hakkı. Estas reglas están escritas en su skill:

- Las sesiones de proyecto usan un modelo más barato.
- Cuando el límite de uso aprieta, las sesiones trabajan por turnos; dos nunca escriben en el mismo archivo.
- El trabajo de texto pesado va a modelos gratuitos (`ucretsiz`).
- Los historiales largos se acortan con `/compact`.
- A cada sesión le llega un mensaje corto con una sola tarea.
- El resultado se verifica con un solo comando barato.

**¿Y por qué no por voz?** Un asistente de voz convierte lo que dices en texto y además arrastra el contexto de la conversación, y todo eso cuesta tokens. Aquí escribes el encargo: una frase corta, sin capa de voz. No hemos medido la diferencia, así que no te vamos a dar ningún porcentaje.

## Primero te conoce

La primera vez, Hakkı hace hasta seis preguntas cortas, una a una y todas omitibles. Hay tres roles fijos: Hakkı, Contratación y Auditoría. Contratación propone las mesas preparadas que encajan (o crea una nueva): primero 2-3 y, si necesitas más, todas, una a una. Nada sin tu aprobación; la siguiente espera al primer encargo de la anterior. Si omites las preguntas o dices «luego», solo quedan los tres roles fijos. Las respuestas están en `~/.claude/skills/hakki/profil.md` y los archivos en `~/Hakki-isler`.

Si ya lo tenías instalado: ejecuta primero los comandos de instalación de abajo y luego este dentro del repositorio. Solo sustituye los `SKILL.md` y guarda los antiguos como `SKILL.md.yedek`:

```bash
for f in skills/*/SKILL.md; do d=~/.claude/skills/${f#skills/}; [ -f "$d" ] && cp -n "$d" "$d.yedek"; cp "$f" "$d"; done
```

## La plantilla: quién hace qué

### Cómo trabaja Hakkı

1. **Recibe el encargo.** Lo reescribe en una frase; solo pregunta algo, una vez, si de verdad no está claro.
2. **Mira el inventario.** ¿Qué mesas, sesiones y agentes hay?
3. **Planifica.** Quién hace qué, en qué orden y a qué coste aproximado.
4. **Reparte.** A las sesiones les llega un solo encargo a la vez.
5. **Revisa.** Vuelve a comprobar en el código los hallazgos críticos y altos.
6. **Un solo informe.** Qué está hecho, qué espera y qué decisión es tuya.

Si falta un agente, mira primero los activos y luego tu propio archivo (`~/.claude/agents-disabled`) y contrata el adecuado. Si no hay ninguno, escribe uno nuevo, pero antes te pregunta. El agente que deja de hacer falta vuelve al archivo en la revisión mensual.

### Mesas

| Mesa | Árbitro | Qué hace | Llámalo así |
|---|---|---|---|
| Software | Kerem (`yazilim-masasi`) | Escribe el código en una rama aparte y lo prueba. | “Kerem, arregla este error.” |
| Educación | Elif (`egitim-masasi`) | Material de clase, borradores de examen, cartas a familias y escuela. | “Elif, prepara la clase de mañana.” |
| Ayuda | Hasan (`yardim-masasi`) | Fundaciones: textos de campaña, cartas a donantes, resúmenes. No mueve dinero. | “Hasan, redacta un agradecimiento.” |
| Finanzas | Nur (`finans-masasi`) | Registro y resumen de ingresos y gastos. Sin consejos de inversión ni movimientos de dinero. | “Nur, resume este mes.” |
| Seguridad | Sina (`guvenlik-masasi`) | Agujeros, secretos filtrados, bloqueo de pago, endurecimiento. Primero solo lee. | “Sina, ¿hay algún agujero en esta app?” |
| Diseño | Lale (`tasarim-masasi`) | Interfaz, coherencia de marca, accesibilidad, diagramas. Primero propone un rumbo. | “Lale, esta pantalla parece hecha por una IA.” |
| Legal | Faruk (`hukuk-masasi`) | Borradores de privacidad, condiciones y contratos. No es asesoramiento jurídico. | “Faruk, mira la página de privacidad.” |
| Auditoría | Zeynep (`denetim-masasi`) | Revisión de principio a fin: arquitectura, seguridad, usabilidad, pruebas. | “Zeynep, revisa este sitio.” |
| Producción | Kamil (`youtube-masasi`) | Produce el contenido de todos los canales: temas, guiones, títulos, miniaturas, SEO, Shorts. No sube nada. | “Kamil, búscame una idea de vídeo.” |
| Distribución | Hilmi (`instagram-masasi`) | Sube y programa el paquete terminado en todas las plataformas; calendario y analítica. No produce. | “Hilmi, sube los paquetes de la semana.” |
| Búsqueda de clientes | Özer (`ozer-masasi`) | Le das una web, un catálogo o una carpeta: averigua qué se vende, busca posibles compradores y redacta borradores de correos y respuestas. Nunca inventa un precio. | “Özer, busca clientes para esta web.” |
| Fichajes y repos | Rasim (`repo-masasi`) | Filtra herramientas externas por duplicado, licencia y seguridad; lleva la plantilla de agentes. | “Rasim, ¿nos quedamos con este repo?” |
| Marketing | Osman (`urun-masalari`) | Precios, competidores, ficha de la tienda, borradores de lanzamiento. | “Osman, mira el precio.” |
| Juegos | Selman (`urun-masalari`) | Bucle de juego, economía, ritmo de niveles. No toca el código. | “Selman, ¿son demasiado difíciles los niveles?” |

### Orden de las mesas

Hakkı entrega el encargo a su responsable, pone las reglas y pide el resultado; él mismo no produce ni sube nada.

El flujo: **Producción → Control → Distribución → Control.** La mesa de producción (Kamil) prepara el contenido de todos los canales; los agentes de control lo revisan antes de publicar; la mesa de distribución (Hilmi) lo sube a todas las plataformas; `dagitim-dogrulayici` comprueba en vivo que sea igual en todas.

- Cada contenido sale en todas las plataformas; si falta una, el trabajo no está terminado.
- Producción marca el paquete como "TAM" (completo). Se sube el paquete marcado TAM; el que no lo está vuelve a producción.

### Agentes

| Agente | Qué hace | Quién lo llama |
|---|---|---|
| `kaynak-dogrulayici` | Contrasta referencias religiosas, citas, fechas y nombres con las fuentes; no cambia el texto. | Producción, Hakkı |
| `kullanici-test-uzmani` | Usa la app en un simulador como quien la abre por primera vez y anota dónde se atasca, con capturas. | Diseño, Juegos |
| `video-yapimcisi` | A partir de un guion aprobado genera por código un vídeo vertical con voz y subtítulos. | Producción |
| `video-elestirmeni` | Mide el vídeo con una lista de 15 puntos antes de publicar. | Producción |
| `icerik-yazari` | Escribe ganchos, guiones, descripciones y comentarios fijados. | Producción |
| `stil-danismani` | Propone 2-3 estilos para un vídeo o imagen (Lemo-Opuscar se instala aparte). | Producción |
| `kamil-jr` | Revisa tendencias varias veces por semana y escribe un informe corto con fuentes. | Producción |
| `ozer-bulucu` | Busca posibles empresas compradoras en fuentes públicas y elimina duplicados. | Búsqueda de clientes |
| `ozer-cevap` | Redacta la respuesta a un correo de cliente usando solo los precios del archivo de precios. | Búsqueda de clientes |
| `dagitim-dogrulayici` | Comprueba que el contenido subido y programado sea igual en todas las plataformas y lista los días vacíos; solo lee. | Distribución, Hakkı |
| `panel-operatoru` | Mantiene el panel local opcional de redes sociales y sus scripts de recuento; no toca las cuentas. | Hakkı |
| `yazilimci` | Hace un encargo en una rama aparte, con pruebas y compilación; no hace push. | Software |
| `yukleyici` | Sube y programa un paquete que tú has aprobado y lo comprueba en la lista de programados. | Distribución |

Algunos skills y agentes que usan las mesas son de terceros y no vienen en este repositorio.

### Lo que Hakkı no hace

- No publica ni envía mensajes por ti; prepara el borrador y tú pulsas "Enviar".
- No sube apps a ninguna tienda.
- No hace force push.
- No escribe el valor de secretos ni claves en ninguna parte.
- No instala herramientas hasta que digas "instala".

Son reglas escritas en los archivos de skills, no un candado técnico. Los permisos siguen en tus manos.

## Qué hay dentro

Los archivos de skills, los agentes y las páginas están en turco. Solo se han traducido los README.

| Carpeta | Contenido |
|---|---|
| `skills/hakki/` | El skill del CEO, la rutina común para cuando algo se atasca, `duzeltmeler.py` (recoge tus propios mensajes de las transcripciones; sin modelo y sin red) |
| `skills/*-masasi/`, `skills/urun-masalari/` | Mesas: software, educación, ayuda, finanzas, seguridad, diseño, legal, auditoría, YouTube, Instagram, contratación y repositorios, búsqueda de clientes, marketing y juegos |
| `agents/` | Verificador de fuentes, probador de usuario, productor y crítico de vídeo, redactor, asesor de estilo, Kamil Jr., buscador de clientes y redactor de respuestas, verificador de distribución, operador del panel, cargador |
| `sablonlar/` | Plantillas vacías de registro y puntuación, estándares de auditoría, ejemplo de regla "a producción" |
| `sayfalar/` | Páginas HTML locales de la oficina, con datos de ejemplo |
| `panel/` | Panel opcional de redes sociales: contenido programado y publicado y cifras de YouTube, Instagram, Facebook y X en una sola página local. Se abre con datos de ejemplo, sin claves. Instalación: [panel/KURULUM.md](panel/KURULUM.md) |
| `araclar/ucretsiz` | Un pequeño script que envía el trabajo de texto pesado a modelos gratuitos a través de un enrutador local |

Reglas que merece la pena copiar: contratar agentes de tu propio archivo y retirarlos, "quien revisa no produce", una lista de alto para lo que no se puede deshacer y un orden fijo para desatascarse.

## Instalación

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

Opcional: pon `araclar/ucretsiz` en `~/.local/bin/`. Necesita un servidor [OmniRoute](KAYNAKLAR.md) local y una clave en `~/.config/ucretsiz.env`.

Después sustituye los marcadores `<kök>` (tu carpeta de proyectos) y `<proje>` (un proyecto) por tus propias rutas.

## Léelo antes de usarlo

- `sablonlar/CLAUDE.md.ornek` puede permitir que las sesiones hagan **merge y push sin preguntar**. No lo añadas sin leerlo.
- `duzeltmeler.py` lee todas las transcripciones de Claude Code de tu ordenador. No envíes su salida a ningún sitio.
- La mesa legal no da asesoramiento jurídico.
- Los skills, agentes y herramientas de terceros no están en este repositorio; consulta [KAYNAKLAR.md](KAYNAKLAR.md). Si los tienes instalados, Hakkı los usa; si no, se los salta.
- Algunas reglas dependen de las herramientas de sesión de la aplicación de escritorio de Claude (`list_sessions`, `send_message`).
- `masalar.html` y `ofis.html` cargan fuentes de Google Fonts (SIL OFL). Borra la línea `<link>` para trabajar sin conexión; entran las fuentes del sistema.

## Uso en otras herramientas

Hay archivos de entrada breves para Codex, Cursor, Antigravity, Gemini CLI y ChatGPT. Las reglas de las mesas se trasladan; enviar trabajo a otras sesiones solo funciona en Claude Code. Solo se ha probado Antigravity, con una única prueba de planificación. Instalación y límites (en turco): [KURULUM-DIGER.md](KURULUM-DIGER.md).

## Privacidad y datos

- **A nosotros no nos llega nada.** Hakkı no tiene servidor, telemetría ni analítica; son archivos en tu ordenador. En este repositorio hay tres cosas que salen al exterior: al abrir `masalar.html` u `ofis.html` se cargan fuentes de Google Fonts, `ucretsiz` funciona como se explica abajo, y el panel opcional, si lo configuras con tus propias claves, lee tus cifras de las API de YouTube y Meta. Las herramientas de terceros que instales y lo que Claude haga por ti (búsquedas web, `git push`, servicios conectados) se rigen por sus propias condiciones.
- **Lo que escribes llega a tu proveedor de IA.** Tus mensajes y los archivos que Claude lee se envían al proveedor de la cuenta que usas (Anthropic, si usas Claude) y quedan sujetos a sus condiciones.
- **`ucretsiz` es opcional.** El script solo se conecta a un enrutador en tu propio ordenador (`127.0.0.1`), y ese enrutador reenvía el texto a servicios externos de modelos gratuitos. No le des contraseñas, claves ni datos personales. Rechaza nombres de archivo que parecen secretos, pero no revisa el contenido. Una vez instalado, las mesas pueden enviarle trabajo de texto por su cuenta.
- **Tus registros se quedan en tu disco.** `kayit.md`, `zevk.md` y `karne.md` son archivos locales; cuando Claude los lee, su contenido va a tu proveedor como todo lo demás. Si guardas `~/.claude` en git, añade esto a su `.gitignore`:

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

`duzeltmeler.py` lee tu historial de sesiones en tu ordenador y no envía nada por sí mismo; solo anota la hora del último escaneo en `.son-tarama`. Pero cuando Hakkı lo ejecuta dentro de una sesión, su salida pasa a la conversación y por tanto llega a tu proveedor.

## Licencia

MIT, ver [LICENSE](LICENSE).

## Contacto

Preguntas y comentarios: [info@cakapps.com](mailto:info@cakapps.com) · GitHub Issues
