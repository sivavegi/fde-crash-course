# Test

Answer each question before opening the answer.

## Question 1

What does print(10 / 2) show?

- A. 5
- B. 5.0
- C. 5.00
- D. 10/2

<details><summary>Answer</summary>

**B.** A single slash always returns a float.

</details>

## Question 2

What does list(range(1, 6)) return?

- A. [1, 2, 3, 4, 5, 6]
- B. [1, 2, 3, 4, 5]
- C. [0, 1, 2, 3, 4, 5]
- D. [2, 3, 4, 5, 6]

<details><summary>Answer</summary>

**B.** The stop value is never included.

</details>

## Question 3

a = [1, 2]; b = a; b.append(3). What is len(a)?

- A. 2
- B. 3
- C. 1
- D. Error

<details><summary>Answer</summary>

**B.** b = a shares the same list; use a.copy() for a real copy.

</details>

## Question 4

loan = {"id": "L-1", "amount": 500}. What is 500 in loan?

- A. True
- B. False
- C. 500
- D. KeyError

<details><summary>Answer</summary>

**B.** in on a dict checks keys, and returns a bool.

</details>

## Question 5

A function has try / else / finally and returns 42 from else. What prints first?

- A. 42
- B. The else block's prints, then finally's, then 42
- C. finally's print, then else
- D. Nothing

<details><summary>Answer</summary>

**B.** finally runs before the function actually returns.

</details>

## Question 6

What do you get if you call an async function without await?

- A. Its result
- B. A coroutine object
- C. None
- D. An error immediately

<details><summary>Answer</summary>

**B.** Use await, or asyncio.run() from a script.

</details>

## Notes

Time for the Python test. Pause the video for each question, then press play to check your answer.
