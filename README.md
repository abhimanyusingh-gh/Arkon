# Arkon

Arkon publishes `craft`, a skill for [Claude Code](https://claude.com/claude-code): engineering guidance for building, changing and reviewing production applications. It defines acceptance criteria, designs boundaries, implements complete slices, reviews behavior, verifies the real application and prepares a recoverable release, on any stack. Each rule is traced to review evidence or labelled as judgment. The skill was built for and is tested in Claude Code. The engineering principles do not depend on Claude Code, but they have not been tested anywhere else. The project-binding discovery script also runs on its own and works with any IDE. The same marketplace also publishes career, a separate plugin for a careful, user-approved job search; see [Career](#career-separate-plugin).

## Install

```
/plugin marketplace add abhimanyusingh-gh/Arkon
/plugin install craft@Arkon
```

Then ask Claude to "use craft" on a task, or type `/craft`. Other install options are in [Getting started](docs/01-GETTING_STARTED.md#install).

### Updates

Auto-update is off by default for third-party marketplaces. To turn it on, run `/plugin`, open Marketplaces, choose Arkon and enable auto-update. To update now, run `claude plugin update craft@Arkon`, then `/reload-plugins`.

craft also loads itself at the start of each session. Set `CRAFT_AUTOLOAD=0` to turn that off.

For teams, this managed settings snippet installs craft and keeps it updated on every machine:

```json
{
  "extraKnownMarketplaces": {
    "Arkon": { "source": { "source": "github", "repo": "abhimanyusingh-gh/Arkon" }, "autoUpdate": true }
  },
  "enabledPlugins": { "craft@Arkon": true }
}
```

## Platform support

- **Claude Code:** the only tested platform.
- **GitHub Copilot and Cursor:** not extensively tested. No recorded run exists for either.
- **Other assistants:** untested.
- The engineering principles do not depend on Claude Code, but that has not been tested.
- Draft adapters for AGENTS.md-style hosts, Cursor and GitHub Copilot are in [`adapters/`](adapters/README.md). They are EXPERIMENTAL and unverified. A Claude Code adapter snippet is also provided there.
- Compatibility is claimed only after a test is recorded in [Evidence](docs/EVIDENCE.md#platform-coverage).

## Documentation

- [Getting started](docs/01-GETTING_STARTED.md): install, use, adapt to a project, and what's new in 1.3.0
- [Examples](docs/02-EXAMPLES.md): anonymized production excerpts and the TRIFECTA-BOUNDARY threat model
- [Methodology](docs/03-METHODOLOGY.md): how the evidence was collected and counted, and its limits
- [Reference guide](docs/04-REFERENCE_GUIDE.md): all references, when each loads, and the helper scripts
- [Architecture](docs/ARCHITECTURE.md): repository layout, how the skill loads, validation and release
- [Evidence](docs/EVIDENCE.md): findings, counts, counterexamples and caveats behind the rules
- [Evaluation](docs/evaluation.md): the behavioral evaluation protocol
- [Contributing](CONTRIBUTING.md): gates and conventions for changes
- [Publishing checklist](docs/PUBLISHING.md): maintainer steps for releases and announcements

## Key features

- **Progressive references.** 23 boundary guides load only when a task reaches that boundary, and 6 stack profiles load when the repository's signals match. They cover security, tenancy, async jobs, LLM calls, performance, testing, verification and review.
- **An evidence card.** Substantial work reports acceptance, scope, safety, gates and anything not run. "All tests pass" is not evidence.
- **Security for AI-assisted work.** The guides cover the private-data, untrusted-content and outbound-effect trifecta, prompt injection, and an OWASP coverage map.
- **Mechanical checks.** Bundled scripts flag deleted tests, added skips and empty catch blocks, and discover a project's bindings with a confidence level per field.
- **Recorded provenance.** Every rule's source and limits are documented. The skill does not claim a measured defect reduction.

## Partner mode (optional)

Partner mode is an optional working style in which the agent and the user act as partners. It is not a softer mode: the agent holds the user's input to the same standard as its own work. When a request, data or decision is wrong, the agent resists firmly with evidence and raises it again only if new evidence appears or the risk grows. If the user still decides otherwise within scope, the agent follows the decision openly and records the disagreement. It never quietly complies with something it knows is wrong, and never weakens a gate, test or claim to please. The agent also gives short status checkpoints, records misses by either side in a ledger kept where the user approves, folds each lesson into a rule (tightening an existing one where possible), and answers "did this follow the rules?" with an honest self-audit on request. Partner mode is off by default. Turn it on by saying "partner mode" or by setting it in the user or project instruction file; turn it off by saying "partner mode off". The mode adds duties, never overrides craft's invariants and grants no permissions. A user can adjust its process duties (checkpoints, ledger format, voice), never craft's invariants or its honesty duties. Details: [partner.md](skills/craft/references/partner.md).

## Career (separate plugin)

Career helps an agent run a job search that you control. It scores roles against your stated preferences, checks each posting on the employer's own page, prefills applications and stops before submit, and drafts outreach for you to approve. It is independent of craft and has its own version.

```
/plugin marketplace add abhimanyusingh-gh/Arkon
/plugin install career@Arkon
```

It never:

- submits an application without your explicit yes for that application;
- ticks right-to-work or attestation boxes;
- claims a skill you have not confirmed;
- sends a note you have not approved.

Details: [plugins/career/README.md](plugins/career/README.md).

## License

MIT
