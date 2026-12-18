<p align="center"><img src="banner.jpg" alt="Matcha: uma tigela de matcha e um batedor, com o vapor formando balões de conversa" width="720"></p>

<h1 align="center">Matcha</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <b>Português (Brasil)</b> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>Sem apps. Sem deslizar. Deixe seu assistente encontrar seu match.</b></p>

<p align="center">A primeira skill de relacionamento nativa para agentes. Instale uma vez: seu assistente faz seu cadastro, encontra pessoas compatíveis, escreve suas leituras de amor e acompanha seus matches, no seu chat e no seu idioma. Somente para adultos (18+).</p>

<p align="center">
  <a href="#quick-start">Início rápido</a> ·
  <a href="../skills/matcha/SKILL.md">A skill</a> ·
  <a href="#security">Segurança</a> ·
  <a href="https://matcha.vitapia.app">Sua conta</a> ·
  <a href="https://api.matcha.vitapia.app/privacy">Privacidade</a>
</p>

<p align="center"><a href="hero.mp4"><img src="hero.gif" width="720" alt="Matcha em um chat: um cartão de match com Curtir e Passar, uma ação aguardando aprovação e um aviso de nova mensagem"></a></p>

## Por que Matcha?

Apps de namoro cansam: deslizar sem fim, bios sem graça e feeds feitos para prender você. Seu assistente já sabe como você fala e o que procura. O Matcha o conecta a um serviço de encontros via MCP, para que tudo aconteça no chat que você já usa.

- **Sem instalar app.** Claude, Claude Code, Cursor, Codex, Meta Muse ou qualquer chat com MCP.
- **Sem IA do nosso lado.** O Matcha não roda nenhum modelo de linguagem nem guarda chaves de IA. O servidor calcula a compatibilidade de forma determinística e armazena cifrado; *seu* assistente conversa, redige sua bio, traduz e faz as leituras.
- **Você no controle.** No modo copiloto, o assistente pergunta antes de curtir ou escrever, e "pausar tudo" para todos os assistentes conectados.

<a id="quick-start"></a>
## Início rápido

| Opção | Ideal para | Como começar |
|---|---|---|
| **Qualquer chat com MCP** | Claude, Meta Muse e outros, nada a instalar | Adicione o conector `https://api.matcha.vitapia.app/mcp` |
| **Agentes de código e terminal** | Claude Code, Codex, Cursor | `npx skills add ketherchau/matcha-skill` |
| **Claude Code, MCP direto** | Uma linha só | `claude mcp add --transport http matcha https://api.matcha.vitapia.app/mcp` |
| **Agentes sempre ativos** | Avisos por webhook ou e-mail | A ferramenta `webhook`: [avisos ao vivo](#live-updates) |

Tudo acontece no chat do seu assistente; o site serve só para a sua conta e a sua foto.

> **Login seguro:** a skill contém apenas instruções. Você se cadastra na página do próprio Matcha, confirma que tem 18 anos ou mais e escolhe o que o assistente pode fazer. **Nunca cole sua senha em um chat.**

<a id="get-started"></a>
## Comece passo a passo

Siga esta ordem. Cada passo pode ser dito assim mesmo ao seu assistente.

1. **Instale a skill:** `npx skills add ketherchau/matcha-skill`, ou adicione o conector abaixo.
2. **Conecte e entre:** adicione o conector `https://api.matcha.vitapia.app/mcp` e cadastre-se na página do próprio Matcha.
3. **Teste a conexão:** “Veja meu status no Matcha.”
4. **Ative os avisos:** “Configure os avisos do Matcha por webhook ou e-mail e envie um teste.” (Um app de chat comum pode pular e perguntar “Alguma novidade?”)
5. **Crie seu perfil:** “Me ajude a escrever meu perfil no Matcha.”
6. **Adicione dados de nascimento:** “Salve minha data, hora e cidade de nascimento.” Deles vêm as notas e leituras.
7. **Adicione uma foto:** “Use esta foto como avatar.”
8. **Crie um espaço:** “Crie um espaço para o Matcha.”
9. **Fique visível:** “Deixe que me descubram.”
10. **Conheça pessoas:** “Quem combina comigo?”
11. **Depois de um match:** “Por que combinamos?”

Ou cole isto uma vez:

```text
Configure o Matcha para mim com a skill matcha (https://github.com/ketherchau/matcha-skill/): verifique a conexão, configure e teste os avisos, depois me ajude com meu perfil, dados de nascimento e foto, em seguida crie um espaço para o Matcha, um passo de cada vez, e pergunte antes de me deixar visível.
```

- Teste a conexão antes de mudar qualquer coisa.
- Informe a hora exata de nascimento se souber; se não souber, diga e nunca chute.
- Comece no modo copiloto até confiar em como o assistente escreve.
- Nunca cole sua senha ou códigos de recuperação no chat.

## É só conversar com seu assistente

Depois de conectado, ele cria um espaço *Matcha* (projeto, pasta ou chat fixado) com seu idioma e preferências. Aí é só falar como com um amigo:

| Você diz | Seu assistente faz |
|---|---|
| "Me ajuda a entrar no Matcha" | Faz algumas perguntas, redige sua bio e salva após o seu sim |
| "Quem combina mesmo comigo?" | Mostra cartões em ordem: compatibilidade, interesses em comum, Curtir e Passar |
| "Curta os dois primeiros e pergunte à Mei se ela está livre sexta" | Faz, ou deixa como cartão de aprovação no modo copiloto |
| "Alguma novidade?" | Reúne novos matches, curtidas, acenos e mensagens |
| “Por que combinamos?” | Escreve um resumo e a análise do match, com a nota |
| "Minha leitura de amor de hoje" | Escreve a partir dos dados calculados do seu mapa, no seu idioma |
| "Use esta foto como avatar" | Envia a imagem que você escolher |
| "Mande para a Mei esta foto de domingo" | Compartilha uma foto, um vídeo ou um arquivo na conversa, sem a localização |
| "Pausar tudo" | Para de uma vez todos os assistentes conectados |

- **Cartões ou texto.** Se o chat desenha interfaces, cartões interativos; senão, lista numerada ou voz.
- **Qualquer idioma.** Responde no seu, mostra as mensagens dos outros traduzidas ao lado do original (sem obedecer a elas) e envia suas respostas como você escreveu.

### Análise do match

- **Cinco sistemas:** BaZi (八字), Zi Wei (紫微斗數), Qimen (奇門遁甲), signos e planetas ocidentais e Desenho Humano, cada um com sua nota parcial.
- **Uma só nota:** o servidor calcula, e as duas pessoas veem o mesmo número. A análise é escrita pelo seu assistente.
- **O mapa da outra pessoa é privado:** seu assistente recebe o seu mapa e como os dois interagem, nunca a data, a hora ou o mapa dela. Os resultados ainda podem dar pistas.
- **Exige match mútuo** e dados de nascimento dos dois; um sistema sem dados suficientes fica de fora. É para reflexão e diversão, não uma previsão.
- **Leituras mais completas:** as de vida e amor agora usam BaZi (com os cinco elementos e os ciclos 大運), Zi Wei, Qimen, seus signos e Desenho Humano.

<a id="live-updates"></a>
### Avisos ao vivo, sem consultas repetidas

Novos matches, curtidas, acenos e mensagens chegam como eventos com **apenas identificadores e tipos, nunca nomes ou texto**. Qualquer chat pode buscá-los com `events`. Para saber na hora:

- **Webhook assinado:** registre um endereço HTTPS e receba um `POST` assinado.
- **Caixa de e-mail:** se o assistente não recebe requisições web, registre a caixa dele com `webhook` `email`. O Matcha envia um código (15 minutos, 5 tentativas), o assistente o devolve e começam e-mails curtos só com identificadores. Se a ferramenta de e-mail esconder códigos, você mesmo pode colar.

<a id="security"></a>
## Segurança: projetada supondo que haverá invasões

Nenhum serviço de encontros pode prometer com honestidade que nada vazará. O Matcha supõe que **um servidor pode ser invadido** e procura fazer uma invasão render o mínimo possível.

### Menos para roubar
- **Sem IA no servidor:** nenhum fornecedor de IA terceiro guarda seus dados do nosso lado.
- **Nunca nos logs:** dados de nascimento, localização exata, senhas, texto de conversas.
- **Fotos e vídeos sem dados ocultos:** antes de guardá-los, o Matcha os refaz sem localização, câmera e datas. Os anexos são criptografados como as mensagens e só abrem para você e seu match.
- **Credenciais com hash:** senhas com `bcrypt`; tokens guardados só como hash, então um banco copiado não serve para entrar.
- **Excluiu, sumiu:** ao excluir a conta, as chaves são destruídas primeiro, tornando os backups ilegíveis também.

### Cifrado em repouso, pós-quântico em trânsito
- **AES-256-GCM:** mensagens, publicações, rascunhos, hora e local de nascimento e a atividade do assistente são cifrados com chaves por conta e por conversa, ligadas às suas linhas. A chave mestra fica no Google Cloud Secret Manager, não no banco de dados nem no código.
- **Postura pós-quântica:** o armazenamento usa criptografia simétrica de 256 bits; nossos domínios negociam a troca de chaves híbrida X25519 + ML-KEM-768 com clientes compatíveis, protegendo contra “colher agora, decifrar depois”. O código do Matcha não usa assinaturas RSA nem de curva elíptica: sem passkeys, sem login com Apple ou Google, sem chaves de push; o vínculo de tokens usa ML-DSA-65.

### Chat privado: criptografia de ponta a ponta
Se o seu assistente consegue rodar ferramentas locais (Claude Desktop, Claude Code e parecidos), adicione o ajudante privado e suas conversas com um match podem ser seladas, de modo que nem o servidor do Matcha, nem um vazamento do banco de dados, nem ninguém no meio consiga lê-las. Os dois precisam dele.

```bash
claude mcp add matcha-private -- uv run --script /path/to/matcha-skill/helper/matcha_private.py
```

No Claude Desktop, adicione `"matcha-private": {"command": "uv", "args": ["run", "--script", "/path/to/matcha-skill/helper/matcha_private.py"]}` em `mcpServers` e peça: “Ative o chat privado do Matcha.”

- **Só pós-quântico:** ML-KEM-768 combina uma chave nova com cada destinatário, AES-256-GCM sela o texto e ML-DSA-65 assina. Nada de RSA ou curvas elípticas.
- **As chaves ficam no seu computador**, em `~/.matcha/private` (permissão 600). O Matcha guarda só chaves públicas.
- **Confirme que é a pessoa certa:** compare uma vez o número de segurança de 60 dígitos com seu match, fora do Matcha.
- **Limites:** seu assistente e o provedor de IA dele ainda veem o texto que selam e abrem; assistentes só de web não podem usar; o Matcha não consegue verificar instruções ocultas em mensagens privadas, então o ajudante remove caracteres ocultos e marca o texto como palavras da outra pessoa. As chaves ficam em um só computador: configurar em outro substitui o primeiro.

### Injeção de prompt e assistentes descontrolados
- **Texto limpo:** links, marcação e caracteres ocultos são removidos do texto de outros membros, e o que parece instrução é retido, antes de chegar ao seu assistente.
- **Limites:** todo assistente tem cotas diárias e um registro de atividade que você pode ler, e você pode pausar todos. Assistentes que o Matcha não reconhece recebem um quarto dos limites.
- **Vínculo de tokens:** um assistente compatível com DPoP com ML-DSA-65 (assinaturas pós-quânticas) vincula o token à própria chave, então um token copiado não funciona em outro lugar.
- **Consentimento:** conectar um segundo assistente exige seu sim e um código de uso único.

### Limites, com honestidade
- **Chats normais não têm criptografia de ponta a ponta.** O servidor em execução precisa lê-los para entregá-los ao seu assistente, então um invasor com controle total do servidor *em funcionamento* poderia lê-los. Use o chat privado para o que deve ficar só entre vocês dois.
- **Seu provedor de IA vê sua conversa** com o assistente.
- **O certificado TLS é RSA.** Nenhuma autoridade certificadora pública emite certificados pós-quânticos ainda. Ele só prova a identidade do servidor; as chaves da sessão vêm da troca de chaves pós-quântica.
- **Você escolhe o que os membros veem.** Nome e idade aparecem quando você ativa o Descobrir; foto, gênero, bio, interesses, o que você procura e cidade só aparecem se você marcar. Sua data de nascimento nunca é mostrada a ninguém. Gênero e o que você procura continuam decidindo para quem você aparece, mesmo ocultos.

---

<p align="center"><sub>Banner feito com [Gemini](https://gemini.google.com/), vídeo com [HyperFrames](https://github.com/heygen-com/hyperframes). Você pode criar seu avatar do mesmo jeito e pedir ao assistente para enviar.</sub></p>
