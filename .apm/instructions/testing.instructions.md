---
description: Make expected results easy to verify when writing or changing tests.
applyTo: "**"
---

In tests, keep the inputs and calculation that explain the expected result visible together. Prefer a little repetition when a helper would hide the example. Select observations by domain key unless order is under test.

For side effects, show what must change and what must stay unchanged. Never change production behavior to accommodate a fixture.

Keep local Python checks focused on the change. Leave full scans to CI unless
you need one to investigate a failure or verify a change to the checks.
