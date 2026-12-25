# Exercises · Lesson 1 · How LLMs work

Run each one and compare with the expected output.

**Exercise 1 – Count tokens**
Estimate the tokens in a 1,500-word credit memo with the rule of thumb, then check it with the API's token counting endpoint (`client.messages.count_tokens`).

**Exercise 2 – Cost estimate**
10,000 loan files, about 4,000 input and 270 output tokens each. Using current model prices from the Claude pricing page, estimate the total cost for Haiku and for Opus.

**Exercise 3 – Stateless on purpose**
Send "My loan is LN-002." in one call, then "What's my loan ID?" in a second call without history. Then resend with the history. Explain the difference in one sentence.
