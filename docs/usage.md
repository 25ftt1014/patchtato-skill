# Using Patchtato

Patchtato is a set of engineering instructions read by a coding agent. It helps the
agent make scoped changes, investigate failures, and report evidence. The
[canonical skill](../skills/patchtato/SKILL.md) is Markdown with selective references;
installing it does not add an executable application, linter, hook, CI check, or
automatic quality gate to your project. Application enforcement must be implemented
in the application or its development tools.

## Install and invoke

Follow [compatibility and installation](compatibility.md) for supported client
destinations, complete-folder copying, updates, removal, and troubleshooting.
Install the entire `skills/patchtato` directory, including its references and license.
Use one discovery location per client to avoid duplicate copies.

In Codex, mention `$patchtato` in your prompt. In Claude Code, invoke `/patchtato`.
These are agent prompt invocations, not shell commands. See the official
[Codex skills guide](https://developers.openai.com/codex/skills/) and
[Claude Code skills guide](https://code.claude.com/docs/en/skills) for client behavior.

```text
$patchtato Fix the mobile menu overlapping the checkout button. Keep the current design.
```

```text
/patchtato Fix the mobile menu overlapping the checkout button. Keep the current design.
```

A supported client may also select the skill when your request matches its
description. Automatic selection is a client/model decision; it is not guaranteed.
Explicit invocation makes your intent clear. If the client has no skill discovery,
ask the agent to read `skills/patchtato/SKILL.md` and resolve its links relative to that
folder. This is manual instruction loading, not native integration.

## How work proceeds

1. The client exposes the skill's name and description; selection loads its instructions.
2. The agent reads applicable repository guidance and the relevant execution path.
3. It chooses the mode and risk level, loading only useful reference documents.
4. It makes the smallest coherent change and uses available tools to check behavior.
5. It reports the observed result and any remaining verification limit.

Modes are work intents, not separate commands or mandatory stages. Combine them
when useful, such as Debug followed by Verify. Do not run all eight for every task.

| Mode | Example prompt in Codex |
| --- | --- |
| Build | `$patchtato Build CSV export for the current filtered table. Reuse the existing download helper.` |
| Debug | `$patchtato Debug search results reverting after I type quickly. Reproduce the request ordering problem and verify the fix.` |
| Review | `$patchtato Review this diff for actionable defects. Include affected behavior, severity, location, and evidence.` |
| Simplify | `$patchtato Simplify this parser while preserving its public API, accepted inputs, and error behavior.` |
| Harden | `$patchtato Harden invoice access against cross-tenant reads. Check allowed and denied requests; preserve the response contract.` |
| Verify | `$patchtato Verify the checkout flow in the local test environment. Report what you exercised and what remains unverified; use no real payments.` |
| Foundation | `$patchtato Map this unfamiliar repository, identify its build and test paths, and propose prioritized setup improvements before restructuring.` |
| Learn | `$patchtato We have repeatedly omitted tenant filters. Propose the strongest practical guardrail, a catching example, and a valid exception.` |

In Claude Code, replace the `$patchtato` prefix in these examples with `/patchtato`.

## Give a useful acceptance condition

State the behavior you want, the relevant constraint, and how success can be
observed. Add the failing input, expected result, reproduction steps, or affected
environment when you have them. Let the agent inspect the repository for routine
implementation details.

```text
$patchtato Fix duplicate order submission. Reusing one idempotency key must create
one charge, including concurrent retries. Reusing it with a different amount must
fail. Preserve the public API and check the existing payment tests.
```

A small request can stay small: `$patchtato Correct "Recieve" to "Receive" on the
settings screen.` It needs context and a focused check, not a broad plan, new
architecture, or a new test framework.

## Scale checks to risk

| Risk | Typical scope | Expected effort |
| --- | --- | --- |
| Low | Copy, isolated styling, deterministic local logic | Inspect context, make the change, run targeted checks, review the diff. |
| Medium | Shared components, features, API or business logic | Define acceptance, inspect integrations, add useful regression coverage, exercise affected behavior. |
| High | Identity, tenancy, payments, migrations, production, sensitive data | Check trust boundaries, negative cases, integrity, concurrency and recovery; seek independent review when available. |

Risk follows impact and reversibility, not file count. A one-line authorization
change can be high risk. Missing runtime access reduces the available evidence;
it does not make the change low risk.

## Read the result

Expect a concise explanation of what changed, why it addresses the task, and the
checks actually observed. For substantial work, a useful report has this shape:

```text
Changed: [affected behavior and scope]
Verified: [actual command or user action] — [environment] — [observed result/artifact]
Unverified: [missing access or evidence] — [remaining check]
```

The fields above are a template, not evidence of a completed run. Empty fields and
routine narration can be omitted. A review may instead report actionable findings
or explicitly say that no actionable defects were found within its stated scope.

Tests, builds, browser inspection, API calls, database checks, simulators, and
physical devices answer different questions. A passing build establishes
compilation; an affected user journey still needs appropriate runtime evidence.
The skill asks the agent to distinguish observations, hypotheses, recommendations,
simulations, and blocked checks. A missing check should be named plainly.

## Environment and limits

Patchtato uses the tools and permissions already available to the agent. It installs
no browser, database, service account, or project dependency. Repository rules,
client policies, and existing approval boundaries continue to apply.

A local installation is not automatically available in a cloud sandbox. Cloud
sessions may need their own supported installation and may lack local credentials,
network access, services, GUI tools, or hardware. Check the actual environment and
the [client-specific guidance](compatibility.md) before treating a check as available.

Following instructions does not guarantee correct, secure, or flawless software.
An agent can miss defects, misjudge risk, or choose incomplete checks. Inspect the
evidence and independently review consequential changes. See
[methodology](methodology.md) for the project's evaluation boundaries.
