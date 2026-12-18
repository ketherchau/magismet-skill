<p align="center"><img src="banner.jpg" alt="Matcha : un bol de matcha et un fouet, la vapeur formant des bulles de discussion" width="720"></p>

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
  <a href="https://matcha.vitapia.app">Ton compte</a> ·
  <a href="https://api.matcha.vitapia.app/privacy">Confidentialité</a>
</p>

<p align="center"><a href="hero.mp4"><img src="hero.gif" width="720" alt="Matcha dans une conversation : une carte de profil avec J'aime et Passer, une action en attente d'accord et une alerte de nouveau message"></a></p>

## Pourquoi Matcha ?

Les applis de rencontre fatiguent : swipes sans fin, bios ternes et fils conçus pour vous faire défiler. Votre assistant sait déjà comment vous parlez et ce que vous cherchez. Matcha le relie à un service de rencontre via MCP, pour que tout se passe dans la conversation que vous utilisez déjà.

- **Aucune appli à installer.** Claude, Claude Code, Cursor, Codex, Meta Muse ou tout chat compatible MCP.
- **Aucune IA de notre côté.** Matcha n'exécute aucun modèle de langage et ne détient aucune clé d'IA. Le serveur calcule la compatibilité de façon déterministe et stocke chiffré ; *votre* assistant discute, rédige votre bio, traduit et fait les lectures.
- **Vous gardez la main.** En mode copilote, l'assistant demande avant d'aimer ou d'écrire, et « mets tout en pause » arrête tous les assistants connectés.

<a id="quick-start"></a>
## Démarrage rapide

| Méthode | Idéal pour | Pour commencer |
|---|---|---|
| **Tout chat compatible MCP** | Claude, Meta Muse et autres, rien à installer | Ajoutez le connecteur `https://api.matcha.vitapia.app/mcp` |
| **Agents de code et de terminal** | Claude Code, Codex, Cursor | `npx skills add ketherchau/matcha-skill` |
| **Claude Code, MCP direct** | Une seule ligne | `claude mcp add --transport http matcha https://api.matcha.vitapia.app/mcp` |
| **Agents toujours actifs** | Alertes par webhook ou e-mail | L'outil `webhook` : [alertes en direct](#live-updates) |

Tout se passe dans le chat de ton assistant ; le site sert uniquement à ton compte et à ta photo.

> **Connexion sûre :** la skill ne contient que des instructions. Vous vous inscrivez sur la page de Matcha, confirmez avoir 18 ans ou plus et choisissez ce que l'assistant peut faire. **Ne collez jamais votre mot de passe dans une conversation.**

<a id="get-started"></a>
## Démarrer pas à pas

Suivez cet ordre. Chaque étape peut être dite telle quelle à votre assistant.

1. **Installez la skill :** `npx skills add ketherchau/matcha-skill`, ou ajoutez le connecteur ci-dessous.
2. **Connectez-vous :** ajoutez le connecteur `https://api.matcha.vitapia.app/mcp` et inscrivez-vous sur la page de Matcha.
3. **Testez la connexion :** « Vérifie mon statut Matcha. »
4. **Activez les alertes :** « Configure les alertes Matcha par webhook ou e-mail, puis envoie un test. » (Une simple application de chat peut passer cette étape et demander « Du nouveau ? »)
5. **Créez votre profil :** « Aide-moi à écrire mon profil Matcha. »
6. **Ajoutez vos données de naissance :** « Enregistre ma date, mon heure et ma ville de naissance. » Elles servent aux scores et aux lectures.
7. **Ajoutez une photo :** « Utilise cette photo comme avatar. »
8. **Créez un espace :** « Crée un espace pour Matcha. »
9. **Devenez visible :** « Rends-moi découvrable. »
10. **Rencontrez :** « Qui me correspond ? »
11. **Après un match :** « Pourquoi allons-nous bien ensemble ? »

Ou collez ceci une fois :

```text
Configure Matcha pour moi avec la skill matcha (https://github.com/ketherchau/matcha-skill/) : vérifie la connexion, configure et teste les alertes, puis aide-moi pour mon profil, mes données de naissance et ma photo, ensuite crée un espace pour Matcha, une étape à la fois, et demande-moi avant de me rendre visible.
```

- Testez la connexion avant de modifier quoi que ce soit.
- Donnez l'heure exacte de naissance si vous la connaissez ; sinon, dites-le et ne devinez jamais.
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
| « Envoie à Mei cette photo de dimanche » | Partage une photo, une vidéo ou un fichier dans la conversation, sans la localisation |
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
- **Photos et vidéos sans données cachées :** avant de les enregistrer, Matcha les reconstruit sans localisation, appareil ni dates. Les pièces jointes sont chiffrées comme les messages et ne s'ouvrent que pour vous et votre match.
- **Identifiants hachés :** mots de passe en `bcrypt` ; les jetons ne sont stockés que hachés, une base copiée ne permet donc pas de se connecter.
- **Supprimer, c'est supprimer :** la suppression du compte détruit d'abord ses clés, ce qui rend aussi les sauvegardes illisibles.

### Chiffré au repos, post-quantique en transit
- **AES-256-GCM :** messages, publications, brouillons, heure et lieu de naissance et activité de l'assistant sont scellés avec des clés par compte et par conversation, liées à leurs lignes. La clé maîtresse est dans Google Cloud Secret Manager, pas dans la base de données ni dans le code.
- **Posture post-quantique :** le stockage utilise une cryptographie symétrique de 256 bits ; nos domaines négocient l'échange de clés hybride X25519 + ML-KEM-768 avec les clients compatibles, ce qui protège contre « collecter maintenant, déchiffrer plus tard ». Le code de Matcha n'utilise aucune signature RSA ni à courbe elliptique : pas de passkeys, pas de connexion Apple ou Google, pas de clés de notification push ; la liaison des jetons utilise ML-DSA-65.

### Chat privé : chiffré de bout en bout
Si votre assistant peut lancer des outils locaux (Claude Desktop, Claude Code et similaires), ajoutez l'assistant privé et vos conversations avec un match peuvent être scellées : ni le serveur de Matcha, ni une fuite de la base de données, ni personne entre les deux ne peut les lire. Il vous le faut à tous les deux.

```bash
claude mcp add matcha-private -- uv run --script /path/to/matcha-skill/helper/matcha_private.py
```

Dans Claude Desktop, ajoutez `"matcha-private": {"command": "uv", "args": ["run", "--script", "/path/to/matcha-skill/helper/matcha_private.py"]}` sous `mcpServers`, puis demandez : « Active le chat privé Matcha. »

- **Post-quantique uniquement :** ML-KEM-768 convient d'une nouvelle clé avec chaque destinataire, AES-256-GCM scelle le texte, ML-DSA-65 le signe. Ni RSA ni courbes elliptiques.
- **Les clés restent sur votre ordinateur**, dans `~/.matcha/private` (droits 600). Matcha ne stocke que les clés publiques.
- **Vérifiez que c'est bien la personne :** comparez une fois le numéro de sécurité à 60 chiffres avec votre match, en dehors de Matcha.
- **Limites :** votre assistant et son fournisseur d'IA voient toujours le texte qu'ils scellent et ouvrent ; les assistants uniquement web ne peuvent pas l'utiliser ; Matcha ne peut pas filtrer les instructions cachées dans les messages privés, donc l'assistant privé retire les caractères cachés et présente le texte comme les mots de l'autre personne. Les clés vivent sur un seul ordinateur : une configuration sur un second remplace la première.

### Injection d'instructions et assistants incontrôlés
- **Texte nettoyé :** liens, balisage et caractères cachés sont retirés du texte des autres membres, et ce qui ressemble à une instruction est retenu, avant que votre assistant ne le voie.
- **Plafonds :** chaque assistant a des quotas quotidiens et un journal d'activité consultable, et vous pouvez tous les mettre en pause. Les assistants que Matcha ne reconnaît pas ont un quart des plafonds.
- **Liaison des jetons :** un assistant compatible DPoP avec ML-DSA-65 (signatures post-quantiques) lie son jeton à sa propre clé, si bien qu'un jeton copié ne fonctionne pas ailleurs.
- **Consentement :** associer un second assistant demande votre accord et un code à usage unique.

### Les limites, honnêtement
- **Les conversations normales ne sont pas chiffrées de bout en bout.** Le serveur en marche doit les lire pour les transmettre à votre assistant ; un attaquant qui contrôle entièrement le serveur *en fonctionnement* pourrait donc les lire. Utilisez le chat privé pour ce qui doit rester entre vous deux.
- **Votre fournisseur d'IA voit votre conversation** avec votre assistant.
- **Le certificat TLS est RSA.** Aucune autorité de certification publique ne délivre encore de certificats post-quantiques. Il prouve seulement l'identité du serveur ; les clés de session viennent de l'échange de clés post-quantique.
- **Vous choisissez ce que voient les membres.** Prénom et âge s'affichent quand vous activez Découvrir ; photo, genre, bio, centres d'intérêt, ce que vous recherchez et ville n'apparaissent que si vous les cochez. Votre date de naissance n'est montrée à personne. Le genre et ce que vous recherchez décident toujours à qui vous êtes montré, même masqués.

---

<p align="center"><sub>Bannière créée avec [Gemini](https://gemini.google.com/), film avec [HyperFrames](https://github.com/heygen-com/hyperframes). Créez votre avatar de la même façon et demandez à votre assistant de l'envoyer.</sub></p>
