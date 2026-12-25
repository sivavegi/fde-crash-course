"""Lesson 5 · Text-to-SQL: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Text-to-SQL, safely
# ----------------------------------------------------------------------

SYSTEM = f"""Write one read-only SQL query for this schema.
{SCHEMA_DESCRIPTION}
Return only SQL."""

sql = ask_claude(SYSTEM, question)
check_is_single_select(sql)            # reject INSERT, UPDATE, DELETE, ;
rows = run(sql, role="readonly_reporting", timeout_s=10, max_rows=1000)
answer = ask_claude("Explain these results", question, rows)

# ----------------------------------------------------------------------
# Worked example: question to SQL
# ----------------------------------------------------------------------

-- Schema given to Claude
-- loans(loan_id, borrower, balance, status, branch)

-- Question: "Total past-due balance by branch?"
SELECT branch, SUM(balance) AS past_due_total
FROM loans
WHERE status LIKE '%past_due%'
GROUP BY branch
ORDER BY past_due_total DESC
LIMIT 100;
