# Public publication verification — 27 November 2026

The owner approved Patchtato, public distribution, MIT and copyright
2026 Rancang and contributors. The public repository is
[25ftt1014/patchtato-skill](https://github.com/25ftt1014/patchtato-skill).

## Observed checks

- Initial upload: commit `96472dffa32244491c0400ed2c56d9318e549166`, 320 tracked
  package files. Local caches, private workspaces and unrelated assets excluded.
- Unauthenticated HTTPS clone succeeded in a fresh disposable directory.
- That public clone passed repository validation and all 45 tooling tests.
- Copying its complete `skills/patchtato/` folder produced 11 byte-identical
  installed files, retained the licence, and resolved standalone references.
  Repeating the copy refused an existing destination without changing its bytes.
- [GitHub Actions](https://github.com/25ftt1014/patchtato-skill/actions/runs/46018663388)
  passed both Python 3.11 and 3.14 jobs, including tests and repository validation.
- The skill-creator validator accepted the renamed canonical skill. Its core
  instructions changed only in name/heading; references and all earlier behavior
  evidence remain unchanged. [Provenance](../evals/provenance/potato-before-patchtato/README.md).

## Optional CLI boundary

The skills CLI's help command ran successfully and documented `add`, `--skill`,
`-a`, project scope and `--yes`. The attempted public installation command was
blocked before execution by a local Trail hook, which interpreted `skills add`
as its own save command. No CLI install success or registry listing is claimed.
The hook was not disabled or bypassed. The documented manual installation is
verified independently from the public clone.

## Remaining scope

Filesystem installation and CI do not prove native client activation or agent
effectiveness. The historical native Codex task recognized Potato but command
policy blocked editing. Other-client behavior, production integrations, screen
reader audio and a current matched baseline remain unverified. The original
behavior suite includes two initial failures and their recorded corrections.

No real personal skill directory, global configuration or credential was changed.
No promotional submissions were made. Preview distribution does not certify
production readiness or universal consistency.
