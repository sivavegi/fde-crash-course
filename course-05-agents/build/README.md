# Build

Part of [Course 5: Agents](../README.md).

The build: an exception review agent for Loan Ops Copilot.

### How it works

Here's the build. Payment exceptions arrive in a queue. For each one, an agent built with the Agent SDK investigates, using your loan tools and the collections policy. It produces a proposal: the likely cause, the evidence, and one recommended fix. A reviewer approves or rejects it in the Angular UI. Only after approval does the write happen, and every step is logged.

**Exception
queue** (payment mismatches) → **Agent** (Agent SDK + loan tools) → **Proposal** (cause, evidence, fix) → **Reviewer** (approve / reject in UI) → **Write + log** (record_payment, audit)

### Done when...

You're done when these are true. Read tools run freely, but recording a payment always needs approval. The agent stops at fifteen turns or fifty cents, and escalates. Every proposal cites loan records and policy sections. A notes file lets a case resume after a restart. And it finds the right cause on at least eight of ten past exceptions. That's the end of the Agents course. Great work, and see you in Evals and security!

- Read tools run freely; record_payment always needs approval
- Stops at 15 turns or $0.50 and escalates
- Proposals cite loan records and policy sections
- Notes file lets a case resume after a restart
- Correct cause on 8 of 10 past exceptions


---

This build adds to the capstone. See [capstone/loan-ops-copilot](../../capstone/loan-ops-copilot/README.md).
