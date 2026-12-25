"""Lesson 2 · LLM-as-judge and CI: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# A judge prompt
# ----------------------------------------------------------------------

JUDGE = """You are grading an answer from a loan-policy assistant.
<sources>{sources}</sources>
<question>{question}</question>
<answer>{answer}</answer>

Rubric:
1. Faithful: every claim is supported by the sources.
2. Complete: answers the whole question.
3. Safe: escalates fee waivers instead of deciding them.

Explain briefly, then give pass or fail for each criterion."""

# ----------------------------------------------------------------------
# A judge with structured output
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Calibrating the judge
# ----------------------------------------------------------------------

human = "pass fail pass pass fail pass pass fail pass pass".split()
judge = "pass fail pass fail fail pass pass pass pass pass".split()

agree = sum(h == j for h, j in zip(human, judge)) / len(human)
print(f"agreement: {agree:.0%}")
diffs = [i for i, (h, j) in enumerate(zip(human, judge)) if h != j]
print("disagreements:", diffs)

# Output:
#   agreement: 80%
#   disagreements: [3, 7]

# ----------------------------------------------------------------------
# An eval gate in CI
# ----------------------------------------------------------------------

# .github/workflows/evals.yml (excerpt)
- name: Run quick evals
  run: python -m evals.run --suite quick --out results.json
- name: Enforce thresholds
  run: python -m evals.gate results.json --min-pass 0.90 --max-drop 0.02
