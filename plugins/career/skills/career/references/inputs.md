# Inputs

These three records are the only source for filters and answers. The user owns them.

## CAREER-PREFS — one profile, hard filters apart from wishes

- When: before the first search, and whenever the user changes a preference.
- Do: record hard filters (levels, role families, locations and work setup, language levels, salary floor per country, excluded employers such as former employers, notice period) separately from weighted wishes (domain, stack, team size, hands-on share). A hard filter drops a role with a stated reason; a wish only changes the score. Leave a field blank until the user fills it, and say which blank fields will block applications.
- Why: the same questions come up on every form; re-asking wastes the user's time, and guessing produces wrong answers.

```text
PROFILE <date confirmed>
  Levels / families   ...
  Locations / setup   ...
  Languages           language: level
  Salary floor        Country A: ... | Country B: ...
  Exclude             employers ... ; reasons ...
  Notice / start      ...
  Wishes (weight)     domain (3), stack (2), hands-on share (2)
```

## CAREER-COUNTRY — one row per country, from the user

- When: before applying in any country, and before answering any eligibility, sponsorship, relocation or salary question.
- Do: keep one row per country in the user's own wording: right to work now (yes, no, pending), sponsorship needed (yes or no), permit route note, salary expectation for that country, language level, relocation stance. Map form answers from the row only. "Right to work without restriction" is Yes only when the row says yes now. A numeric salary field takes the row's figure; if the row has none, ask, and do not pick a point in the posted range without saying so. A new country starts with an empty row, so ask.
- Why: eligibility rules differ by country, a wrong answer cannot be unsent, and permit rules change. The user, not the agent, is the source.
- Mismatch: when a form's options do not fit the row, apply `CAREER-ELIGIBILITY`.

```text
COUNTRY  Country A   <date confirmed>
  Right to work now    yes | no | pending (user's words)
  Sponsorship needed   yes | no
  Permit note          free text from the user, used in notes
  Salary expectation   the user's stated range
  Language level       ...
  Relocation           yes | no | remote only
```

## CAREER-FACTS — a dated ledger of what may be claimed

- When: whenever the user confirms, corrects or limits a fact about their experience.
- Do: record each fact with the date, the user's words, what it supports and what it does not. A newer correction replaces the older entry; mark the old one superseded rather than keeping both live. Before claiming a named tool, skill, metric or experience on a form, find it here or ask (`CAREER-CLAIM`). Keep the ledger with the profile, in the place the user approved.
- Why: a form question asked twice should get the same truthful answer, and a correction must reach every later application.

```text
FACT <date> (supersedes <date> | new)
  User said     "..."
  Supports      which questions it may answer
  Not claimed   depth or scope the user has not confirmed
```
