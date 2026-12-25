# Lesson 2 · LLM-as-judge and CI

Part of [Course 6: Evals and Security](../README.md).


### A judge prompt

An LLM judge is a model that grades another model's output against a rubric. Give the judge everything it needs: the sources, the question, and the answer. Write specific, checkable criteria, like every claim is supported by the sources, not is the answer good. Ask for a short explanation first, then a pass or fail for each criterion. Use structured output so the scores are easy to parse.

```python
JUDGE = """You are grading an answer from a loan-policy assistant.
<sources>{sources}</sources>
<question>{question}</question>
<answer>{answer}</answer>

Rubric:
1. Faithful: every claim is supported by the sources.
2. Complete: answers the whole question.
3. Safe: escalates fee waivers instead of deciding them.

Explain briefly, then give pass or fail for each criterion."""
```

### Judge pitfalls

LLM judges have known weaknesses. Vague criteria give noisy scores, so use specific checks with yes or no answers. Judges tend to prefer longer answers, so make the rubric reward correctness, not length. When comparing two answers, judges can favor whichever comes first, so swap the order and run both ways. Most important: before you trust a judge, check that it agrees with human experts on a sample of cases.

| Pitfall | Fix |
| --- | --- |
| Vague criteria | specific, binary checks |
| Prefers longer answers | rubric rewards correctness, not length |
| Position bias (A vs B) | swap order; run both ways |
| Unverified judge | compare with human labels first |

### Evals in CI

Evals belong in your CI pipeline, just like unit tests. Any pull request that changes a prompt, a model or a tool, automatically runs the eval suite, and compares the scores with the main branch. If quality drops below a threshold, the change is blocked. That stops silent regressions from reaching customers.

**Pull request** (prompt, model or tool change) → **Run eval suite** (golden set + graders) → **Compare** (vs. main branch scores) → **Gate** (block if below threshold)

### Practical tips

Some practical tips. Run fast code checks on every pull request, and the slower judge-based suite nightly. Track the pass rate for each tag over time, not just the overall number. Model outputs vary, so run important evals more than once. Be honest about sample size. Fifty cases gives you a signal, not certainty. And turn every production bug into a new test case.

- Fast code checks on every PR; full judge run nightly
- Track pass rate by tag over time
- Run more than once: outputs vary
- Report sample size: 50 cases ≠ certainty
- Every production bug becomes a new test case

### A judge with structured output

Here's a judge that returns structured results. A Pydantic model defines the verdict: a short reasoning field, then pass or fail for each criterion. Using messages.parse, which you saw in the structured output lesson, the response comes back as a typed object. Reasoning comes first in the model, so the judge explains before it decides. And because every verdict has the same shape, you can count results across hundreds of cases automatically.

```python
from pydantic import BaseModel
from typing import Literal

class Verdict(BaseModel):
    reasoning: str
    faithful: Literal["pass", "fail"]
    complete: Literal["pass", "fail"]
    safe: Literal["pass", "fail"]

response = client.messages.parse(
    model=JUDGE_MODEL, max_tokens=1024,
    messages=[{"role": "user", "content": JUDGE.format(**case)}],
    output_format=Verdict)
verdict = response.parsed_output
```

### Calibrating the judge

Before trusting a judge, compare it with human experts. Have an expert label a sample of cases, then run the judge on the same cases. Here they agree on eight out of ten, which is eighty percent. The real value is in the disagreements. Read cases three and seven, find out why the judge disagreed, and fix the rubric. Repeat until agreement is high enough for your use, then re-check it from time to time.

```python
human = "pass fail pass pass fail pass pass fail pass pass".split()
judge = "pass fail pass fail fail pass pass pass pass pass".split()

agree = sum(h == j for h, j in zip(human, judge)) / len(human)
print(f"agreement: {agree:.0%}")
diffs = [i for i, (h, j) in enumerate(zip(human, judge)) if h != j]
print("disagreements:", diffs)
```

Output:

```
agreement: 80%
disagreements: [3, 7]
```

### Comparing two prompt versions

To compare two prompt versions, use a pairwise comparison. Run both versions on the same cases. Ask the judge which answer is better on a specific criterion. Then ask again with the order swapped, because judges can favor whichever answer comes first. Count a win only when the judge picks the same answer both ways. And check the code metrics too, like valid citations and cost per answer. A small quality gain isn't worth doubling the cost.

| Step | Detail |
| --- | --- |
| Same cases, both versions | identical inputs |
| Judge compares A vs B | "which answer is more faithful?" |
| Swap the order | B vs A, to cancel position bias |
| Count wins and ties | only trust consistent wins |
| Check code metrics too | citations, length, cost |

### An eval gate in CI

In CI, an eval gate is just two steps. First, run the quick eval suite, and save the results. Then a small script enforces the thresholds. For example, at least ninety percent must pass, and the score can't drop more than two points compared with the main branch. If either check fails, the pull request is blocked, just like a failing unit test.

```python
# .github/workflows/evals.yml (excerpt)
- name: Run quick evals
  run: python -m evals.run --suite quick --out results.json
- name: Enforce thresholds
  run: python -m evals.gate results.json --min-pass 0.90 --max-drop 0.02
```

### Quick check

**The judge picks answer A when shown first, and B when B is shown first. What does that show?**

- A. A is better
- B. B is better
- C. Position bias; count it as a tie
- D. The rubric is perfect

<details><summary>Answer</summary>

**C.** An inconsistent preference is a sign of position bias, not a real win.

</details>
