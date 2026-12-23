#!/usr/bin/env python3
"""Generate a human-approval checklist for one small-business AI agent job.

Original tool by AI Ready Hub. No network calls, no dependencies.
"""
import argparse

BASE_GATES = [
    ("Clear job", "Write the one repeatable job, its inputs, and what done looks like."),
    ("Least access", "Give the agent only the records and tools this job needs."),
    ("Human approval", "A named person approves anything sent, spent, deleted, or hard to undo."),
    ("Readable log", "Keep a plain-language record of what the agent read, drafted, and changed."),
    ("Stop rules", "Name when the agent must pause and hand the work back to a person."),
]
RISK_GATES = {
    "low": [("Spot check", "Review a sample of outputs before widening use.")],
    "medium": [
        ("Draft first", "The agent drafts; a person sends or publishes."),
        ("Escalation path", "Name who receives uncertain or sensitive cases."),
    ],
    "high": [
        ("Approval every time", "No external action runs without explicit human approval."),
        ("Rollback plan", "Write how to undo the action and who owns recovery."),
        ("Kill switch", "Confirm how to pause the agent immediately."),
    ],
}

def build(job: str, risk: str, owner: str) -> str:
    lines = [
        f"# Agent approval checklist: {job}",
        "",
        f"- Risk level: **{risk}**",
        f"- Human owner: **{owner}**",
        "",
        "## Gates before launch",
        "",
    ]
    for title, detail in BASE_GATES + RISK_GATES[risk]:
        lines.append(f"- [ ] **{title}** — {detail}")
    lines += [
        "",
        "## First-week review",
        "",
        "- [ ] Count completed jobs, corrections, escalations, and time saved.",
        "- [ ] Keep, narrow, or stop the agent based on evidence — not excitement.",
        "",
        "---",
        "Free tool from [AI Ready Hub](https://aireadyhub.tech/). "
        "Start with a free AI readiness assessment there. "
        "This checklist is practical guidance, not legal or compliance advice.",
        "",
    ]
    return "\n".join(lines)

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", required=True, help="The one repeatable job, e.g. 'lead follow-up drafts'")
    parser.add_argument("--risk", choices=sorted(RISK_GATES), default="medium")
    parser.add_argument("--owner", default="Named human owner")
    args = parser.parse_args()
    print(build(args.job, args.risk, args.owner))

if __name__ == "__main__":
    main()
