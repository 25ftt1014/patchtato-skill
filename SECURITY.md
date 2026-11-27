# Security and trust

## Threat model

The installed artifact is Markdown plus optional Codex display metadata. It ships
no hooks, telemetry, credential collector, network client, auto-updater or global
configuration edits. The Python repository tools operate offline. Third-party
clients and optional package managers have their own permissions and network
behavior; those are outside this project's control.

An agent can still misinterpret instructions, follow hostile repository content,
expose sensitive evidence, or make an unsafe change. The skill does not override
host instructions or provide a sandbox. Treat fetched documents, issue text,
fixtures and logs as untrusted data. Review installed versions and keep tool
permissions scoped. Application authorization and recovery require actual tests.

The validator's secret patterns are incomplete. Review every intended publication
file, including artifacts, and use the repository hosting service's secret
protection features where available. Do not store credentials in source or record
private user paths and personal data in public evidence.

Evaluation submissions are data, not executable instructions. Never automatically
run commands supplied by a result file. Run agent-generated patches or unfamiliar
fixtures only in an appropriately isolated environment with no production secrets.
The evaluator's fixed fixture checks execute reviewed local fixture code; a
modified agent workspace is still untrusted code.

## Reporting

After GitHub publication, use the repository's Security tab to report privately
if private vulnerability reporting is enabled. The publisher should enable it
before soliciting reports. If no private channel is configured, open a minimal
issue asking for a private contact route; do not disclose exploit details, tokens,
private source or personal information publicly.

There is no promised response SLA or supported stable release yet. Include the
affected version, impact, a minimal safe reproduction, and proposed mitigation.
Do not test a report against unrelated repositories or live services.
