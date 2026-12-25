# Test

Answer each question before opening the answer.

## Question 1

Roughly how many tokens is 1,500 words?

- A. About 1,100
- B. About 2,000
- C. About 1,500
- D. About 15,000

<details><summary>Answer</summary>

**B.** Tokens ≈ words ÷ 0.75, so the token count is larger.

</details>

## Question 2

Your code does message.content[0].text and crashes with 'ThinkingBlock'. Fix?

- A. Lower temperature
- B. Filter blocks by type == "text"
- C. Raise max_tokens
- D. Remove the system prompt

<details><summary>Answer</summary>

**B.** Responses can start with thinking blocks; filter by type.

</details>

## Question 3

Which belongs in the system prompt?

- A. The user's latest question
- B. Standing role and rules
- C. The previous reply
- D. The API key

<details><summary>Answer</summary>

**B.** System prompts hold instructions that apply to the whole conversation.

</details>

## Question 4

A low temperature guarantees...

- A. No hallucinations
- B. Identical output every time
- C. More focused, consistent output
- D. Faster responses

<details><summary>Answer</summary>

**C.** It makes output consistent, not necessarily correct or identical.

</details>

## Question 5

In a Pydantic schema for structured output, what should you avoid?

- A. Nested models
- B. Literal fields
- C. A bare dict field
- D. Optional fields

<details><summary>Answer</summary>

**C.** A bare dict has no properties, so Claude can only return {}.

</details>

## Question 6

You fire 500 calls at once and get 429 errors. Best fix?

- A. Retry instantly
- B. Limit concurrency and back off
- C. Use a bigger model
- D. Remove max_tokens

<details><summary>Answer</summary>

**B.** Rate limits need fewer simultaneous calls plus backoff retries.

</details>

## Notes

Time for the test. Pause the video for each question, then press play to check your answer.
