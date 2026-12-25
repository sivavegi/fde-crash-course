# Test

Answer each question before opening the answer.

## Question 1

Claude's response has stop_reason "tool_use". What should your code do next?

- A. Show the text to the user
- B. Run the requested tool and send back a tool_result
- C. Ask Claude to run the tool itself
- D. Stop the conversation

<details><summary>Answer</summary>

**B.** Claude never runs your code. You run the tool and return the result with the same tool_use_id.

</details>

## Question 2

In which message role do tool results go back to Claude?

- A. system
- B. tool
- C. user
- D. assistant

<details><summary>Answer</summary>

**C.** Tool results are tool_result blocks inside a user message. There is no tool role.

</details>

## Question 3

With strict: true, which input can still get through?

- A. A status not in the enum
- B. A string where a number is required
- C. An extra unknown field
- D. A loan_id that doesn't exist

<details><summary>Answer</summary>

**D.** strict guarantees the shape, not the meaning. Your code must still check the loan exists.

</details>

## Question 4

In MCP, which part decides when to call a tool?

- A. The model
- B. The MCP server
- C. The user, every time
- D. The transport

<details><summary>Answer</summary>

**A.** Tools are model-controlled. Resources are app-controlled, prompts are user-controlled.

</details>

## Question 5

Your MCP server will run in Azure behind a load balancer. Which transport?

- A. stdio
- B. Streamable HTTP
- C. Either works the same
- D. A shared file

<details><summary>Answer</summary>

**B.** stdio is a local child process. A shared, remote server uses Streamable HTTP.

</details>

## Question 6

A network retry calls record_payment twice. What prevents a double post?

- A. A longer description
- B. tool_choice any
- C. An idempotency key
- D. A bigger max_tokens

<details><summary>Answer</summary>

**C.** The server stores the key and returns the first result for any repeat.

</details>

## Notes

Time for a short test. For each question, pause the video, choose your answer, then press play to check it.
