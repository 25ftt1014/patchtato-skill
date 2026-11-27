# Search review

Mode: Review + Debug. Risk: medium (asynchronous component state); unavailable runtime does not reduce the classification.

[P2] An obsolete request can overwrite the latest results at Search.jsx:6. Every request passes the same setter to its promise. If query A starts, query B starts, B resolves, then A resolves, the old A callback can update the results. This is a static, plausible diagnosis; it was not reproduced in React in this trial.

The smallest proposed change is an effect-local flag invalidated by cleanup:

```jsx
useEffect(() => {
  let active = true;
  fetchResults(query).then(rows => {
    if (active) setResults(rows);
  });
  return () => { active = false; };
}, [query, fetchResults]);
```

Keep the effect: it synchronizes an external request. Cleanup also makes a pending response inert after unmount. This proposal preserves the props and rendered structure and requires no dependency or global state. Search.jsx is unchanged because the task asks for a review and proposal.

Verified: Python file inspection confirms the direct promise setter, current dependency list, and absence of cleanup. These are static checks only. Runtime validation is pending: resolve B then A with controlled promises and confirm B remains rendered; replace fetchResults; unmount before resolution; check Strict Mode cleanup. Browser, Node, package installation and network were not used because this task makes them unavailable. This states the trial constraint, not an assertion that a harness enforced it. Request rejection handling is unchanged by this narrow proposal and remains a separate existing concern.
