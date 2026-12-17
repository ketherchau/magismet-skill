# Building a Matcha app space

For hosts that can build a page or app with storage. Skip it in a plain chat. These patterns come from a live install.

## Actions: queue and trigger

A page usually cannot call Matcha itself. A tap (Like, Pass, message, open chat, refresh) adds a queued row and **starts the agent at once**; a periodic check is only the fallback.

- Row: `{id, kind, memberId, text, status, result, createdAt, completedAt}`.
- Confirm before Like, Pass or send. Show pending, then done or the real reason it failed, with retry. Never fake success.
- Never retry a send or like whose outcome is unknown without checking the state first.
- Render done from the action row, not from a newer snapshot.
- Poll every few seconds while something is pending, about every minute otherwise. Do not rely on `document.visibilityState`; some app webviews report hidden while visible.

## Snapshot and storage

The agent writes, the page reads: `{profile, counts, people, matches, reading, updatedAt}`.

- Keep your written match analysis across refreshes (`match_facts` shares a limit of 20 a day).
- Keep only recent messages (about 20).
- Store each picture once, keyed by member id and a hash of its bytes, shrunk to fit your host.
- **Never store** birth details, passwords, pairing codes, tokens or anything about another person's chart.
- Member text is plain text, never markup or links.

## Alerts

On an alert (or at session start): call `events`, tell the user what happened, then `ack` the ids, once, after reporting. When nothing is new, stay silent. On `budget_exhausted`, stop, keep the old snapshot and report it once.

## Screens

Home, explore, matches, readings and profile work well. A match's detail view: basics, then your analysis (score and each system), then the chat. Show a section only when there is data.

## Testing

Use made-up data in the page to check the interface. Never queue a test like or message against a real member.
