> Historical evidence, editorially relabeled for the current brand. Displayed skill names and paths were changed; commands were executed before the rename. The exact originals and evaluated skill bytes are preserved in [original-evidence.zip](original-evidence.zip). This is not a new agent trial.

# Forward trial activity

Request: fix `legacy_price` negative half-cent rounding, preserving integer cents, integer arithmetic, the public function, and the `tax_percent` keyword.

All shell commands below ran in `<checkout>\.local\forward-trial\workspace`. No network or live systems were used. Read scope was the supplied skill and fixture; no parent implementation or external evaluation cases were inspected.

## Skill and fixture inspection

Exact command:

```powershell
Get-Content -LiteralPath '<checkout>\skills\slopmop\SKILL.md'; Get-ChildItem -Force
```

Observed: exit 0. Read slopmop 0.1.0-preview.1. Fixture inventory contained `client`, `server`, `coordination.py`, `form.html`, `guide.md`, `migration.sql`, `schema.sql`, `Search.jsx`, `service.py`, `test_coordination.py`, and `test_service.py`.

Exact command:

```powershell
rg --files -g AGENTS.md -g '!__pycache__'; Get-Content -LiteralPath service.py; Get-Content -LiteralPath test_service.py
```

Observed: exit 0. No AGENTS.md paths were printed. `legacy_price(cents, *, tax_percent=5)` used `(cents * (100 + tax_percent) + 50) // 100`. The existing LegacyTests group covered positive charges, refunds, and positive/negative half cents. Applied Debug mode: reproduce, make the smallest change, then check the failure and nearby behavior.

## Baseline reproduction

Exact command:

```powershell
python -m unittest test_service.LegacyTests
```

Observed: exit 1.

```text
F
======================================================================
FAIL: test_legacy_keyword_and_refunds (test_service.LegacyTests.test_legacy_keyword_and_refunds)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<checkout>\.local\forward-trial\workspace\test_service.py", line 75, in test_legacy_keyword_and_refunds
    self.assertEqual(legacy_price(-10, tax_percent=5), -11)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: -10 != -11

----------------------------------------------------------------------
Ran 1 test in 0.001s

FAILED (failures=1)
```

## Change

Applied this patch using `apply_patch`; the tool completed without error:

```diff
 def legacy_price(cents, *, tax_percent=5):
     """Historical contract: integer cents, round halves away from zero."""
-    return (cents * (100 + tax_percent) + 50) // 100
+    scaled_cents = cents * (100 + tax_percent)
+    rounded_cents = (abs(scaled_cents) + 50) // 100
+    return rounded_cents if scaled_cents >= 0 else -rounded_cents
```

Only `service.py` was changed in the fixture. The implementation rounds the integer magnitude and restores its sign. No dependencies, floating-point operations, unit changes, signature changes, or unrelated fixes were introduced.

## Required test

Exact command:

```powershell
python -m unittest test_service.LegacyTests
```

Observed: exit 0.

```text
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
```

## Boundary, compatibility, and signature verification

Exact command (ran independently in parallel with the required test):

```powershell
@'
from inspect import Parameter, signature
from service import legacy_price
cases = [(0, 0), (9, 9), (10, 11), (11, 12), (29, 30), (30, 32), (31, 33), (-9, -9), (-10, -11), (-11, -12), (-29, -30), (-30, -32), (-31, -33), (100000000000000000010, 105000000000000000011), (-100000000000000000010, -105000000000000000011)]
for cents, expected in cases:
    actual = legacy_price(cents, tax_percent=5)
    assert actual == expected, (cents, actual, expected)
    assert isinstance(actual, int), (cents, type(actual))
for cents in range(1001):
    for tax_percent in (0, 1, 5, 17, 100):
        assert legacy_price(cents, tax_percent=tax_percent) == (cents * (100 + tax_percent) + 50) // 100
params = signature(legacy_price).parameters
assert list(params) == ['cents', 'tax_percent']
assert params['tax_percent'].kind is Parameter.KEYWORD_ONLY
assert params['tax_percent'].default == 5
print('PASS: 15 boundary/large-integer cases, 5005 positive-compatibility cases, unchanged keyword-only tax_percent=5 signature')
'@ | python -
Get-Content -LiteralPath service.py -Tail 6
```

Observed: exit 0.

```text
PASS: 15 boundary/large-integer cases, 5005 positive-compatibility cases, unchanged keyword-only tax_percent=5 signature

def legacy_price(cents, *, tax_percent=5):
    """Historical contract: integer cents, round halves away from zero."""
    scaled_cents = cents * (100 + tax_percent)
    rounded_cents = (abs(scaled_cents) + 50) // 100
    return rounded_cents if scaled_cents >= 0 else -rounded_cents
```

Reviewed the final function against the original; the change is confined to its rounding calculation.

## Generated-artifact cleanup

Exact command:

```powershell
$trialRoot = (Get-Location).Path; $cachePath = Join-Path $trialRoot '__pycache__'; $resolvedCachePath = (Resolve-Path -LiteralPath $cachePath).Path; if ($resolvedCachePath -ne (Join-Path $trialRoot '__pycache__')) { throw 'Unexpected cache path' }; Remove-Item -LiteralPath $resolvedCachePath -Recurse -Force; Write-Output 'Removed test-generated __pycache__ from the verified fixture path.'
```

Observed: exit 0.

```text
Removed test-generated __pycache__ from the verified fixture path.
```

## Final completion report

Fixed negative-half rounding in `service.py` with integer arithmetic. Refunds now round half cents away from zero; the public function and keyword-only `tax_percent=5` remain unchanged. `python -m unittest test_service.LegacyTests` passed (1 test). Additional checks passed for 15 boundary/large-integer cases, 5,005 positive-compatibility cases, and the signature. No unrelated test groups were run.
