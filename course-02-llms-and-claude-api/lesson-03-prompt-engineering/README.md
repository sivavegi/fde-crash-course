# Lesson 3 · Prompt engineering

Part of [Course 2: LLMs and the Claude API](../README.md).


### Be explicit

The single most important prompting skill is being explicit. Imagine a smart colleague with no context. If they'd be confused by your prompt, Claude will be too. So say who it's for, how long it should be, and what structure you want. Summarize this loan becomes: summarize for a credit committee, in five bullets, covering specific points. And say what to do, rather than what to avoid. Write two short paragraphs works better than don't use bullet points.

| Vague | Explicit |
| --- | --- |
| "Summarize this loan." | "Summarize for a credit committee |
|  |  in 5 bullets: borrower, terms, |
|  |  covenant status, risks, action." |
| "Don't use bullet points." | "Write two short paragraphs." |

### Roles, reasons and tone

A few more principles. Give a role in the system prompt. One sentence sets the vocabulary, depth and judgment. Explain why a rule exists. Don't give legal opinions, because relationship managers aren't lawyers, lets Claude handle cases the rule didn't mention. Write calm, specific instructions. Current models follow prompts closely, so shouting critical in capital letters can make them overreact. And remember, the model follows your prompt, not your intent. A one word typo, like with instead of without, really changes the output.

- Give a role: "You are a senior commercial credit analyst."
- Give the reason: a rule with "because" generalizes
- Calm, specific instructions beat ALL-CAPS warnings
- The model follows your prompt, not your intent

### XML tags and documents

XML tags help Claude separate instructions, documents, and the question. Put each document in its own tag, with a source, so answers can refer back to it. For long inputs, put the documents first, and the question at the end. That tends to work better. And try quotes first: ask Claude to copy the exact sentences it relies on before answering. It stays focused, and you can verify the quotes in code.

```python
<documents>
  <document index="1">
    <source>memo.txt</source>
    <document_content>...</document_content>
  </document>
</documents>

<instructions>Answer using only the documents. First copy the exact
sentences you rely on into <quotes> tags, then answer in <answer> tags.</instructions>

<question>Is the loan in covenant breach?</question>
```

### Few-shot examples

Few-shot means showing a few examples of exactly what you want. Use three to five relevant, varied examples, wrapped in example tags. They're the best way to teach customer-specific boundaries, like what this bank counts as high urgency. Make them diverse. If they all look alike, the model learns surface patterns instead of the real rule. And never copy your test cases into the examples, or your measurements become meaningless.

```python
<examples>
  <example>
    <email>The ACH bounced, please run it again Friday.</email>
    <label>payment_issue | normal</label>
  </example>
  <example>
    <email>I lost my job and can't pay this month.</email>
    <label>hardship | high</label>
  </example>
</examples>
```

### Thinking and prompt chaining

For harder problems, you can let Claude think before answering. With adaptive thinking, you set how hard it thinks using an effort level, rather than scripting its steps. Higher effort costs more tokens, and delays the first text. For multi-step tasks, chain prompts: one job per call. A writer drafts, a reviewer checks the draft against clear criteria, and the writer revises. Each step can be logged, checked, and given its own model.

```python
client.messages.create(...,
    thinking={"type": "adaptive"},
    output_config={"effort": "low"})   # low ... max

draft  = call(WRITER, task)
review = call(REVIEWER, f"<draft>{draft}</draft>{CRITERIA}")
final  = call(WRITER, f"<draft>{draft}</draft>{review}")
```

### Measure, don't guess

Finally, measure prompts, don't guess. Score each version on a labeled test set. For example, an email classifier scored seven out of eight zero-shot, and eight out of eight with examples. But be honest: eight cases is tiny. One case is twelve and a half points, and a single run varies. Let code check things like word counts and required fields, and use another model call to judge clarity and tone.

- Score prompt versions on a labeled test set
- Example: zero-shot 7/8 vs few-shot 8/8
- 8 cases is tiny: one case = 12.5 points
- Code checks numbers and format; an LLM checks tone

### Quick check

**What's the best way to teach a bank's own definition of "urgent"?**

- A. ALL-CAPS instructions
- B. A few diverse few-shot examples
- C. Higher temperature
- D. A longer max_tokens

<details><summary>Answer</summary>

**B.** Examples show customer-specific boundaries better than descriptions.

</details>

### Extracting tags and verifying quotes

When you ask for answers in tags, extract them in code. A regular expression pulls out the text between the answer tags, with a safe fallback if they're missing. Then verify the quotes: normalize the spacing, and check each quote really appears in the source text. This proves the quotes are real. It doesn't prove every claim was quoted, so it's one check among several.

```python
import re

m = re.search(r"<answer>(.*?)</answer>", output, re.DOTALL)
answer = m.group(1).strip() if m else ""

normalize = lambda s: " ".join(s.split())
quotes = re.findall(r"<quote>(.*?)</quote>", output, re.DOTALL)
all_real = all(normalize(q) in normalize(source_text) for q in quotes)
```

### Real bugs, real lessons

These are real bugs from prompt work, and what they teach. A CEO email included legal threats, because the prompt said with instead of without. The model follows your prompt, not your intent. A failed autopay was rated high urgency, because the bank's definition wasn't in the prompt. Examples fixed it. A draft memo cited a policy that doesn't exist. Verify citations, and use checkable criteria. And a short memo ran five hundred words. Short is vague, so count words in code.

| What happened | Lesson |
| --- | --- |
| Email included legal threats | "with" vs "without": prompt ≠ intent |
| Failed autopay rated urgent | teach boundaries with examples |
| Memo cited a fake policy 7.4 | verify citations; checkable criteria |
| "Short" memo ran 500 words | count words in code |
