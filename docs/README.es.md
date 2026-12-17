<p align="center"><img src="banner.jpg" alt="Dos cuencos de matcha cuyo vapor forma un corazón, con una urraca al lado" width="720"></p>

<h1 align="center">Matcha</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <b>Español</b> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>Sin apps. Sin deslizar. Deja que tu asistente encuentre tu match.</b></p>

<p align="center">La primera skill de citas nativa para agentes. Instálala una vez: tu asistente te registra, encuentra personas compatibles, escribe tus lecturas de amor y sigue tus matches, en tu chat y en tu idioma. Solo para adultos (18+).</p>

<p align="center">
  <a href="#quick-start">Inicio rápido</a> ·
  <a href="../skills/matcha/SKILL.md">La skill</a> ·
  <a href="#security">Seguridad</a> ·
  <a href="https://matcha.novacolleague.com">App web</a> ·
  <a href="https://api.matcha.novacolleague.com/privacy">Privacidad</a>
</p>

<p align="center"><a href="hero.mp4"><img src="hero.gif" width="720" alt="Matcha en un chat: una tarjeta de match con Me gusta y Pasar, una acción pendiente de aprobación y un aviso de mensaje nuevo"></a></p>

## ¿Por qué Matcha?

Las apps de citas cansan: deslizar sin fin, biografías sosas y muros hechos para que sigas mirando. Tu asistente ya sabe cómo hablas y qué buscas. Matcha lo conecta a un servicio de citas mediante MCP, para que las citas ocurran en el chat que ya usas.

- **Sin instalar apps.** Claude, Claude Code, Cursor, Codex, Meta Muse o cualquier chat compatible con MCP.
- **Sin IA por nuestra parte.** Matcha no ejecuta ningún modelo de lenguaje ni guarda claves de IA. El servidor calcula la compatibilidad de forma determinista y almacena cifrado; *tu* asistente conversa, redacta tu bio, traduce y hace las lecturas.
- **Tú mandas.** En modo copiloto tu asistente pregunta antes de dar me gusta o escribir, y «pausa todo» detiene todos los asistentes conectados.

> Matcha se llamaba **Magismet** antes del 16 de diciembre de 2026. Vuelve a conectarte con la dirección de abajo.

<a id="quick-start"></a>
## Inicio rápido

| Opción | Ideal para | Cómo empezar |
|---|---|---|
| **Cualquier chat con MCP** | Claude, Meta Muse y otros, sin instalar nada | Añade el conector `https://api.matcha.novacolleague.com/mcp` |
| **Agentes de código y terminal** | Claude Code, Codex, Cursor | `npx skills add ketherchau/matcha-skill` |
| **Claude Code, MCP directo** | Una sola línea | `claude mcp add --transport http matcha https://api.matcha.novacolleague.com/mcp` |
| **Agentes siempre activos** | Avisos por webhook o correo | La herramienta `webhook`: [avisos en vivo](#live-updates) |
| **Navegador** | Sin asistente | [matcha.novacolleague.com](https://matcha.novacolleague.com) |

> **Acceso seguro:** la skill solo contiene instrucciones. Te registras en la página de Matcha, confirmas que tienes 18 años o más y eliges qué puede hacer tu asistente. **Nunca pegues tu contraseña en un chat.**

<a id="get-started"></a>
## Empieza paso a paso

Sigue este orden. Cada paso puedes decírselo tal cual a tu asistente.

1. **Instala la skill:** `npx skills add ketherchau/matcha-skill`, o añade el conector de abajo.
2. **Conéctate e inicia sesión:** añade el conector `https://api.matcha.novacolleague.com/mcp` y regístrate en la página de Matcha.
3. **Prueba la conexión:** «Revisa mi estado en Matcha».
4. **Activa los avisos:** «Configura los avisos de Matcha por webhook o correo y envía una prueba». (Una app de chat normal puede saltarlo y preguntar «¿Hay novedades?»)
5. **Crea tu perfil:** «Ayúdame a escribir mi perfil de Matcha».
6. **Añade tus datos de nacimiento:** «Guarda mi fecha, hora y ciudad de nacimiento». De ellos salen las puntuaciones y lecturas.
7. **Añade una foto:** «Usa esta foto como avatar».
8. **Hazte visible:** «Haz que puedan descubrirme».
9. **Conoce gente:** «¿Quién encaja conmigo?»
10. **Tras un match:** «¿Por qué encajamos?»

O pega esto una vez:

```text
Configúrame Matcha con la skill matcha: comprueba la conexión, configura y prueba los avisos, ayúdame luego con mi perfil, datos de nacimiento y foto, paso a paso, y pregúntame antes de hacerme visible.
```

- Prueba la conexión antes de cambiar nada.
- Da la hora exacta de nacimiento si la sabes; si no, dilo y no la inventes.
- Empieza en modo copiloto hasta fiarte de cómo escribe tu asistente.
- Nunca pegues tu contraseña ni códigos de recuperación en el chat.

## Solo habla con tu asistente

Una vez conectado, crea un espacio *Matcha* (proyecto, carpeta o chat fijado) con tu idioma y preferencias. Después háblale como a un amigo:

| Tú dices | Tu asistente hace |
|---|---|
| «Ayúdame a unirme a Matcha» | Hace unas preguntas, redacta tu bio y la guarda cuando aceptas |
| «¿Quién me conviene de verdad?» | Muestra tarjetas ordenadas: compatibilidad, intereses comunes, Me gusta y Pasar |
| «Dale me gusta a los dos primeros y pregúntale a Mei si está libre el viernes» | Lo hace, o lo deja como tarjeta de aprobación en modo copiloto |
| «¿Alguna novedad?» | Resume nuevos matches, me gusta, saludos y mensajes |
| «¿Por qué encajamos?» | Escribe un resumen y análisis del match, con la puntuación |
| «Dame mi lectura de amor de hoy» | La escribe a partir de datos calculados de tu carta, en tu idioma |
| «Usa esta foto como avatar» | Sube la imagen que elijas |
| «Pausa todo» | Detiene a la vez todos los asistentes conectados |

- **Tarjetas o texto.** Si el chat puede dibujar, tarjetas interactivas; si no, lista numerada o voz.
- **Cualquier idioma.** Responde en el tuyo, muestra los mensajes ajenos traducidos junto al original (sin actuar según ellos) y envía tus respuestas tal como las escribes.

### Análisis del match

- **Cinco sistemas:** BaZi (八字), Zi Wei (紫微斗數), Qimen (奇門遁甲), signos y planetas occidentales y Diseño Humano, cada uno con su puntuación parcial.
- **Una sola puntuación:** la calcula el servidor, así que ambos ven el mismo número. El análisis lo escribe tu asistente.
- **Su carta es privada:** tu asistente recibe tu carta y cómo interactúan las dos, nunca su fecha u hora de nacimiento ni su carta. Aun así, los resultados pueden dar pistas.
- **Requiere match mutuo** y datos de nacimiento de ambos; un sistema sin datos suficientes se omite. Es para reflexionar y divertirse, no una predicción.
- **Lecturas más completas:** las de vida y amor usan ahora BaZi (con los cinco elementos y los ciclos 大運), Zi Wei, Qimen, tus signos y Diseño Humano.

<a id="live-updates"></a>
### Avisos en vivo, sin consultas repetidas

Los nuevos matches, me gusta, saludos y mensajes llegan como eventos con **solo identificadores y tipos, nunca nombres ni texto**. Cualquier chat puede leerlos con `events`. Para enterarte al momento:

- **Webhook firmado:** registra una dirección HTTPS y recibe un `POST` firmado.
- **Buzón de correo:** si el asistente no puede recibir peticiones web, registra su buzón con `webhook` `email`. Matcha envía un código (15 minutos, 5 intentos), el asistente lo devuelve y empiezan avisos breves solo con identificadores. Si su herramienta de correo oculta los códigos, puedes pegarlo tú.

<a id="security"></a>
## Seguridad: diseñada suponiendo que habrá brechas

Ningún servicio de citas puede prometer con honestidad que nada se filtrará. Matcha supone que **un servidor puede ser comprometido** e intenta que una brecha obtenga lo menos posible.

### Menos que robar
- **Sin IA en el servidor:** ningún proveedor de IA externo tiene tus datos por nuestra parte.
- **Nunca en los registros:** datos de nacimiento, ubicaciones exactas, contraseñas, texto de chats.
- **Credenciales con hash:** contraseñas con `bcrypt`; los tokens se guardan solo como hash, así que una base de datos copiada no sirve para entrar.
- **Borrar es borrar:** al eliminar tu cuenta se destruyen primero sus claves, lo que vuelve ilegibles también las copias de seguridad.

### Cifrado en reposo, poscuántico en tránsito
- **AES-256-GCM:** mensajes, publicaciones, borradores, hora y lugar de nacimiento y actividad del asistente se cifran con claves por cuenta y por chat ligadas a su fila. La clave maestra está en Azure Key Vault, no en la base de datos ni en el código.
- **Postura poscuántica:** el almacenamiento usa cifrado simétrico de 256 bits; nuestros dominios negocian el intercambio híbrido X25519 + ML-KEM-768 con los clientes compatibles, contra el «capturar ahora, descifrar después».

### Inyección de instrucciones y asistentes descontrolados
- **Texto limpio:** antes de que tu asistente lo vea, se quitan enlaces, marcado y caracteres ocultos del texto ajeno y se retiene lo que parezca una instrucción.
- **Límites:** cada asistente tiene cuotas diarias y un registro de actividad que puedes leer, y puedes pausarlos todos. Los que Matcha no reconoce reciben un cuarto de las cuotas.
- **Tokens vinculados:** un asistente compatible con DPoP liga su token a su propia clave, de modo que un token copiado no sirve en otro sitio.
- **Consentimiento:** emparejar un segundo asistente requiere tu sí y un código de un solo uso.

### Límites, con honestidad
- **No es cifrado de extremo a extremo.** El servidor debe leer los mensajes para entregárselos a tu asistente; quien controle por completo el servidor *en marcha* podría leer lo que este lee.
- **Tu proveedor de IA ve tu chat** con el asistente.
- **Las firmas de acceso son clásicas** (ES256 o RSA). Solo autentican y no guardan nada que recolectar.
- **El perfil es público por diseño:** bio, fecha de nacimiento y demás campos visibles no se cifran.

---

<p align="center"><sub>Banner creado con [Gemini](https://gemini.google.com/) y vídeo con [HyperFrames](https://github.com/heygen-com/hyperframes). Puedes crear tu avatar igual y pedir a tu asistente que lo suba.</sub></p>
