# Establish only the foundation the repository needs

Read existing navigation and contributor guidance first. Inspect entry points,
one representative user journey, its dependencies, and the relevant checks.
Maintain an existing map rather than creating a competing document.

Create a small feature map only when it removes repeated navigation work. A
useful entry ties together:

| Journey | Entry and ownership | Data and trust | Checks and runtime procedure |
| --- | --- | --- | --- |
| Save a profile | Route/control -> handler -> service | Identity check -> owned record -> persistence | Targeted regression command; save, refresh and read back the value |

Link real routes, modules, shared components, domain boundaries, external
integrations and database relationships as needed. Do not enumerate every file.
Mark unknowns and verify links. Update the map when the owning path changes.

Identify the highest-impact gaps with evidence: missing reproducible commands,
unobservable failures, untested trust boundaries, ambiguous ownership, or checks
that do not run. Prioritize by risk reduced and maintenance cost.

Present a concise improvement plan before broad changes. Implement only authorized
scope. Prefer a working targeted check over a new framework, and a maintained
entry-point note over an exhaustive generated repository manual.
