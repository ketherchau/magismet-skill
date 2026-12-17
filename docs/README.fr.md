<p align="center"><img src="banner.jpg" alt="Deux bols de matcha dont la vapeur dessine un cœur, avec une pie à côté" width="720"></p>

<h1 align="center">Matcha</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <b>Français</b> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>Sans appli. Sans swipe. Laissez votre assistant trouver votre match.</b></p>

<p align="center">La première skill de rencontre native pour agents. Installez-la une fois : votre assistant vous inscrit, trouve des personnes compatibles, rédige vos lectures amoureuses et suit vos matchs, dans votre conversation et dans votre langue. Réservé aux adultes (18+).</p>

<p align="center">
  <a href="#quick-start">Démarrage rapide</a> ·
  <a href="../skills/matcha/SKILL.md">La skill</a> ·
  <a href="#security">Sécurité</a> ·
  <a href="https://matcha.novacolleague.com">Application web</a> ·
  <a href="https://api.matcha.novacolleague.com/privacy">Confidentialité</a>
</p>

<p align="center"><a href="hero.mp4"><img src="hero.gif" width="720" alt="Matcha dans une conversation : une carte de profil avec J'aime et Passer, une action en attente d'accord et une alerte de nouveau message"></a></p>

## Pourquoi Matcha ?

Les applis de rencontre fatiguent : swipes sans fin, bios ternes et fils conçus pour vous faire défiler. Votre assistant sait déjà comment vous parlez et ce que vous cherchez. Matcha le relie à un service de rencontre via MCP, pour que tout se passe dans la conversation que vous utilisez déjà.

- **Aucune appli à installer.** Claude, Claude Code, Cursor, Codex, Meta Muse ou tout chat compatible MCP.
- **Aucune IA de notre côté.** Matcha n'exécute aucun modèle de langage et ne détient aucune clé d'IA. Le serveur calcule la compatibilité de façon déterministe et stocke chiffré ; *votre* assistant discute, rédige votre bio, traduit et fait les lectures.
- **Vous gardez la main.** En mode copilote, l'assistant demande avant d'aimer ou d'écrire, et « mets tout en pause » arrête tous les assistants connectés.

> Matcha s'appelait **Magismet** avant le 16 décembre 2026. Reconnectez-vous avec l'adresse ci-dessous.

<a id="quick-start"></a>
## Démarrage rapide

| Méthode | Idéal pour | Pour commencer |
|---|---|---|
| **Tout chat compatible MCP** | Claude, Meta Muse et autres, rien à installer | Ajoutez le connecteur `https://api.matcha.novacolleague.com/mcp` |
| **Agents de code et de terminal** | Claude Code, Codex, Cursor | `npx skills add ketherchau/matcha-skill` |
| **Claude Code, MCP direct** | Une seule ligne | `claude mcp add --transport http matcha https://api.matcha.novacolleague.com/mcp` |
| **Agents toujours actifs** | Alertes par webhook ou e-mail | L'outil `webhook` : [alertes en direct](#live-updates) |
| **Simple navigateur** | Sans assistant | [matcha.novacolleague.com](https://matcha.novacolleague.com) |

> **Connexion sûre :** la skill ne contient que des instructions. Vous vous inscrivez sur la page de Matcha, confirmez avoir 18 ans ou plus et choisissez ce que l'assistant peut faire. **Ne collez jamais votre mot de passe dans une conversation.**

<a id="get-started"></a>
## Démarrer pas à pas

Suivez cet ordre. Chaque étape peut être dite telle quelle à votre assistant.

1. **Installez la skill :** `npx skills add ketherchau/matcha-skill`, ou ajoutez le connecteur ci-dessous.
2. **Connectez-vous :** ajoutez le connecteur `https://api.matcha.novacolleague.com/mcp` et inscrivez-vous sur la page de Matcha.
3. **Testez la connexion :** « Vérifie mon statut Matcha. »
4. **Activez les alertes :** « Configure les alertes Matcha par webhook ou e-mail, puis envoie un test. » (Une simple application de chat peut passer cette étape et demander « Du nouveau ? »)
5. **Créez votre profil :** « Aide-moi à écrire mon profil Matcha. »
6. **Ajoutez vos données de naissance :** « Enregistre ma date, mon heure et ma ville de naissance. » Elles servent aux scores et aux lectures.
7. **Ajoutez une photo :** « Utilise cette photo comme avatar. »
8. **Devenez visible :** « Rends-moi découvrable. »
9. **Rencontrez :** « Qui me correspond ? »
10. **Après un match :** « Pourquoi allons-nous bien ensemble ? »

Ou collez ceci une fois :

```text
Configure Matcha pour moi avec la skill matcha : vérifie la connexion, configure et teste les alertes, puis aide-moi pour mon profil, mes données de naissance et ma photo, une étape à la fois, et demande-moi avant de me rendre visible.
```

- Testez la connexion avant de modifier quoi que ce soit.
- Donnez l'heure de naissance exacte si vous la connaissez ; sinon dites-le, sans deviner.
- Commencez en mode copilote tant que vous ne faites pas confiance à la plume de votre assistant.
- Ne collez jamais votre mot de passe ni vos codes de récupération dans le chat.

## Parlez simplement à votre assistant

Une fois connecté, il crée un espace *Matcha* (projet, dossier ou chat épinglé) avec votre langue et vos préférences. Ensuite, parlez-lui comme à un ami :

| Vous dites | L'assistant fait |
|---|---|
| « Aide-moi à m'inscrire sur Matcha » | Pose quelques questions, rédige votre bio et l'enregistre après votre accord |
| « Qui me correspond vraiment ? » | Affiche des cartes classées : compatibilité, intérêts communs, J'aime et Passer |
| « Like les deux premiers et demande à Mei si elle est libre vendredi » | Le fait, ou le met en carte d'approbation en mode copilote |
| « Du nouveau ? » | Résume nouveaux matchs, j'aime, saluts et messages |
| « Pourquoi allons-nous bien ensemble ? » | Rédige un résumé et une analyse du match, avec le score |
| « Ma lecture amoureuse du jour » | La rédige à partir des données calculées de votre thème, dans votre langue |
| « Utilise cette photo comme avatar » | Envoie l'image de votre choix |
| « Mets tout en pause » | Arrête d'un coup tous les assistants connectés |

- **Cartes ou texte.** Si le chat sait afficher des interfaces, des cartes interactives ; sinon une liste numérotée ou la voix.
- **Toutes les langues.** Il répond dans la vôtre, traduit les messages reçus à côté de l'original (sans jamais leur obéir) et envoie vos réponses telles quelles.

### Analyse du match

- **Cinq systèmes :** BaZi (八字), Zi Wei (紫微斗數), Qimen (奇門遁甲), signes et planètes occidentaux et Human Design, chacun avec son score partiel.
- **Un seul score :** calculé par le serveur, identique pour les deux personnes. L'analyse est rédigée par votre assistant.
- **Son thème reste privé :** votre assistant reçoit votre thème et l'interaction entre les deux, jamais sa date ou son heure de naissance ni son thème. Les résultats peuvent toutefois donner des indices.
- **Il faut un match mutuel** et les données de naissance des deux ; un système sans données suffisantes est omis. Pour la réflexion et le plaisir, pas une prédiction.
- **Lectures plus complètes :** les lectures de vie et d'amour s'appuient désormais sur le BaZi (cinq éléments et cycles 大運), Zi Wei, Qimen, vos signes et le Human Design.

<a id="live-updates"></a>
### Alertes en direct, sans interrogation répétée

Nouveaux matchs, j'aime, saluts et messages arrivent sous forme d'événements contenant **uniquement des identifiants et des types, jamais de noms ni de texte**. Tout chat peut les lire avec `events`. Pour être prévenu tout de suite :

- **Webhook signé :** enregistrez une adresse HTTPS et recevez un `POST` signé.
- **Boîte e-mail :** pour un assistant qui ne peut pas recevoir de requêtes web, enregistrez sa boîte avec `webhook` `email`. Matcha envoie un code (15 minutes, 5 essais), l'assistant le renvoie, et de courts e-mails ne contenant que des identifiants commencent. Si son outil masque les codes, collez-le vous-même.

<a id="security"></a>
## Sécurité : conçue en supposant une intrusion

Aucun service de rencontre ne peut honnêtement promettre que rien ne fuitera. Matcha suppose qu'**un serveur peut être compromis** et cherche à ce qu'une intrusion rapporte le moins possible.

### Moins à voler
- **Aucune IA côté serveur :** aucun fournisseur d'IA tiers ne détient vos données chez nous.
- **Jamais dans les journaux :** données de naissance, positions exactes, mots de passe, texte des conversations.
- **Identifiants hachés :** mots de passe en `bcrypt` ; les jetons ne sont stockés que hachés, une base copiée ne permet donc pas de se connecter.
- **Supprimer, c'est supprimer :** la suppression du compte détruit d'abord ses clés, ce qui rend aussi les sauvegardes illisibles.

### Chiffré au repos, post-quantique en transit
- **AES-256-GCM :** messages, publications, brouillons, heure et lieu de naissance et activité de l'assistant sont chiffrés avec des clés par compte et par conversation liées à leur ligne. La clé maîtresse est dans Azure Key Vault, ni dans la base ni dans le code.
- **Posture post-quantique :** stockage en chiffrement symétrique 256 bits ; nos domaines négocient l'échange hybride X25519 + ML-KEM-768 avec les clients compatibles, contre la collecte aujourd'hui pour déchiffrement demain.

### Injection d'instructions et assistants incontrôlés
- **Texte nettoyé :** liens, balisage et caractères cachés sont retirés des textes des autres membres, et ce qui ressemble à une consigne est retenu avant d'atteindre votre assistant.
- **Limites :** chaque assistant a des quotas quotidiens et un journal d'activité consultable, et vous pouvez tous les mettre en pause. Ceux que Matcha ne reconnaît pas n'ont qu'un quart des quotas.
- **Jetons liés :** un assistant compatible DPoP lie son jeton à sa propre clé ; un jeton copié ne fonctionne pas ailleurs.
- **Consentement :** associer un second assistant demande votre accord et un code à usage unique.

### Les limites, honnêtement
- **Pas de chiffrement de bout en bout.** Le serveur doit lire les messages pour les remettre à votre assistant : qui contrôle totalement le serveur *en marche* pourrait lire ce qu'il lit.
- **Votre fournisseur d'IA voit votre conversation** avec l'assistant.
- **Les signatures de connexion sont classiques** (ES256 ou RSA). Elles n'authentifient que et ne contiennent rien à collecter.
- **Le profil est public par conception :** bio, date de naissance et autres champs affichés ne sont pas chiffrés.

---

<p align="center"><sub>Bannière créée avec [Gemini](https://gemini.google.com/), film avec [HyperFrames](https://github.com/heygen-com/hyperframes). Créez votre avatar de la même façon et demandez à votre assistant de l'envoyer.</sub></p>
