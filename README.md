# AI Ready Hub Agent Approval Checklist

**Before an AI agent touches your customers, give it gates.**

A free, original, dependency-free tool for small teams. Name one repeatable job and a risk level; it prints a plain-language checklist covering a clear job, least access, human approval, a readable log, and stop rules — plus extra gates as risk rises.

> Not replaced. Augmented. The agent drafts and does the repeatable work. A person keeps judgment and approval.

## Run it

Requires Python 3.9+. No installs, no network calls, no data leaves your machine.

```bash
python3 checklist.py --job "lead follow-up drafts" --risk medium --owner "Office manager"
```

Risk levels:

| Level | Use when | Extra gates |
| --- | --- | --- |
| `low` | Internal drafts nobody outside sees | Spot checks |
| `medium` | Customer-facing drafts a person sends | Draft-first, escalation path |
| `high` | Money, deletions, or hard-to-undo actions | Approval every time, rollback plan, kill switch |

Save the output as your launch record:

```bash
python3 checklist.py --job "review reply drafts" --risk medium > checklist.md
```

See [`examples/lead-follow-up.md`](examples/lead-follow-up.md) for sample output.

## The five gates

1. **Clear job** — one repeatable job, named inputs, a definition of done.
2. **Least access** — only the records and tools this job needs.
3. **Human approval** — a named person approves anything sent, spent, deleted, or hard to undo.
4. **Readable log** — what the agent read, drafted, and changed, in plain language.
5. **Stop rules** — when the agent pauses and hands work back.

## Tests

```bash
python3 -m unittest discover -s tests
```

## Want help applying this?

AI Ready Hub helps small teams make a way out of no way using AI — practical tools, human judgment, honest guidance.

**Start with a free AI readiness assessment:** <https://aireadyhub.tech/>

## License and limits

MIT — see [`LICENSE`](LICENSE). Practical guidance only; not legal, security, or compliance advice, and no outcome is guaranteed. Review your own obligations before launch.
