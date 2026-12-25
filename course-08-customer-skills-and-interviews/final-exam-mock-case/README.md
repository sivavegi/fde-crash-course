# Final exam + mock case

Answer each question before opening the answer.

## Question 1

What's the best first step with a customer who says "we want a chatbot"?

- A. Start building immediately
- B. Ask what problem they're trying to solve
- C. Quote a price
- D. Pick the biggest model

<details><summary>Answer</summary>

**B.** Discovery first: the real problem may not need a chatbot at all.

</details>

## Question 2

Which pilot scope is best?

- A. Automate all loan operations
- B. Assist one exception type for one team
- C. Every bank department at once
- D. No scope; stay flexible

<details><summary>Answer</summary>

**B.** One workflow, one team, one metric.

</details>

## Question 3

In a STAR answer, where should you spend most of your time?

- A. Situation
- B. Task
- C. Action
- D. Small talk

<details><summary>Answer</summary>

**C.** Action shows what you personally did.

</details>

## Question 4

Your live demo breaks in front of executives. Best move?

- A. Keep debugging for 10 minutes
- B. Switch to the recorded backup and continue
- C. End the meeting
- D. Blame the model

<details><summary>Answer</summary>

**B.** Stay calm, use the backup, keep the story moving.

</details>

## Question 5

Which retrieval issue does keyword (BM25) search fix best? (RAG review)

- A. Synonyms
- B. Exact IDs like L-1002
- C. Long documents
- D. Permissions

<details><summary>Answer</summary>

**B.** Exact identifiers are where embeddings struggle.

</details>

## Question 6

Which control most limits damage from prompt injection in an agent? (Security review)

- A. Higher temperature
- B. Human approval for writes + least privilege
- C. Longer prompts
- D. More tools

<details><summary>Answer</summary>

**B.** Assume injection sometimes works; limit what the agent can do alone.

</details>

## Notes

The final exam. Pause the video for each question, then press play to check your answer. A mock case follows.

### Mock case: try it yourself

Now, a mock case for you to practice. A credit union wants to use Claude to answer member questions about loan policies in their mobile app. Use the framework: clarify, discover, design, reduce risk, and roll out. Pause the video now, and talk it through out loud for five minutes, as if you were in the interview. When you're done, compare your answer with these points.

- "A credit union wants to use Claude to answer member questions about loan policies in their mobile app."
- Clarify → Discover → Design → De-risk → Roll out
- Pause and talk it through out loud for 5 minutes

### Mock case: strong answer points

A strong answer would include these points. Clarify the goal: reducing calls, the accuracy target, and who the users are. Design RAG over approved policy documents, with citations. No account actions at first, and a clear handoff to a human agent. Controls like redacting personal data, refusing to give financial advice, and audit logs. And a golden test set from real member questions, with a small pilot before a full launch.

- Clarify: deflect calls? accuracy target? members only?
- Design: RAG over approved policies with citations
- Safety: no account actions; escalate to a human agent
- Controls: PII redaction, refusal of advice, audit logs
- Evals: golden set from real member questions; pilot first
