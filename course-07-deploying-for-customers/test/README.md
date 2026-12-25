# Test

Answer each question before opening the answer.

## Question 1

Where should the Anthropic or database credentials go when running a container?

- A. Inside the Docker image
- B. In the Dockerfile
- C. Environment / secrets manager at run time
- D. In the Git repository

<details><summary>Answer</summary>

**C.** Images are shared and cached; secrets are injected at run time.

</details>

## Question 2

Which subnet should hold the RDS database?

- A. Public subnet
- B. Private subnet
- C. Either is fine
- D. No subnet; it's global

<details><summary>Answer</summary>

**B.** Only the load balancer faces the internet; data stays private.

</details>

## Question 3

On Bedrock, which model value is correct?

- A. claude-sonnet-5-5
- B. global.anthropic.claude-sonnet-5-5
- C. sonnet-latest
- D. anthropic/sonnet

<details><summary>Answer</summary>

**B.** Bedrock uses inference profile IDs with a prefix like global., us. or eu.

</details>

## Question 4

What does terraform plan do?

- A. Creates the resources
- B. Shows proposed changes without making them
- C. Deletes the state file
- D. Builds the Docker image

<details><summary>Answer</summary>

**B.** Plan is a preview; apply makes the changes after review.

</details>

## Question 5

Your API receives a token. What must it check?

- A. Only that it exists
- B. Signature, audience and issuer
- C. That it's base64
- D. The user's password

<details><summary>Answer</summary>

**B.** An unchecked token is just a string anyone can forge.

</details>

## Question 6

How should GitHub Actions authenticate to AWS?

- A. Long-lived access keys in secrets
- B. OIDC federation to an IAM role
- C. The root account
- D. A shared password

<details><summary>Answer</summary>

**B.** Short-lived credentials per job: nothing stored, nothing to rotate.

</details>

## Notes

Time for the test. Pause the video for each question, then press play to check your answer.
