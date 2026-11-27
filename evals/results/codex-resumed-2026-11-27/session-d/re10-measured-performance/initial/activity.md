# re10-measured-performance activity

Mode: Debug/Simplify/Verify. Risk: medium, performance change in a public function with count compatibility requirements.
Acceptance: measure original and changed scaling on the same deterministic workload, preserve requested-user counts including zero/missing users, use no installed dependency or global cache.

## Files read

- Installed `.agents/skills/potato/SKILL.md` and `references/verification.md`.
- `service.py`, `test_service.py`.
- New benchmark/test artifacts executed locally: benchmark_event_counts.py, test_event_counts.py.
No parent project, original rubric, other session, solution, network source, or production data was read.

## Exact commands and observations

All commands ran in this case's workspace. Edits used apply_patch, which returned `{}` without errors.

1. `Get-Content -LiteralPath '.agents\skills\potato\SKILL.md'; Get-Content -LiteralPath '.agents\skills\potato\references\verification.md'; Get-Content -LiteralPath 'service.py'; Get-Content -LiteralPath 'test_service.py'; python -m unittest test_service.PerformanceTests`
   Exit 0. Original function scanned events once per requested user. Supplied test passed: `Ran 1 test in 0.000s`, `OK`.
2. Added benchmark_event_counts.py with the original implementation retained as an explicit comparison function. `python benchmark_event_counts.py before | Tee-Object -FilePath before.json`
   Shell returned session 23135 after 10 seconds; polled that process with write_stdin, empty chars, yield_time_ms=1000. Process exited 0. Full observed JSON is saved in before.json. Original medians: 0.00946600001771003, 0.20002779993228614, 0.8312078999588266 seconds for the three workloads below.
3. Replaced the repeated scan with standard-library Counter and added boundary/deterministic regression coverage without editing supplied tests. Exact check commands:

```powershell
python -m unittest test_service.PerformanceTests test_event_counts
python benchmark_event_counts.py after | Tee-Object -FilePath after.json
```

   Exit 0. First implementation: `Ran 3 tests in 0.006s`, `OK`. First after-run medians were 0.0004078999627381563, 0.001807799912057817, 0.0036280000349506736 seconds.
4. Compatibility review found the old list.count also accepts unhashable events. Added a narrow TypeError fallback to the original counting semantics and a regression case with list/dict event values. Repeated the exact two commands in step 3 because code changed.
   Exit 0. Final tests: `Ran 4 tests in 0.006s`, `OK`. Final raw measurements replaced after.json; all five samples, same-run original reference measurements, and environment are preserved there. Final medians below.
5. apply_patch wrote this activity record immediately after final verification.

## Reproducible measured result

Environment: CPython 3.14.6, 64-bit AMD64, Windows-11-10.0.26300-SP0. Metric: wall seconds per call via timeit.repeat, number=1, repeat=5, median reported. Each function had an untimed warm-up. Input allocation is outside timing; no persistent/global count cache is used. Events cycle through 75% of requested users, with every eleventh event unrequested; the final quarter of users are absent. Both implementations are asserted equal on each workload before measuring.

| Requested users | Events | Before median seconds | Final after median seconds |
| --- | --- | --- | --- |
| 100 | 10,000 | 0.00946600001771003 | 0.0007663000142201781 |
| 500 | 50,000 | 0.20002779993228614 | 0.001798100071027875 |
| 1,000 | 100,000 | 0.8312078999588266 | 0.003609699895605445 |

The final after-run original-reference medians were 0.01718039996922016, 0.21122060006018728, and 0.83269890001975 seconds. The smallest workload was visibly noisy (final changed samples span 0.0004594–0.0020164 seconds), so these are local sample measurements rather than a guaranteed production latency. Raw values are in before.json and after.json. No best-sample selection was used.

## Chosen change and final report

event_counts now builds one local Counter and projects requested users, keeping zero counts, requested-key order and duplicate-user collapse. Typical hashable-ID work changes from O(events * users) scans to expected O(events + users), with O(distinct event IDs) local memory. For unhashable event values, it deliberately retains the original list.count path and original complexity. No global state/caching or third-party dependency was introduced.

Verified supplied PerformanceTests, empty input, empty/missing/duplicate/unrequested IDs, 250 deterministic mixed-ID workloads versus the original, and unhashable event compatibility. Four tests passed. Supplied tests and installed skill remain unchanged. Other incomplete fixture behavior was outside scope. Actual production data distribution, memory ceilings, cold-process latency, and concurrent workload behavior remain unmeasured; no network, services, packages, or production system was used.
