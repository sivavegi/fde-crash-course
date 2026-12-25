# Exercises · Lesson 3 · Prompt engineering

Run each one and compare with the expected output.

Sample data for these exercises is in the repo's `data/` folder: `memo.txt`, `policy.txt` and `triage_cases.json`.

**Exercise 1 – Clear instructions + XML tags**
Put the memo and policy in `<memo>` and `<policy>` tags, documents first, question last. Ask which policy sections the memo triggers.

**Exercise 2 – Zero-shot vs few-shot eval**
Classify each message in `triage_cases.json` as `category | urgency`. Run a zero-shot prompt and a few-shot prompt (five diverse examples), score both against the expected labels, and print the failures. Then try five examples from one category only and watch what happens.

**Exercise 3 – Output format styles**
Ask the same question with a "negative" style (don't…), a "positive" style (write two short paragraphs…), and a "tagged" style (`<definition>`, `<when_granted>`). Compare the outputs.

**Exercise 4 – Draft → review → refine (`chain.py`)**
Write an exception memo for LN-002, review it in a second call against explicit criteria (covenant levels, triggered policy sections only, what's not known, a clear action, under 200 words), then refine it. Print all three steps and the word counts.
