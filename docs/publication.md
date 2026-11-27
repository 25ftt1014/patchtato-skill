# Public repository preparation

The user requested help publishing after testing and selected **25ftt1014/patchtato-skill**.
The public repository has been created and the reviewed package uploaded.
[Observed public checks](publication-verification.md) record CI and installation.

## Prepared decision

| Item | Value | Status |
| --- | --- | --- |
| Owner | `25ftt1014` | Selected by the user; connected account verified read-only. |
| Repository | `patchtato-skill` | Created under the selected owner and populated. |
| Visibility | Public | Explicitly requested. |
| Public-facing skill | Patchtato / `patchtato` | Canonical package `skills/patchtato/`. |
| Licence | MIT | Explicitly approved by the owner on 27 November 2026. |
| Copyright | 2026 Rancang and contributors | Explicitly approved by the owner on 27 November 2026. |
| Candidate version | `0.1.0-preview.3` | Preview, not stable or production-proven; release status is on GitHub. |
| Tooling | 45 passing tests and offline validation | Fresh public clone and hosted Python 3.11/3.14 jobs pass. |
| Behavior | All 15 scenarios have passing final candidates across 29 completed case/session combinations | Two initial failures needed correction; seven scenarios have three completed attempts. |
| Public install | Fresh public clone and manual copy pass | Optional CLI install blocked by a local Trail hook; not verified. |

The owner approved `patchtato-skill`, MIT and the copyright holder on
27 November 2026. The original approval requirement is satisfied; public
repository creation and upload are authorized. [Current results](behavior-results.md).

The public README leads with Patchtato. Slopmop remains only as working-name and
artwork/evaluation provenance. The [naming review](naming-review.md)
identifies Slopmop collisions and a separate existing `davidjurgens/potato-skill`
agent skill. This was a significant overlap with the former Potato name,
reported before the owner selected Patchtato. Use the
full owner-qualified URL and Rancang attribution. No trademark,
availability, affiliation or endorsement claim is made by the new repository slug.

## Files and checks

Publish the canonical skill, scripts/tests, evaluation cases and preserved
evidence, docs, examples, original SVG, GitHub workflow/templates and root package
documents. Exclude `graft/`, `.local/`, caches, environment files, node_modules,
and the unrelated `download.svg`. The optional React packages are test-only and
are not bundled. Review the actual staged file list, licence and secret/privacy
findings before any push.

```sh
python scripts/validate.py --footprint
python -m unittest discover -s tests -v
```

The scoped behavior suite is complete. Broader client, model and production
validation remains open. Keep the two initial failures, corrective follow-ups and
earlier interrupted trials in the public record. Never infer a pass from a zero
CLI process exit or a result reporter validating the record.

## Publication after approval

Use the selected account's existing authenticated GitHub connection or normal
Git sign-in. Do not request credentials in chat or put tokens in a URL/source file.
Create an empty **public** `patchtato-skill` repository under **25ftt1014** only after
the above review and licence decision. If it now exists, inspect history and
permissions before proceeding; do not overwrite or force-push.

From the prepared repository root, if Git is not initialized:

```sh
git init -b main
```

Stage the actual package explicitly, review it and commit:

```sh
git add README.md LICENSE CONTRIBUTING.md SECURITY.md CHANGELOG.md .gitignore .gitattributes .github assets docs evals examples scripts skills tests
git diff --cached --check -- . ':(exclude)evals/results/**'
git diff --cached --stat
git diff --cached
git commit -m "feat: add Patchtato engineering skill preview"
```

The whitespace check covers authored source and documentation. Preserved raw
evaluation evidence contains literal patch context, original line endings and
transcript whitespace; retain those bytes and verify their declared hashes with
the package validator rather than rewriting historical evidence for this check.

Check `git remote -v` before adding the selected remote:

```sh
git remote add origin https://github.com/25ftt1014/patchtato-skill.git
git push -u origin main
```

Do not add a second origin blindly or replace an unrelated remote. Reconcile any
existing history. These are prepared steps, not commands already executed.

## Verify the public result

1. Confirm owner, public files, licence and the repository description.
2. Verify the Validate workflow on GitHub passes both Python versions. Local
   tests do not establish a hosted Actions run; inspect and fix failures.
3. Clone the public URL into a fresh directory; validate/test and manually copy
   the whole skill into an isolated target. Confirm references and actual client
   discovery/editing where permitted, recording client versions and limits.
4. Test the README's exact `npx skills add 25ftt1014/patchtato-skill --skill patchtato -a codex`
   command in a disposable target before calling that route verified.
5. Set relevant topics/description, enable private vulnerability reporting if
   desired, and update any draft notices only when the underlying action is done.
6. If release criteria are met, publish tag `v0.1.0-preview.3` as a prerelease.
   Include historical interruptions, the two corrections, native tool-policy limits and untested clients;
   do not create a stable v1.0.0 or claim flawless/production behavior.

No promotional submissions are authorized by repository publication.
[Launch drafts](launch.md) remain suggestions requiring a separate decision.
