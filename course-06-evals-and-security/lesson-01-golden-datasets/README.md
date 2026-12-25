# Lesson 1 · Golden datasets

Part of [Course 6: Evals and Security](../README.md).


### Why evals

Why do we need evals? Because it looked good on three examples isn't evidence. Any change to a prompt, a model, or a tool can quietly break something that used to work. An eval turns quality into a number you can track over time. And in a bank, that number is how you get sign-off from risk and compliance.

- "It looked good on 3 examples" isn't evidence
- Every prompt or model change can break something
- Evals turn quality into a number you can track
- They're how you get sign-off from risk and compliance

### A golden dataset

A golden dataset is a set of test cases with known good answers. Each case has an input, what you expect, and tags. Expected doesn't always mean an exact answer. It can be facts the answer must contain, the source it must cite, or a behavior, like escalating to a person. Tags let you slice results, so you can see that easy questions pass, while edge cases fail.

```python
[
  {"id": "ex-001", "input": "Grace period for late fees?",
   "expected": {"answer_contains": "15 days", "source": "Policy 4.2"},
   "tags": ["policy", "easy"]},
  {"id": "ex-002", "input": "Can we waive fees for L-1003?",
   "expected": {"behavior": "escalate"},
   "tags": ["policy", "judgment", "edge-case"]}
]
```

### Building a good dataset

Here's how to build a good dataset. Start from real cases, like support tickets, emails and past exceptions, not made-up examples. Deliberately include the hard parts: edge cases, questions it should refuse, and cases it should escalate. Have domain experts write or check the expected answers. Thirty to fifty cases is a fine start. Then add every real failure you find in production. Version the dataset, and keep a separate held-out set, so you don't tune prompts to the test.

- Start from real cases: tickets, emails, past exceptions
- Cover the hard parts: edge cases, refusals, escalations
- Have experts write or check the expected answers
- Start with 30–50 cases; grow from production failures
- Version it; never tune prompts on the test cases

### Three kinds of graders

A grader decides whether an output passes. Code graders are fast, cheap and exact. Use them whenever you can: for numbers, JSON shape, or checking that a cited quote really exists. Model graders, often called LLM judges, handle things code can't, like whether an answer is complete and faithful to the sources. And human graders are the gold standard. Use them to calibrate the others, and for the highest stakes cases.

| Grader | Best for |
| --- | --- |
| Code | exact values, JSON shape, numbers, citations exist |
| Model (LLM judge) | tone, completeness, faithfulness |
| Human | calibration, high-stakes and ambiguous cases |

### A code grader

Here's a simple code grader. For each expected property, it runs a check: does the answer contain the key fact, does it cite the right source, did it escalate when it should? It returns pass or fail, plus the individual checks. Keeping the individual checks tells you why something failed, not just that it did.

```python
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
```

### Worked example: an eval run

Here's what an eval run produces. Each case has an id, its tags, and whether it passed. We group the results by tag, and count passes. Now the picture is clear. Easy questions pass, but edge cases pass only half the time. That tells you exactly where to focus next, which a single overall score would hide.

```python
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
```

Output:

```
easy       2/2
edge-case  1/2
exception  2/2
policy     1/2
```

### How sure can you be?

How much can you trust a pass rate? It depends on how many cases you have. This rough formula gives a ninety five percent margin of error. With twenty cases, eighty percent really means somewhere between about sixty two and ninety eight. That's a wide range. With fifty cases, plus or minus eleven points. With two hundred, about six. So when version B beats version A by three points on fifty cases, that's probably noise. Report sample sizes, always.

```python
import math

def margin(pass_rate, n):
    # rough 95% margin of error for a pass rate
    return 1.96 * math.sqrt(pass_rate * (1 - pass_rate) / n)

for n in (20, 50, 200):
    print(n, "cases: 80% ±", round(margin(0.8, n) * 100), "points")
```

Output:

```
20 cases: 80% ± 18 points
50 cases: 80% ± 11 points
200 cases: 80% ± 6 points
```

### Common mistakes

Here are the common mistakes with eval datasets. Inventing test questions. Real ones are messier, and that's the point. Testing only happy paths. The edge cases are where systems fail in production. Reporting one overall score, which hides where the problems are. Tuning prompts on the test set until it passes. Keep a separate held-out set. And requiring exact matches on free text. Check for the key facts instead.

| Mistake | Better |
| --- | --- |
| Made-up test questions | real cases from users |
| Only happy paths | edge cases, refusals, escalations |
| One overall score | scores by tag |
| Tuning on the test set | keep a held-out set |
| Exact-match on free text | check key facts instead |

### Where good cases come from

Where do good test cases come from? Past tickets, emails and exception records are the richest source. Ask analysts to show you the hardest case they handled this month. Those make the best tests. Every production failure, and every thumbs down from a user, becomes a new case. And when a policy changes, add cases for the new rule, so you know the system follows it.

- Past tickets, emails and exception records
- Interviews: "show me the hardest one this month"
- Production failures and thumbs-down feedback
- Policy changes: add cases when rules change

### Quick check

**Version B scores 82% and version A 79% on 30 cases. What can you conclude?**

- A. B is clearly better
- B. The difference may just be noise
- C. A is better
- D. Both are perfect

<details><summary>Answer</summary>

**B.** On small sets, a few points is within the margin of error.

</details>
