# Historical Potato installation checks

The report below preserves the pre-rename Potato audit. Current Patchtato
installation from a fresh public clone, hosted CI and the optional CLI limit
are recorded in [publication verification](publication-verification.md).

Checked 27 November 2026 on Windows 11 with Python 3.14.6. This report separates
filesystem installation and distribution checks from native client discovery,
activation, and engineering behavior. No GitHub write, package-manager download,
authentication change, or real user skill-directory change was performed here.

## Canonical skill copy

The audited source is the complete `skills/potato/` folder. The display name is
**Potato**, the identifier is `potato`, and Codex display metadata invokes
`$potato`. Copy destinations were disposable directories under
`.local/installation-audit/`, outside any real user's discovery roots.

| Check | Observed result |
| --- | --- |
| Fresh project copy | Exit 0; all 11 files byte-identical to the canonical folder. |
| Skill metadata | `name: potato`, heading `Potato`, display name `Potato`, and `$potato` prompt present. |
| References | All eight reference Markdown files retained; all eight distinct core reference targets resolve within the installed folder. |
| Licence | Installed LICENSE byte-identical to the root LICENSE. This checks retention, not publication approval. |
| Existing populated destination | Copy exited 1 with FileExistsError; every existing byte, including a simulated local edit, stayed unchanged. |
| Existing empty destination | Refused with FileExistsError; no files created inside it. |
| Update | Moved the verified old copy to a backup outside discovery, retained the local edit there, then copied a clean canonical folder; no obsolete/local files remained in the new copy. |
| Local-user path expression | Copy passed with `Path.home()` redirected only in the child process to a disposable home. No actual user installation was performed. |

The copy operations use the README's `shutil.copytree` approach with disposable
destinations substituted. The user-path probe additionally asserted that the
child's home resolved to the intended disposable directory before copying.
The expected nonzero result for an existing destination verifies the refusal;
it is not a failed installation of the fresh destination.

The local audit command was:

```sh
python .local/installation-audit/audit_install.py
```

It completed with exit 0 and explicit PASS records for fresh copy, metadata,
references/licence, overwrite refusal, update, and disposable user-path copy.
The helper and raw local records are disposable audit material, excluded from
the published package; they are not installed runtime components.

## Distribution archive

The prepared `potato-skill-0.1.0-preview.3.zip` was audited locally: packaged
files matched current source byte-for-byte, its single root was `potato-skill`,
and excluded workspace/cache/environment paths were absent. Archive paths and
symlink metadata were checked before extraction. The extracted canonical skill
and licence passed the same copy checks, and its packaged validator exited zero.

A fresh Git index/checkout round trip with `core.autocrlf=true` preserved every
evaluation artifact byte. The resulting checkout passed validation and all 45
tooling tests. Authored source passed Git's whitespace check; immutable evidence
retained its original patch/transcript whitespace and hash checks.

The local audit was executed with `--archive .local/potato-skill-0.1.0-preview.3.zip
--archive-root potato-skill`. Rebuilding the archive changes its digest; the local
audit records identify each exact candidate. This is distribution evidence, not
evidence that a public URL or package-manager installation exists.

## Documentation review

The [README](../README.md) and [compatibility guide](compatibility.md) distinguish
vendor-documented skill support from filesystem copying and actual native
activation. They identify the complete canonical folder, fail-if-existing copy
behavior, refresh/discovery limitations, update/uninstall scope, local/cloud
differences, and optional third-party package-manager execution.

The guide explicitly says installing `potato` does not remove an earlier manual
`slopmop` copy. Retiring an old installation requires identifying this project's
copy, protecting local edits, and avoiding unrelated same-named skills. The
backup-and-recopy check above exercises that documented update approach locally.

No unsupported universal compatibility claim was found in this review. The five
listed clients are sourced through their documentation; this audit did not
retest vendor documentation or launch Claude Code, Cursor, Gemini CLI, or GitHub
Copilot. Copying the same files into a documented directory does not establish
that a particular client version discovers or follows them.

## Native activation and remaining limits

The separate [native Codex probe](../evals/results/native-codex-2026-11-27/README.md)
recognized Potato, but managed policy denied file-reading and Python execution.
That is a blocked native task, not a passing edit/verification flow or proof of
full instruction loading. Filesystem copying does not establish automatic
selection or engineering effectiveness.

Public checkout/install, package-manager installation, hosted CI, and other-client
activation remain separate checks. Public naming, licence, copyright, and
publication decisions remain governed by [publication.md](publication.md).
No new agent behavior result is inferred from this installation audit.
