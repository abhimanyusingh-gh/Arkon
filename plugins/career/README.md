# Career

Career helps an agent run a careful job search that you control. It scores roles against the preferences you state, checks each posting on the employer's own page, keeps one tracker so nothing is applied for twice, prefills application forms and stops before submit, and drafts outreach notes and posts for you to approve and send. It grants no permission to submit, send, connect or post. It works on its own, without craft.

## Install

```
/plugin marketplace add abhimanyusingh-gh/Arkon
/plugin install career@Arkon
```

## Use

Ask Claude to "use career" on a job-search task, or type `/career`. On the first step it asks once for your preferences, your per-country rules and the facts it may claim, and keeps them where you approve.

Each role comes back as one short block: its status, what was filled, what only you can answer, any flags and the next step.

## What it will not do

- Submit an application without a named go-ahead for that application.
- Tick right-to-work, attestation or bot-check boxes for you.
- Claim a skill, number or experience you have not confirmed.
- Send a note, message or connection request you have not approved.

Provenance and limits are in the repository's [docs/EVIDENCE.md](../../docs/EVIDENCE.md#career-plugin-010).
