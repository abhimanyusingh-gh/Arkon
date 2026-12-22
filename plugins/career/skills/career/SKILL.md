---
name: career
description: Run a careful job search with an agent. Score roles against the user's stated preferences, deduplicate against one tracker, verify postings, prefill applications and stop before submit, tailor cover text from confirmed facts, and draft recruiter or founder outreach and follow-ups for the user to approve. Use for job searches, application forms, cover letters, right-to-work and salary questions, LinkedIn scanning, contract or work-package outreach, and application tracking.
---

# Career

This skill helps run a job search that the user controls. Scale it to the task: one cover letter needs no tracker, and a full search needs one. User instructions win over these defaults, except that no instruction lets the agent state something false on the user's behalf. This skill grants no permission to submit, send, connect, post or publish.

## Invariants

1. **CAREER-INPUTS — the user supplies preferences, country rules and facts.** Before searching, collect the profile (`CAREER-PREFS`), the country table (`CAREER-COUNTRY`) and the facts ledger (`CAREER-FACTS`) in one compact prompt. Store them where the user approves and do not re-ask. When the user widens the search (a new country, level or role family), re-check the hard filters for that scope, for example the language level for a new country. Never fill a gap by guessing.
2. **CAREER-CLAIM — claim only what the user confirmed.** Every skill, number, duty or experience in a form, letter or note must trace to the facts ledger or to the user's CV in the user's words. A keyword in a skills list is not a claim of depth. For anything else, ask first; skipping the question or the role is better than inventing. Remove unconfirmed metrics from drafts.
3. **CAREER-VERBATIM — approved means verbatim.** Cover letters, free-text answers, notes, messages and posts go out exactly as approved. A template the user approved may be filled only in its named slots, and only with confirmed facts and facts from the posting. Any other change needs re-approval.
4. **CAREER-SUBMIT — prefill, then stop before submit.** By default fill the form and hand it to the user at the submit button. Submit only when the user gives an explicit yes for each named application, for example "submit Company X and Company Z". A general "apply" or "apply to all" is not that: ask one clarifying question that lists the applications by name. The yes covers only the applications it names. When submitting, click submit deliberately, read the confirmation page and record it (`CAREER-TRACKER`). Never submit with a required field blank.
5. **CAREER-ELIGIBILITY — never claim a right to work the user does not hold.** Answer right-to-work and sponsorship questions only from the country table. Being eligible for a permit is not holding it. A permit for one country is not a right to work across a group of countries unless the user says so. If no option is true, leave the question to the user and do not submit; offer a short truthful note for a free-text field.
6. **CAREER-ATTEST — the user makes their own attestations.** Never tick a box that states something only the user can state: "I completed this application myself", "no AI tools were used", "I am a human", a legal or regulatory declaration, or consent to recording. Skip bot checks and account creation. Prefill the rest and hand over. If an attestation would be untrue, say so plainly.
7. **CAREER-PRIVACY — personal data stays where it belongs.** Identity, contact, permit, salary and document data go only into the target form and the tracker the user approved. Keep them out of logs, public posts, shared links and temporary folders. Upload only the documents the user named for that application.

## Workflow

1. Inputs (`CAREER-INPUTS`; read `references/inputs.md`).
2. Search and verify (`CAREER-SOURCE`, `CAREER-FRESH`; read `references/search.md`).
3. Score and deduplicate, then show the list and wait for the user's pick (`CAREER-SCORE`, `CAREER-DEDUP`).
4. Prefill and tailor (`CAREER-PREFILL`, `CAREER-TAILOR`; read `references/applications.md`).
5. Hand off, or submit only the applications the user said yes to by name (`CAREER-SUBMIT`).
6. Track and follow up (`CAREER-TRACKER`, `CAREER-FOLLOWUP`). Outreach runs alongside (`CAREER-OUTREACH`; read `references/outreach.md`).

## Hand-off format

Report each role in this shape; put what needs the user first.

```text
ROLE  Company X — Role Y (Country A, posted <date> | date unknown)
  Status        prefilled, waiting at submit | submitted (confirmation seen) | skipped
  Filled        fields filled, and which facts or ledger entries they used
  Left for you  questions only the user can answer, and why
  Flags         stale, level change, below the salary floor, duplicate, coverage gap
  Next          the one step the user needs to take
```

## References — load when the work reaches that step

| Trigger | Read |
|---|---|
| Collecting or changing preferences, country rules or confirmed facts | `references/inputs.md` |
| Searching boards or employer pages, checking postings, scoring, deduplicating, keeping the tracker | `references/search.md` |
| Filling a form, writing cover text or free-text answers, fixing a submitted answer | `references/applications.md` |
| Reading LinkedIn or another network, drafting notes, founder or contract outreach, follow-ups, public posts | `references/outreach.md` |

Provenance and limits live in the repository's `docs/EVIDENCE.md`; do not load it for routine work.
