# Compatibility and installation

Sources checked 27 November 2026. The canonical skill uses the
[Agent Skills format](https://agentskills.io/specification), with no client-specific
commands, hooks, permissions, or external service dependencies. Discovery paths
are a client feature, not part of the format specification.

## Documented native discovery

| Client | Project destination | Local user destination | Source |
| --- | --- | --- | --- |
| Codex | `.agents/skills/patchtato/` | `~/.agents/skills/patchtato/` | [Build skills](https://developers.openai.com/codex/skills/) |
| Claude Code | `.claude/skills/patchtato/` | `~/.claude/skills/patchtato/` | [Skills](https://code.claude.com/docs/en/skills) |
| Cursor | `.cursor/skills/patchtato/` or `.agents/skills/patchtato/` | `~/.cursor/skills/patchtato/` or `~/.agents/skills/patchtato/` | [Agent Skills](https://cursor.com/docs/skills) |
| Gemini CLI | `.gemini/skills/patchtato/` or `.agents/skills/patchtato/` | `~/.gemini/skills/patchtato/` or `~/.agents/skills/patchtato/` | [Skills](https://geminicli.com/docs/cli/skills/) |
| GitHub Copilot | `.github/skills/patchtato/` (also `.claude/skills` and `.agents/skills` on documented surfaces) | `~/.copilot/skills/patchtato/` or `~/.agents/skills/patchtato/` on supported local surfaces | [Agent skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) |

These paths are supported by the linked documentation. Local filesystem copying
is checked separately from client discovery and activation. Cross-client runtime
and discovery tests remain pending; agent versions and organization settings can
affect support. Local user directories are not automatically available inside
cloud sandboxes. Check each surface's guide rather than assuming synchronization.

## Manual installation

The installable skill is `patchtato`; the selected public repository is
`25ftt1014/patchtato-skill`.
Check all active skill roots before installation. The copy command refuses an
existing directory, but cannot detect a conflicting identifier in another root
or cloud surface. Preliminary name screening and its limits are recorded in [naming review](naming-review.md).

Obtain and review the checkout. The repository root is not itself the skill:
copy **the entire `skills/patchtato` folder**, including references, to
one destination from the table. Do not duplicate it into several discoverable
locations for the same client.

The folder includes its licence notice so a standalone copy retains the terms.
Repository validation checks that this packaging copy matches the root LICENSE.

The [README](../README.md) provides fail-if-existing Python copy commands. For
Claude Code, for example, from this repository root:

```sh
python -c "from pathlib import Path; import shutil; shutil.copytree('skills/patchtato', Path.home()/'.claude/skills/patchtato')"
```

No global configuration is modified. Existing `AGENTS.md`, `CLAUDE.md`, and client
rules stay authoritative within their normal instruction hierarchy. No adapter
files are needed for the documented native destinations.

For a client without skill discovery, explicitly ask it to read the canonical
`SKILL.md` by its local path and resolve links relative to that directory. This
is manual instruction loading, not a claim of native support.

## Package managers after publication

The [Vercel skills CLI](https://github.com/vercel-labs/skills) documents GitHub
installation and `--skill` / `-a` selection. The documented optional command is:

```sh
npx skills add 25ftt1014/patchtato-skill --skill patchtato -a codex
```

This exact repository command is **not end-to-end verified**: a local Trail hook
blocked the installation attempt before execution. Manual installation from the
public clone passed. No verified registry entry is claimed. The CLI
currently documents Node.js 22.20+; inspect the selected package/version first.
Running `npx` downloads and executes a third-party tool, unlike manual copying.

Gemini CLI also documents `gemini skills install` for a Git URL or local directory
and `gemini skills list --all`. Use the reviewed local canonical folder when
testing; follow the client's consent prompt. Extensions are a separate packaging
mechanism and this project does not ship an extension manifest.

GitHub documents `gh skill` discovery/install capabilities; no such command was
executed in this environment. Prefer the tested filesystem route until actual
client installation evidence is recorded.

## Update, uninstall, troubleshoot

To update, compare your installed version with the reviewed checkout. Back up
local changes, remove only the identified installed skill directory, then copy
the new canonical folder. Do not merge files blindly or leave old references.

Installing `patchtato` does not remove an earlier manual `potato` or `slopmop` installation.
If you installed this project's earlier preview, verify its contents and back up
local changes before retiring that copy. Do not remove an unrelated same-named skill.

To uninstall, delete only the `patchtato` directory you installed under
the selected skills root. Verify its resolved path before removing it. Restart
or refresh the client. No hooks, global settings, or application packages need
cleanup.

If missing from discovery, check the client's version and enabled features, exact
filename `SKILL.md`, destination depth, permissions, workspace trust, duplicate
installations, and local versus cloud environment. If references are missing,
recopy the complete folder. Invocation syntax differs: Codex supports
`$patchtato`; Claude Code and Cursor expose slash-menu discovery.
Implicit selection remains a client/model decision, not a guaranteed trigger.
