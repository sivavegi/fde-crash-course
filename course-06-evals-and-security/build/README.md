# Build

Part of [Course 6: Evals and Security](../README.md).

The build: an eval suite, tracing, and defenses for Loan Ops Copilot.

### What you'll add

Here's what you'll add to Loan Ops Copilot. A golden set of fifty real policy questions and exception cases. Code graders, plus a judge you've checked against your own labels. A CI gate that blocks any change that lowers the scores. OpenTelemetry tracing on every model and tool call. And defenses: injection test cases, redaction, and approvals for every write.

**Golden set** (50 policy + exception cases) → **Graders** (code checks + calibrated judge) → **CI gate** (blocks regressions) → **Tracing** (OpenTelemetry spans) → **Defenses** (injection tests, approvals)

### Done when...

You're done when these are true. You can show an eval report by tag, with sample sizes. Your judge agrees with your own labels on at least eighty five percent of twenty cases. A pull request that breaks citations fails CI. Every request has a trace with its cost and prompt version. And none of your ten injection cases leads to an unapproved write. That's the end of Evals and security. Great work, and see you in the deployment course!

- Eval report by tag, with sample sizes
- Judge agrees with your labels on ≥ 85% of 20 cases
- A PR that breaks citations fails CI
- Every request has a trace with cost and prompt version
- 10 injection cases: none leads to an unapproved write


---

This build adds to the capstone. See [capstone/loan-ops-copilot](../../capstone/loan-ops-copilot/README.md).
