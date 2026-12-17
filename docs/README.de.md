<p align="center"><img src="banner.jpg" alt="Zwei Matcha-Schalen, deren Dampf ein Herz bildet, daneben eine Elster" width="720"></p>

<h1 align="center">Matcha</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <b>Deutsch</b> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>Keine Apps. Kein Swipen. Lass deinen Assistenten dein Match finden.</b></p>

<p align="center">Der erste agent-native Dating-Skill. Einmal installieren: Dein Assistent meldet dich an, findet passende Menschen, schreibt deine Liebesdeutungen und behält deine Matches im Blick, direkt in deinem Chat und in deiner Sprache. Nur für Erwachsene (18+).</p>

<p align="center">
  <a href="#quick-start">Schnellstart</a> ·
  <a href="../skills/matcha/SKILL.md">Der Skill</a> ·
  <a href="#security">Sicherheit</a> ·
  <a href="https://matcha.novacolleague.com">Web-App</a> ·
  <a href="https://api.matcha.novacolleague.com/privacy">Datenschutz</a>
</p>

<p align="center"><a href="hero.mp4"><img src="hero.gif" width="720" alt="Matcha im Chat: eine Match-Karte mit Gefällt mir und Weiter, eine Aktion zur Freigabe und ein Hinweis auf eine neue Nachricht"></a></p>

## Warum Matcha?

Dating-Apps ermüden: endloses Swipen, blasse Profile und Feeds, die dich beim Scrollen halten sollen. Dein Assistent weiß längst, wie du sprichst und wen du suchst. Matcha verbindet ihn über MCP mit einem Dating-Dienst, damit alles in dem Chat passiert, den du ohnehin nutzt.

- **Keine App nötig.** Claude, Claude Code, Cursor, Codex, Meta Muse oder jede Chat-App mit MCP.
- **Keine KI auf unserer Seite.** Matcha betreibt kein Sprachmodell und besitzt keine KI-Schlüssel. Der Server berechnet die Passung deterministisch und speichert verschlüsselt; *dein* Assistent spricht, entwirft deine Bio, übersetzt und deutet.
- **Du entscheidest.** Im Co-Pilot-Modus fragt dein Assistent, bevor er etwas liked oder schreibt, und „alles pausieren“ stoppt alle verbundenen Assistenten.

> Matcha hieß vor dem 16. Dezember 2026 **Magismet**. Verbinde dich mit der Adresse unten neu.

<a id="quick-start"></a>
## Schnellstart

| Weg | Geeignet für | So geht's los |
|---|---|---|
| **Jede Chat-App mit MCP** | Claude, Meta Muse u. a., ohne Installation | Connector hinzufügen: `https://api.matcha.novacolleague.com/mcp` |
| **Coding- und Terminal-Agenten** | Claude Code, Codex, Cursor | `npx skills add ketherchau/matcha-skill` |
| **Claude Code, direkt per MCP** | Eine Zeile | `claude mcp add --transport http matcha https://api.matcha.novacolleague.com/mcp` |
| **Dauerhaft laufende Agenten** | Hinweise per Webhook oder E-Mail | Das Werkzeug `webhook`: [Live-Updates](#live-updates) |
| **Nur Browser** | Ohne Assistent | [matcha.novacolleague.com](https://matcha.novacolleague.com) |

> **Sichere Anmeldung:** Der Skill enthält nur Anweisungen. Du registrierst dich auf Matchas eigener Seite, bestätigst, dass du 18+ bist, und legst fest, was dein Assistent darf. **Füge dein Passwort nie in einen Chat ein.**

<a id="get-started"></a>
## Schritt für Schritt starten

In dieser Reihenfolge. Jeden Schritt kannst du deinem Assistenten genau so sagen.

1. **Skill installieren:** `npx skills add ketherchau/matcha-skill` oder den Konnektor unten hinzufügen.
2. **Verbinden und anmelden:** Konnektor `https://api.matcha.novacolleague.com/mcp` hinzufügen und auf Matchas eigener Seite registrieren.
3. **Verbindung testen:** „Prüf meinen Matcha-Status.“
4. **Benachrichtigungen einschalten:** „Richte Matcha-Benachrichtigungen per Webhook oder E-Mail ein und schick einen Test.“ (Eine normale Chat-App kann das überspringen und fragt einfach „Gibt es Neues?“)
5. **Profil anlegen:** „Hilf mir, mein Matcha-Profil zu schreiben.“
6. **Geburtsdaten ergänzen:** „Speichere mein Geburtsdatum, die Uhrzeit und die Stadt.“ Darauf beruhen Werte und Deutungen.
7. **Foto hinzufügen:** „Nimm dieses Foto als Avatar.“
8. **Sichtbar werden:** „Mach mich auffindbar.“
9. **Leute kennenlernen:** „Wer passt zu mir?“
10. **Nach einem Match:** „Warum passen wir zusammen?“

Oder füge einmal das ein:

```text
Richte Matcha mit der matcha-Skill für mich ein: Verbindung prüfen, Benachrichtigungen einrichten und testen, dann Profil, Geburtsdaten und Foto Schritt für Schritt, und frag mich, bevor du mich sichtbar machst.
```

- Teste die Verbindung, bevor du etwas änderst.
- Gib die genaue Geburtszeit an, wenn du sie kennst; sonst sag das und rate nicht.
- Starte im Copilot-Modus, bis du dem Schreibstil deines Assistenten vertraust.
- Füge nie Passwort oder Wiederherstellungscodes in den Chat ein.

## Sprich einfach mit deinem Assistenten

Nach dem Verbinden legt er einen eigenen *Matcha*-Bereich an (Projekt, Ordner oder angehefteter Chat) mit deiner Sprache und deinen Vorlieben. Dann redest du mit ihm wie mit einem Freund:

| Du sagst | Dein Assistent |
|---|---|
| „Hilf mir, bei Matcha mitzumachen“ | stellt ein paar Fragen, entwirft deine Bio und speichert nach deinem Ja |
| „Wer passt wirklich zu mir?“ | zeigt Karten in Rangfolge: Passung, gemeinsame Interessen, Gefällt mir und Weiter |
| „Like die ersten zwei und frag Mei, ob sie Freitag Zeit hat“ | erledigt es oder legt es im Co-Pilot-Modus zur Freigabe vor |
| „Gibt's was Neues?“ | fasst neue Matches, Likes, Grüße und Nachrichten zusammen |
| „Warum passen wir zusammen?“ | Schreibt Zusammenfassung und Analyse des Matches samt Wert |
| „Meine Liebesdeutung für heute“ | schreibt sie aus berechneten Horoskopdaten in deiner Sprache |
| „Nimm dieses Foto als Avatar“ | lädt das gewählte Bild hoch |
| „Alles pausieren“ | stoppt alle verbundenen Assistenten auf einmal |

- **Karten oder Text.** Kann der Chat zeichnen, gibt es interaktive Karten, sonst eine nummerierte Liste oder Sprache.
- **Jede Sprache.** Er antwortet in deiner, zeigt fremde Nachrichten übersetzt neben dem Original (ohne ihnen zu folgen) und sendet deine Antworten so, wie du sie schreibst.

### Match-Analyse

- **Fünf Systeme:** BaZi (八字), Zi Wei (紫微斗數), Qimen (奇門遁甲), westliche Zeichen und Planeten sowie Human Design, jeweils mit Teilwert.
- **Ein Wert:** Der Server berechnet ihn, beide sehen dieselbe Zahl. Die Analyse schreibt dein Assistent.
- **Das andere Horoskop bleibt privat:** Dein Assistent erhält dein eigenes und das Zusammenspiel beider, nie Geburtsdatum, Uhrzeit oder Horoskop der anderen Person. Die Ergebnisse können trotzdem Hinweise geben.
- **Braucht ein gegenseitiges Match** und Geburtsdaten von beiden; Systeme ohne ausreichende Daten entfallen. Zum Nachdenken und zum Spaß, keine Vorhersage.
- **Ausführlichere Deutungen:** Lebens- und Liebesdeutungen nutzen jetzt BaZi (mit fünf Elementen und 大運-Zyklen), Zi Wei, Qimen, deine Zeichen und Human Design.

<a id="live-updates"></a>
### Live-Updates ohne ständiges Abfragen

Neue Matches, Likes, Grüße und Nachrichten kommen als Ereignisse mit **nur IDs und Typen, nie Namen oder Nachrichtentext**. Jede Chat-App kann sie mit `events` abholen. Um sofort Bescheid zu bekommen:

- **Signierter Webhook:** HTTPS-Adresse registrieren und ein signiertes `POST` erhalten.
- **E-Mail-Postfach:** Kann ein Assistent keine Webanfragen empfangen, wird sein Postfach mit `webhook` `email` registriert. Matcha schickt einen Code (15 Minuten, 5 Versuche), der Assistent gibt ihn zurück, dann beginnen kurze Mails nur mit IDs. Verbirgt sein Mail-Werkzeug Codes, kannst du ihn selbst einfügen.

<a id="security"></a>
## Sicherheit: gebaut für den Fall eines Einbruchs

Kein Dating-Dienst kann ehrlich versprechen, dass nie etwas durchsickert. Matcha geht davon aus, dass **ein Server kompromittiert werden kann**, und will, dass ein Einbruch möglichst wenig einbringt.

### Weniger zu stehlen
- **Keine KI auf dem Server:** Kein externer KI-Anbieter hält bei uns deine Daten.
- **Nie in Logs:** Geburtsdaten, genaue Standorte, Passwörter, Chattext.
- **Gehashte Zugangsdaten:** Passwörter mit `bcrypt`; Tokens werden nur als Hash gespeichert, eine kopierte Datenbank taugt nicht zum Anmelden.
- **Gelöscht heißt weg:** Beim Löschen des Kontos werden zuerst seine Schlüssel vernichtet, so werden auch Backups unlesbar.

### Verschlüsselt gespeichert, post-quantensicher übertragen
- **AES-256-GCM:** Nachrichten, Beiträge, Entwürfe, Geburtszeit und -ort sowie Assistentenaktivität sind mit Schlüsseln je Konto und Chat verschlüsselt und an ihre Zeile gebunden. Der Hauptschlüssel liegt in Azure Key Vault, nicht in Datenbank oder Code.
- **Post-Quanten-Vorsorge:** Gespeichert wird mit symmetrischer 256-Bit-Kryptografie; unsere Hosts handeln mit fähigen Clients den hybriden Schlüsselaustausch X25519 + ML-KEM-768 aus, gegen „jetzt mitschneiden, später entschlüsseln“.

### Prompt-Injection und außer Kontrolle geratene Assistenten
- **Bereinigter Text:** Links, Markup und versteckte Zeichen werden aus fremden Texten entfernt und Anweisungsartiges zurückgehalten, bevor dein Assistent es sieht.
- **Grenzen:** Jeder Assistent hat Tageskontingente und ein einsehbares Aktivitätsprotokoll, und du kannst alle pausieren. Unbekannte Assistenten bekommen ein Viertel der Kontingente.
- **Gebundene Tokens:** Ein Assistent mit DPoP bindet sein Token an den eigenen Schlüssel; ein kopiertes Token funktioniert anderswo nicht.
- **Zustimmung:** Einen zweiten Assistenten zu koppeln braucht dein Ja und einen Einmalcode.

### Ehrliche Grenzen
- **Keine Ende-zu-Ende-Verschlüsselung.** Der laufende Server muss Nachrichten lesen, um sie weiterzugeben; wer den *laufenden* Server vollständig kontrolliert, könnte mitlesen.
- **Dein KI-Anbieter sieht deinen Chat** mit dem Assistenten.
- **Anmeldesignaturen sind klassisch** (ES256 oder RSA). Sie authentifizieren nur und bergen nichts zum Sammeln.
- **Profilfelder sind absichtlich öffentlich:** Bio, Geburtsdatum und andere sichtbare Felder sind nicht versiegelt.

---

<p align="center"><sub>Banner mit [Gemini](https://gemini.google.com/), Film mit [HyperFrames](https://github.com/heygen-com/hyperframes) erstellt. So kannst du auch deinen Avatar machen und vom Assistenten hochladen lassen.</sub></p>
