# Lesson 5 · Text-to-SQL

Part of [Course 4: RAG and Enterprise Data](../README.md).


### Pick the right tool

RAG isn't the answer to every question. For questions about what documents say, RAG is a great fit. But for numbers, like the total past due balance, you need exact math over all the rows. That's a database query, not RAG. For a lookup of one record, a simple tool is faster and more reliable. And if the content is small enough, skip retrieval and put it all in the prompt.

| Question | Best approach |
| --- | --- |
| "What does policy 4.2 say?" | RAG over documents |
| "Total past-due balance?" | SQL: exact math |
| "Status of loan L-1002?" | a get_loan tool |
| A 30-page handbook | put it all in the prompt |

### Text-to-SQL, safely

With text to SQL, Claude writes a database query from a plain English question. Give it a clear description of the tables and columns. Then check the SQL before running it. Allow only a single select statement. Run it with a read-only database role, a timeout, and a row limit. Finally, Claude explains the results in plain language.

```python
SYSTEM = f"""Write one read-only SQL query for this schema.
{SCHEMA_DESCRIPTION}
Return only SQL."""

sql = ask_claude(SYSTEM, question)
check_is_single_select(sql)            # reject INSERT, UPDATE, DELETE, ;
rows = run(sql, role="readonly_reporting", timeout_s=10, max_rows=1000)
answer = ask_claude("Explain these results", question, rows)
```

### Safer than free-form SQL

For a bank, even safer options exist. Often the best choice is a set of tools with parameters, like past due total as of a date. Claude picks the tool, and your code owns the SQL. If you do allow free-form SQL, point it at a reporting view, not the raw tables. Always use a read-only role, row limits and timeouts. And for numbers that matter, show the SQL alongside the answer, so someone can verify it.

- Prefer tools with parameters: past_due_total(as_of)
- Use a reporting view, not raw tables
- Read-only role, row limits, timeouts
- Show the SQL to the user for important numbers

### Worked example: question to SQL

Here's text to SQL in action. Claude sees a description of the loans table and its columns. The question is: what's the total past due balance by branch? Claude writes a grouped query, with a sum, a filter on status, and a limit. Your code checks that it's a single read-only select before running it.

```python
-- Schema given to Claude
-- loans(loan_id, borrower, balance, status, branch)

-- Question: "Total past-due balance by branch?"
SELECT branch, SUM(balance) AS past_due_total
FROM loans
WHERE status LIKE '%past_due%'
GROUP BY branch
ORDER BY past_due_total DESC
LIMIT 100;
```

### Validating generated SQL

Generated SQL must be validated like any untrusted input. Parse it with a real SQL parser. Simple text checks are easy to fool. Allow exactly one select statement. Allow only specific tables or views. Always add a limit and a timeout. And run it with a read-only role, so even if every other check failed, nothing can be changed.

| Check | Why |
| --- | --- |
| Parse it with a SQL parser | regex checks are easy to fool |
| Only one SELECT statement | no writes, no stacked queries |
| Only allowed tables/views | no peeking at other data |
| Add LIMIT and a timeout | no runaway queries |
| Read-only database role | the last line of defense |

### One assistant, several data paths

In a real assistant, you combine these approaches. The user asks anything, and Claude chooses the right tool, using the tool descriptions from the tools course. Policy questions go to a search tool that uses RAG with citations. Number questions go to a safe SQL tool. And single loan lookups go to get loan. That's exactly how Loan Ops Copilot will work.

**Question** (from the user) → **Claude routes** (picks a tool) → **search_policies** (RAG with citations) → **past_due_total** (safe SQL tool) → **get_loan** (single record)

### When RAG is the wrong tool

So, when is RAG the wrong choice? When the question needs counting, summing or ranking across all records. Retrieval only sees a few chunks. When you need an exact record by its id. Use a direct lookup. When the content is small enough to fit in the prompt. And when data changes constantly, like balances. Read it live from the source system instead of an index that might be hours old.

- Counting, summing, ranking across all records
- Exact lookups by ID
- Small documents that fit in the prompt
- Fast-changing data better read live from the source

### Explaining numbers to users

When an assistant gives numbers, how you present them matters. Always show when the data was taken, so nobody mistakes yesterday's numbers for today's. State the units and filters, like active loans, in US dollars. Offer the SQL, or a link to the report, so someone can verify it. Before launch, reconcile the assistant's numbers with the bank's official reports. And never let the model do arithmetic in its head. The database computes; Claude explains.

- Show the as-of date and time of the data
- State units and filters: "active loans, USD"
- Offer the SQL or report link for verification
- Reconcile with official reports before launch
- Never let the model do the arithmetic itself

### Quick check

**Why run generated SQL with a read-only database role?**

- A. It's faster
- B. Even if checks fail, nothing can be changed
- C. It returns more rows
- D. Claude requires it

<details><summary>Answer</summary>

**B.** Defense in depth: the role is the last line of protection.

</details>
