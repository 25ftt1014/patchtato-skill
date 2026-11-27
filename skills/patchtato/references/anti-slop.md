# Inspect suspicious output in context

| Signal | Question that decides whether to change it |
| --- | --- |
| Wrapper, helper, registry, or configuration | Does it own a real invariant, remove current duplication, or simplify callers? |
| Defensive validation or fallback | Which trust boundary or failure mode requires it, and can failure be observed? |
| Comment | Does it explain a constraint or tradeoff that code cannot express? |
| Placeholder, seeded value, or metric | Is it explicitly identified as fictional, and does completion require real behavior? |
| Repeated business calculation | Where should the authoritative rule live? |
| Empty catch or success on failure | How does the caller discover and recover from the failure? |
| Generic naming or marketing copy | Does it describe this actual behavior, audience, and evidence? |

For interfaces, begin with the user's journey and existing design system. Check
keyboard operation, focus, labels, reading order, contrast, reflow, and error
messages. Use appropriate semantics before decorative containers. Inspect narrow
viewports and long or localized content when relevant.

Cards, gradients, animation, React effects, and defensive programming are tools,
not banned styles. Keep them when they serve hierarchy, feedback, synchronization,
or a defined failure policy. Respect reduced-motion preferences for movement.

Never present a local mock, hardcoded production outcome, disabled control, or
unmeasured statistic as a finished integration. Documentation should explain
observable behavior, setup, and limitations without duplicating the source.
