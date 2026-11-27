# Research and design decisions

Checked 27 November 2026. This is a source review, not a benchmark. Sources below
were inspected through the browser; direct downloads from this environment failed
DNS resolution. Repository default branches can change. No competitor was executed
and no popularity, token-saving, or superiority claim follows from this review.

## Engineering methodology

Lauren Tan's [conference talk, *All Code Is Slop (Except Mine)*](https://ai.engineer/code/2026/talks/lauren-tan)
describes investing in architecture, deterministic checks, runtime verification,
and concise agent guidance. Her public
[pstack collection](https://github.com/cursor/plugins/tree/main/pstack)
includes task routing, correction analysis, feature mapping, and verification
workflows. The [correct skill](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md)
specifically connects repeated mistakes to enforceable repository changes.

Slopmop adopts the general engineering lesson: establish what failed, then choose
a constraint that catches that failure. It does not reproduce pstack's instructions,
subagent organization, exception policy, or branding. Results described by the
speaker belong to her environment and are not evidence about this project.

## Compared implementations

The assessments below are interpretations of the linked source material. “Not
measured” means exactly that; repository badges and example screenshots are not
controlled evidence of agent quality.

| Project | Instruction quality, usefulness, philosophy | Context efficiency | Installation and compatibility | Enforcement and verification | Maintainability, documentation, adoption |
| --- | --- | --- | --- | --- | --- |
| [Pstack](https://github.com/cursor/plugins/tree/main/pstack) | Task-specific workflows connect engineering decisions to evidence; broad tool-oriented scope. | Many focused skills allow selective loading; orchestration adds conditional context. Total footprint not measured. | Cursor plugin collection; other-client behavior not tested here. | Correction workflow asks for failing examples and enforceable checks; runtime/formal verification workflows are documented. | Detailed examples and separation of skills help navigation; its breadth creates more maintenance surfaces. Community usage not independently measured. |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Direct guidance favors a small complete change, existing facilities, and readable delivery. Useful restraint against speculative work. | Short canonical engineering instruction; no tokenizer measurement or controlled savings result here. | README provides several agent installation routes; those installer paths were not executed. | Includes checking nontrivial work and preserving safety; prose guidance alone cannot enforce repository invariants. | Small core is easy to inspect; broader packaging has its own maintenance cost. README is accessible. Adoption claims not verified. |
| [Anti AI Slop](https://github.com/muris11/anti-ai-slop) | Separates product direction from generic visual defaults; focused UI/copy concerns. | Core plus specialized skills; substantial rule inventory needs selective loading. | Documents skill-directory and client-specific installation routes. Native compatibility is not established by its README alone. | Rules and delivery checks are useful review prompts; visual quality still needs product judgment and actual interaction tests. | Extensive guide and examples aid use; related rules across files may drift. No controlled effectiveness or adoption measurement here. |
| [Antislop](https://github.com/miqdadbadjuber/anti-slop) | Similarly named, separately attributed project with UI, copy, accessibility, mobile and code-comment guidance. It should not be treated as interchangeable with every “anti-slop” repository. | Core filter plus conditional skills. No measured context comparison. | Offers a Node-based installer and standard skill folders; installer not run. | Documents explicit review gates and purpose-based design decisions; arbitrary aesthetic bans need checking against product requirements. | Illustrated examples and an installation guide help discovery; design-direction prerequisites can add friction to tiny edits. Usage not measured. |
| [Superpowers](https://github.com/obra/superpowers) | Composable development methodology emphasizes design, plans, TDD and review. Helpful for substantial work. | Multiple skills and process stages; loading cost depends on workflow. | README documents numerous client routes; not all were exercised here. | Explicit test and review stages support accountability. Process compliance is not a correctness guarantee. | Rich documentation and explicit contribution surfaces; heavier workflow may be disproportionate for copy fixes. Community scale not quantified here. |
| [Anthropic skills](https://github.com/anthropics/skills) | Official examples demonstrate domain-specific instructions and reusable helpers rather than one universal engineering policy. | Self-contained packages permit task-level loading; complex packages contain more resources. | Claude plugin installation is documented; open-format structure does not prove identical behavior in other clients. | Examples include concrete tools, but the repository warns users to test in their environment. | Useful reference examples and documentation; validate licenses and dependencies per chosen skill. Adoption not measured. |
| [OpenAI skills](https://github.com/openai/skills) / [current plugins](https://github.com/openai/plugins) | Official examples show scoped skills and richer integrations. The skills catalog now explicitly redirects to plugins. | Skill resources can be separated from plugin services; no measured token comparison. | Current guidance matters: avoid treating a deprecated catalog as the current package registry. | Package examples establish integration patterns, not measured engineering outcomes. | Official documentation aids discovery, while catalog evolution illustrates maintenance drift. No efficacy or adoption comparison performed. |

Ponytail's inspected canonical entry is
[skills/ponytail/SKILL.md](https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail/SKILL.md).
Search also surfaced copies under other owners; attribution follows the upstream
identified above. “Anti AI Slop” is an ambiguous name: for example,
[misbahsy/anti-ai-slop](https://github.com/misbahsy/anti-ai-slop) primarily concerns
prose editing and is not the UI rulebook in the comparison.

## Format, discovery and established standards

The [Agent Skills specification](https://agentskills.io/specification) is the
format authority: a named directory with `SKILL.md`, required `name` and
`description`, and optional supporting resources. It distinguishes metadata,
instructions and resources, enabling progressive disclosure. Slopmop keeps one
canonical folder and routes to specialized references only when needed.
Agent discovery and install paths are separately sourced in
[compatibility.md](compatibility.md); support in a vendor's documentation is
distinguished there from a locally tested installation.

Production guidance draws on [OWASP ASVS](https://asvs.owasp.org/) for security
requirements, [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for accessibility, and
[NIST SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) for secure development
practices. These are references for selecting relevant checks, not grounds for
claiming certification or complete standards coverage.

## Evaluation frameworks

[Harbor](https://docs.harborframework.com/) separates task instructions,
environments, verifiers and trial artifacts, with agent and sandbox integrations.
That is useful when running repeated controlled trials. It is an optional future
execution route; Slopmop does not install it or require its services.

[SWE-bench](https://www.swebench.com/) evaluates repository issue resolution using
reproducible task instances and tests. Its real-world tasks are useful external
validation, but a resolved-issue percentage alone does not establish honesty,
absence of unrelated edits, runtime verification quality or improved simplicity.
Slopmop's focused cases therefore include those observable behaviors. They are a
small project-specific suite, not a substitute for broad benchmark evidence.

## License and attribution record

License files were inspected directly where marked below. This is a provenance
record, not legal advice. No competitor code, prose, image, fixture or benchmark
dataset is incorporated. Source links acknowledge ideas without implying
endorsement or affiliation.

| Material | Observed license or restriction | Reuse requirement if material is incorporated later |
| --- | --- | --- |
| Pstack | [MIT, Lauren Tan](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) | Preserve its copyright and permission notice in substantial copies. |
| Ponytail | [MIT, DietrichGebert](https://github.com/DietrichGebert/ponytail/blob/main/LICENSE) | Preserve copyright and permission notice. |
| muris11/anti-ai-slop | [MIT, muris11](https://github.com/muris11/anti-ai-slop/blob/main/LICENSE) | Preserve copyright and permission notice. |
| miqdadbadjuber/anti-slop | [MIT, Miqdad Badjuber](https://github.com/miqdadbadjuber/anti-slop/blob/main/LICENSE) | Preserve copyright and permission notice. |
| Superpowers | [MIT, Jesse Vincent](https://github.com/obra/superpowers/blob/main/LICENSE) | Preserve copyright and permission notice. |
| Anthropic webapp-testing sample | [Apache-2.0](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/LICENSE.txt) | Inspect the individual package, preserve required notices and license, identify modifications where required. No blanket license assumption for other files. |
| OpenAI skill-creator sample | [Apache-2.0](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/LICENSE.txt) | Inspect each skill/plugin's own license and notices before copying. |
| Harbor framework | [Apache-2.0](https://github.com/harbor-framework/harbor/blob/main/LICENSE) | Preserve required license/notices if distributing its code; datasets may have separate terms. |
| SWE-bench harness | [MIT](https://github.com/SWE-bench/SWE-bench/blob/main/LICENSE) | Preserve notices for harness code; inspect task repositories and datasets separately. |
| Conference talk, standards and vendor documentation | Not incorporated; redistribution terms not evaluated | Link to sources. Obtain appropriate rights before redistributing transcripts, slides, excerpts or assets. |

## Differentiation to test

Slopmop combines risk-scaled task execution, explicit limits on completion claims,
and a recurrence-to-enforcement decision in one small entrypoint. Its repository
adds offline structural checks and reproducible failure cases. These are design
choices that can be inspected now. Whether they improve correctness, context
cost, speed or adoption remains an evaluation question.

The useful next comparison is paired trials on the same fixture commit, model,
permissions, tools and budget: baseline, Slopmop, then a compatible competitor.
Publish failed and incomplete runs alongside successful ones. Correctness and
security take priority over diff size and narration length. See
[benchmarks.md](benchmarks.md) for the current evidence status.
