# Build and Simplify

Trace the existing call site and data flow before adding a new layer. Search for
the capability, not just the proposed function name. Reuse the existing business
rule even when a new screen needs different presentation.

For a proposed abstraction, ask which current callers share a policy or invariant.
Prefer a plain function or direct code when a factory, strategy registry, or
configuration layer serves only an imagined second use case. Duplication of
syntax is not always duplication of business policy.

For dependencies, compare the needed behavior with the standard library and
already-installed packages. Consider security updates, transitive dependencies,
bundle or startup cost, platform support, and maintenance. Complex parsers,
cryptography, or protocol handling can justify a mature dependency.

Simplification needs a behavior boundary: examples, callers, public API, error
semantics, and persistence. Delete dead branches only after checking references
and externally observable use. Preserve serialization, signatures, and ordering
unless the task authorizes a change. Test the boundary rather than private layout.

Stop when acceptance is met and the diff has no unexplained scope. Do not invent
infrastructure to make the engineering process look substantial.
