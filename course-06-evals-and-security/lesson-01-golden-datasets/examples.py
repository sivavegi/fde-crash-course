"""Lesson 1 · Golden datasets: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# A golden dataset
# ----------------------------------------------------------------------

[
  {"id": "ex-001", "input": "Grace period for late fees?",
   "expected": {"answer_contains": "15 days", "source": "Policy 4.2"},
   "tags": ["policy", "easy"]},
  {"id": "ex-002", "input": "Can we waive fees for L-1003?",
   "expected": {"behavior": "escalate"},
   "tags": ["policy", "judgment", "edge-case"]}
]

# ----------------------------------------------------------------------
# A code grader
# ----------------------------------------------------------------------

def grade(case, output):
    exp = case["expected"]
    checks = {}
    if "answer_contains" in exp:
        checks["contains"] = exp["answer_contains"].lower() in output.answer.lower()
    if "source" in exp:
        checks["cites"] = any(exp["source"] in c for c in output.citations)
    if exp.get("behavior") == "escalate":
        checks["escalated"] = output.escalated
    return all(checks.values()), checks

# ----------------------------------------------------------------------
# Worked example: an eval run
# ----------------------------------------------------------------------

results = [("ex-001", ["policy", "easy"], True),
           ("ex-002", ["policy", "edge-case"], False),
           ("ex-003", ["exception", "easy"], True),
           ("ex-004", ["exception", "edge-case"], True)]
by_tag = {}
for case_id, tags, passed in results:
    for t in tags:
        by_tag.setdefault(t, []).append(passed)
for t, v in sorted(by_tag.items()):
    print(f"{t:10s} {sum(v)}/{len(v)}")

# Output:
#   easy       2/2
#   edge-case  1/2
#   exception  2/2
#   policy     1/2

# ----------------------------------------------------------------------
# How sure can you be?
# ----------------------------------------------------------------------

import math

def margin(pass_rate, n):
    # rough 95% margin of error for a pass rate
    return 1.96 * math.sqrt(pass_rate * (1 - pass_rate) / n)

for n in (20, 50, 200):
    print(n, "cases: 80% ±", round(margin(0.8, n) * 100), "points")

# Output:
#   20 cases: 80% ± 18 points
#   50 cases: 80% ± 11 points
#   200 cases: 80% ± 6 points
