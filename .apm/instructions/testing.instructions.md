---
description: Choose representative test inputs and make expected results easy to verify.
applyTo: "**"
---

Use the smallest fixture that represents the behavior under test. Prefer a
small real example when practical. Test pure decisions directly and use full
data volumes when the behavior depends on volume.

Match fixtures to the input schema at the boundary under test, except when
testing invalid input. To test a conversion, pass source data through the
production converter. Keep conversion logic out of fixture setup.

In tests, keep the inputs and calculation that explain the expected result visible together. Prefer a little repetition when a helper would hide the example. Select observations by domain key unless order is under test.

For side effects, show what must change and what must stay unchanged. Never change production behavior to accommodate a fixture.

Keep local Python checks focused on the change. Leave full scans to CI unless
you need one to investigate a failure or verify a change to the checks.
