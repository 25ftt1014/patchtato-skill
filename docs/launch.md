# Patchtato launch kit

Prepared 27 November 2026. The owner authorized sharing through GitHub and skill
directories, Reddit/developer communities, LinkedIn and X. This file contains
ready-to-use copy; a draft is not evidence of publication or acceptance.

[Delivery status](launch-results.md): LinkedIn is published, the directory PR is
submitted, and GitHub feedback is pinned. X and Reddit require signed-in accounts.

## Positioning

Patchtato helps coding-agent users make scoped changes and ask for evidence of
the behavior that matters. The campaign angle is **a goofy potato demanding
serious verification**. Attribution: an open-source project by Rancang.
Primary tagline: **Write less. Verify more.**

Audience: developers using Claude Code, Codex, Cursor and other compatible agents
who need a repeatable debugging/review workflow without imposing a large process
on every edit. The source review in [research](research.md) discusses adjacent
workflow collections and alternatives; no competitor uplift is measured.

## First task

Start with the [Claude Code quick start](../README.md#quick-start-for-claude-code).
Open your own project and review one existing diff:

```text
/patchtato Review this diff for actionable correctness, authorization and
regression problems. Do not edit files. Report evidence and unverified behavior.
```

Codex users can replace `/patchtato` with `$patchtato`. Useful feedback includes
client/version, task, expected result, observed checks and unnecessary work.
Use the [agent failure template](../.github/ISSUE_TEMPLATE/agent_failure.md).
Results and counterexamples can also go in the [pinned first-user thread](https://github.com/25ftt1014/patchtato-skill/issues/1).

## Claims and proof

- The skill is free under MIT; it requires the user's coding agent and project tools.
- Local/public-clone checks pass 45 tooling tests. Hosted CI passes Python 3.11/3.14.
- The behavior suite covers 15 scenarios and 29 completed combinations, including
  two corrected initial failures. Trials used Codex agents and the Potato revision;
  the Patchtato rename changed the core name/heading only.
- This does not establish native Claude Code execution, universal reliability,
  production certification or comparative improvement. [Detailed results](behavior-results.md).
- The optional skills CLI installation was locally hook-blocked. Advertise the
  verified manual route; do not claim a directory listing or successful CLI install.

## Distribution routes checked

| Route | Current requirement / action |
| --- | --- |
| [skills.sh FAQ](https://skills.sh/docs/faq) | Discovery is driven by real CLI installations and aggregated install telemetry. No manual listing or guaranteed ranking is claimed. Do not manufacture installs. |
| [BehiSecc/awesome-claude-skills](https://github.com/BehiSecc/awesome-claude-skills#-contribution) | Accepts proposed resources by fork and PR. Submit one concise Development & Code Tools entry, disclose ownership and preview limits; acceptance belongs to the maintainer. |
| [VoltAgent guidelines](https://github.com/VoltAgent/awesome-agent-skills/blob/main/CONTRIBUTING.md) | Requires established community usage and excludes brand-new skills. Defer until that requirement is met. |
| [travisvn guidelines](https://github.com/travisvn/awesome-claude-skills/blob/main/CONTRIBUTING.md) | Requires basic social proof (10 stars) and rejects AI-assisted submissions. Do not submit this campaign there. |
| [r/ClaudeCode rules](https://www.reddit.com/r/ClaudeCode/about/rules/) | Simple project sharing belongs in the current weekly showcase. Do not label the project Built with Claude Code: these trials and implementation used Codex. |
| LinkedIn / X | Publish one distinct post per platform from the owner's account, with the banner and one trial/feedback call to action. |

Rules were reviewed on the preparation date; recheck immediately before submission.
No paid promotion, mass messaging, artificial engagement or recurring automation
is included. Record actual public post/PR URLs in a delivery report.

## X launch post

Meet Patchtato. Goofy potato. Serious engineering.

A free MIT preview skill for Claude Code, Codex and other coding agents: scoped fixes, root-cause debugging, evidence over confidence.

Try it: https://github.com/25ftt1014/patchtato-skill

## LinkedIn launch post

A green build does not prove the user journey works.

Introducing Patchtato, an open-source engineering skill by Rancang for Claude Code, Codex, Cursor and other coding agents.

It asks the agent to inspect existing code, make a scoped change, verify the behavior that could fail, and report what remains unverified.

One example: search results arriving out of order. Reproduce the request race and verify that the latest query wins, instead of hiding it behind an arbitrary delay.

The mascot is a goofy potato. The methodology is serious.

The preview includes 45 tooling tests and a scoped Codex behavior suite covering 15 scenarios across 29 completed combinations. Two initial completions needed corrections; both findings are preserved. This does not establish native Claude Code behavior or comparative improvement.

Free under MIT. No service or API key is required by the skill itself; bring your own coding agent.

Try one bug fix or review, and share a concrete example where it helped, missed something, or added busywork:
https://github.com/25ftt1014/patchtato-skill

Write less. Verify more.

#ClaudeCode #OpenSource #SoftwareEngineering

## Reddit weekly showcase comment

Sharing Patchtato, a free MIT engineering skill by Rancang for Claude Code and other Agent Skills-compatible coding agents. I maintain the project.

The idea is simple: scoped changes, root-cause debugging, risk-appropriate checks, and an honest report of what actually ran. It is Markdown guidance, not an automatic enforcement tool.

Example prompt after installing: `/patchtato Review this diff for actionable defects. Report the evidence and what remains unverified.`

Repo and installation: https://github.com/25ftt1014/patchtato-skill

The preview has 45 tooling tests and a scoped Codex behavior suite with 15 scenarios / 29 completed combinations. Two initial completions needed correction and remain documented. Native Claude Code behavior has not been independently verified; feedback on real tasks would help.

If you try one bug fix or review, I would value a concrete failure or an example of unnecessary process. Stupid name. Serious engineering.

## Directory entry

- [Patchtato](https://github.com/25ftt1014/patchtato-skill) - Scoped engineering, root-cause debugging, verification, and practical guardrails.

## Media and follow-through

Use the [current goofy banner](../assets/patchtato-banner-v2.png). Suggested alt
text: “A goofy potato with patched glasses and oversized blue sneakers demands
Show me the tests. Patchtato: Write less. Verify more.”

Success means real users trying a task and reporting an outcome. Track public
issue feedback and voluntary client/version reports. GitHub views/clones, when
available to the owner, are discovery signals rather than proof of active use.
Do not claim installations, stars, acceptance or engagement that has not occurred.
Wait for genuine feedback before a second wave; improve demonstrated failures
rather than posting the same announcement repeatedly.
