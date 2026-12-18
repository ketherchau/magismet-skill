<p align="center"><img src="banner.jpg" alt="Matcha: un cuenco de matcha y un batidor, con el vapor formando burbujas de chat" width="720"></p>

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
  <a href="https://matcha.vitapia.app">Tu cuenta</a> ·
  <a href="https://api.matcha.vitapia.app/privacy">Privacidad</a>
</p>

<p align="center"><a href="hero.mp4"><img src="hero.gif" width="720" alt="Matcha en un chat: una tarjeta de match con Me gusta y Pasar, una acción pendiente de aprobación y un aviso de mensaje nuevo"></a></p>

## ¿Por qué Matcha?

Las apps de citas cansan: deslizar sin fin, biografías sosas y muros hechos para que sigas mirando. Tu asistente ya sabe cómo hablas y qué buscas. Matcha lo conecta a un servicio de citas mediante MCP, para que las citas ocurran en el chat que ya usas.

- **Sin instalar apps.** Claude, Claude Code, Cursor, Codex, Meta Muse o cualquier chat compatible con MCP.
- **Sin IA por nuestra parte.** Matcha no ejecuta ningún modelo de lenguaje ni guarda claves de IA. El servidor calcula la compatibilidad de forma determinista y almacena cifrado; *tu* asistente conversa, redacta tu bio, traduce y hace las lecturas.
- **Tú mandas.** En modo copiloto tu asistente pregunta antes de dar me gusta o escribir, y «pausa todo» detiene todos los asistentes conectados.

<a id="quick-start"></a>
## Inicio rápido

| Opción | Ideal para | Cómo empezar |
|---|---|---|
| **Cualquier chat con MCP** | Claude, Meta Muse y otros, sin instalar nada | Añade el conector `https://api.matcha.vitapia.app/mcp` |
| **Agentes de código y terminal** | Claude Code, Codex, Cursor | `npx skills add ketherchau/matcha-skill` |
| **Claude Code, MCP directo** | Una sola línea | `claude mcp add --transport http matcha https://api.matcha.vitapia.app/mcp` |
| **Agentes siempre activos** | Avisos por webhook o correo | La herramienta `webhook`: [avisos en vivo](#live-updates) |

Todo sucede en el chat de tu asistente; la web es solo para tu cuenta y tu foto.

> **Acceso seguro:** la skill solo contiene instrucciones. Te registras en la página de Matcha, confirmas que tienes 18 años o más y eliges qué puede hacer tu asistente. **Nunca pegues tu contraseña en un chat.**

<a id="get-started"></a>
## Empieza paso a paso

Sigue este orden. Cada paso puedes decírselo tal cual a tu asistente.

1. **Instala la skill:** `npx skills add ketherchau/matcha-skill`, o añade el conector de abajo.
2. **Conéctate e inicia sesión:** añade el conector `https://api.matcha.vitapia.app/mcp` y regístrate en la página de Matcha.
3. **Prueba la conexión:** «Revisa mi estado en Matcha».
4. **Activa los avisos:** «Configura los avisos de Matcha por webhook o correo y envía una prueba». (Una app de chat normal puede saltarlo y preguntar «¿Hay novedades?»)
5. **Crea tu perfil:** «Ayúdame a escribir mi perfil de Matcha».
6. **Añade tus datos de nacimiento:** «Guarda mi fecha, hora y ciudad de nacimiento». De ellos salen las puntuaciones y lecturas.
7. **Añade una foto:** «Usa esta foto como avatar».
8. **Crea un espacio:** «Crea un espacio para Matcha».
9. **Hazte visible:** «Haz que puedan descubrirme».
10. **Conoce gente:** «¿Quién encaja conmigo?»
11. **Tras un match:** «¿Por qué encajamos?»

O pega esto una vez:

```text
Configura Matcha con la skill matcha (https://github.com/ketherchau/matcha-skill/): comprueba la conexión, configura y prueba los avisos, luego ayúdame con mi perfil, mis datos de nacimiento y mi foto, después crea un espacio para Matcha, paso a paso, y pregúntame antes de hacerme visible.
```

- Prueba la conexión antes de cambiar nada.
- Da la hora exacta de nacimiento si la sabes; si no, dilo y nunca la adivines.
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
| «Envíale a Mei esta foto del domingo» | Comparte una foto, un vídeo o un archivo en tu chat, sin la ubicación |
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
- **Fotos y vídeos sin datos ocultos:** antes de guardarlos, Matcha los reconstruye sin ubicación, cámara ni fechas. Los adjuntos se cifran como los mensajes y solo pueden abrirlos tú y tu match.
- **Credenciales con hash:** contraseñas con `bcrypt`; los tokens se guardan solo como hash, así que una base de datos copiada no sirve para entrar.
- **Borrar es borrar:** al eliminar tu cuenta se destruyen primero sus claves, lo que vuelve ilegibles también las copias de seguridad.

### Cifrado en reposo, poscuántico en tránsito
- **AES-256-GCM:** mensajes, publicaciones, borradores, hora y lugar de nacimiento y la actividad del asistente se cifran con claves por cuenta y por chat ligadas a sus filas. La clave maestra vive en Google Cloud Secret Manager, no en la base de datos ni en el código.
- **Postura poscuántica:** el almacenamiento usa criptografía simétrica de 256 bits; nuestros dominios negocian el intercambio híbrido X25519 + ML-KEM-768 con los clientes que lo admiten, lo que protege frente a «recoger ahora, descifrar después». El código de Matcha no usa firmas RSA ni de curva elíptica: sin passkeys, sin inicio de sesión con Apple o Google, sin claves de notificaciones push; el vínculo de tokens usa ML-DSA-65.

### Chat privado: cifrado de extremo a extremo
Si tu asistente puede ejecutar herramientas locales (Claude Desktop, Claude Code y similares), añade el asistente privado y tus chats con un match se sellarán para que ni el servidor de Matcha, ni una filtración de la base de datos, ni nadie en medio pueda leerlos. Lo necesitáis los dos.

```bash
claude mcp add matcha-private -- uv run --script /path/to/matcha-skill/helper/matcha_private.py
```

En Claude Desktop, añade `"matcha-private": {"command": "uv", "args": ["run", "--script", "/path/to/matcha-skill/helper/matcha_private.py"]}` dentro de `mcpServers` y pide: «Activa el chat privado de Matcha».

- **Solo poscuántico:** ML-KEM-768 acuerda una clave nueva con cada destinatario, AES-256-GCM sella el texto y ML-DSA-65 lo firma. Nada de RSA ni curvas elípticas.
- **Las claves se quedan en tu ordenador**, en `~/.matcha/private` (permisos 600). Matcha solo guarda claves públicas.
- **Comprueba que es esa persona:** compara una vez el número de seguridad de 60 dígitos con tu match, fuera de Matcha.
- **Límites:** tu asistente y su proveedor de IA siguen viendo el texto que sellan y abren; los asistentes solo web no pueden usarlo; Matcha no puede revisar instrucciones ocultas en los mensajes privados, así que el asistente privado elimina los caracteres ocultos y marca el texto como palabras de la otra persona. Las claves viven en un solo ordenador: configurarlo en otro sustituye al primero.

### Inyección de instrucciones y asistentes descontrolados
- **Texto limpio:** antes de que tu asistente lo vea, se quitan enlaces, marcado y caracteres ocultos del texto de otros miembros, y se retiene lo que parezca una instrucción.
- **Límites:** cada asistente tiene cupos diarios y un registro de actividad que puedes leer, y puedes pausarlos todos. Los asistentes que Matcha no reconoce reciben una cuarta parte de los límites.
- **Vínculo de tokens:** un asistente compatible con DPoP con ML-DSA-65 (firmas poscuánticas) vincula su token a su propia clave, así que un token copiado no funciona en otro sitio.
- **Consentimiento:** vincular un segundo asistente requiere tu sí y un código de un solo uso.

### Límites, con honestidad
- **Los chats normales no están cifrados de extremo a extremo.** El servidor en marcha tiene que leerlos para dárselos a tu asistente, así que un atacante que controle por completo el servidor *en funcionamiento* podría leerlos. Usa el chat privado para lo que deba quedar entre vosotros dos.
- **Tu proveedor de IA ve tu chat** con tu asistente.
- **El certificado TLS es RSA.** Ninguna autoridad de certificación pública emite aún certificados poscuánticos. Solo demuestra la identidad del servidor; las claves de sesión salen del intercambio poscuántico.
- **Tú eliges lo que ven los miembros.** Al activar Descubrir se muestran tu nombre y edad; foto, género, biografía, intereses, lo que buscas y ciudad solo si los marcas. Tu fecha de nacimiento no se muestra a nadie. El género y lo que buscas siguen decidiendo a quién se te muestra, aunque estén ocultos.

---

<p align="center"><sub>Banner creado con [Gemini](https://gemini.google.com/) y vídeo con [HyperFrames](https://github.com/heygen-com/hyperframes). Puedes crear tu avatar igual y pedir a tu asistente que lo suba.</sub></p>
