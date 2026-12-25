# Lesson 5 · Regulated environments

Part of [Course 6: Evals and Security](../README.md).


### Personal data (PII)

Banks handle a lot of personal data, so start with the basics. Minimize. Send the model only the fields a task really needs. Redact or replace sensitive values, like social security numbers and account numbers, before they reach the model or the logs. Know exactly where data goes, and how long each system keeps it. Check the vendor's retention terms with your legal and procurement teams. And keep data in approved regions and cloud accounts. We'll see how in the deployment course.

- Minimize: send only the fields the task needs
- Redact or tokenize names, SSNs and account numbers
- Know where data goes and how long it's kept
- Check retention terms with your vendor and legal team
- Keep data in approved regions and accounts

### Audit: who, what, when, why

Regulators and auditors will ask how a decision was made. So record who used the system, and on whose behalf. What was asked, which sources were used, and which model and prompt version answered. What the AI proposed, and which person approved it. And when and where it happened. Keep these records tamper-evident, and for as long as your retention policy requires.

| Record | Example |
| --- | --- |
| Who | user id, role, on whose behalf |
| What | question, sources, model, prompt version |
| Decision | AI proposal + human approval |
| When / where | timestamp, system, environment |

### Model risk management

Banks manage the risk of the models they use. In April twenty twenty six, US bank regulators issued new model risk guidance, known as SR twenty six dash two, replacing the long-standing SR eleven dash seven. The new guidance places generative and agentic AI outside its formal scope, because they're new and changing quickly. But banks are still expected to govern them with their broader risk management practices. In practice, expect a model inventory, documentation, independent validation, and ongoing monitoring. Your eval results and production traces are exactly the evidence those teams will ask for.

- US banks: SR 26-2 (April 2026) replaced SR 11-7
- Generative and agentic AI are outside its formal scope
- Banks still apply their risk and governance practices
- Expect: inventory, documentation, validation, monitoring
- Your evals and traces are the evidence

### Keep people accountable

Finally, keep people accountable. Let the AI draft and recommend, but have people make decisions about credit and money. Make outcomes explainable, in plain language, with the sources behind them. Test for unfair differences in how customers are treated. And bring compliance in early. As an FDE, the fastest path to production is involving risk and compliance from week one.

- AI drafts and recommends; people decide on credit and money
- Explain outcomes in plain language, with sources
- Test for unfair differences across customer groups
- Involve compliance early, not at launch

### Map where data goes

Before launch, draw a map of where data goes. Compliance teams will ask for exactly this. It starts with what users type and upload. Your app redacts and applies permissions. Data reaches the model provider under your contract, in your chosen region. Logs and traces store redacted copies, with a set retention period. And eval datasets use approved, de-identified examples. Every arrow on this map is a question someone will ask.

**User input** (question, uploaded files) → **Your app** (redaction, permissions) → **Model provider** (per your contract and region) → **Logs and traces** (redacted, retention set) → **Eval sets** (approved, de-identified)

### Tokenizing names, then restoring them

One useful technique is tokenization. Replace names with placeholders before sending text to the model, and keep the mapping on your side. The model works with person one, never the real name. When the answer comes back, you swap the real names back in. The model never sees who the customer is, but the user still gets a natural answer.

```python
def tokenize(text, names):
    mapping = {f"[PERSON_{i}]": n for i, n in enumerate(names, 1)}
    for token, name in mapping.items():
        text = text.replace(name, token)
    return text, mapping

note = "Maria Lopez called about Maria Lopez's escrow."
safe, mapping = tokenize(note, ["Maria Lopez"])
print(safe)
for token, name in mapping.items():
    safe = safe.replace(token, name)
print("Restored:", safe)
```

Output:

```
[PERSON_1] called about [PERSON_1]'s escrow.
Restored: Maria Lopez called about Maria Lopez's escrow.
```

### Document the system

Regulated teams expect clear documentation. Describe the purpose, the users, and which decisions the system supports. List the models, prompts and versions in use. Document data sources, retention and regions. Include eval results, known limitations, and how the system is monitored. And list every control. Written this way, documentation speeds up approval instead of slowing it down.

- Purpose, users and decisions it supports
- Models, prompts and versions in use
- Data sources, retention and regions
- Eval results, known limitations, monitoring
- Controls: approvals, limits, escalation paths

### Common mistakes

Common mistakes in regulated environments. Bringing compliance in at launch. Involve them from week one. Using real personal data in test sets. Saying the AI decided. A named person approves decisions about customers. And having no retention plan for logs, traces and notes.

| Mistake | Better |
| --- | --- |
| Compliance review at launch | involve them in week one |
| Real PII in test data | approved, de-identified data |
| "The AI decided" | a named person approves |
| No retention plan | set it for every store |

### Quick check

**Who should approve a decision about a customer's credit?**

- A. The model, if confident
- B. A named person
- C. Whoever is on call
- D. Nobody; it's automated

<details><summary>Answer</summary>

**B.** AI recommends; accountable people decide.

</details>
