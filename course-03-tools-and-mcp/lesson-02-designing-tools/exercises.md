# Exercises · Lesson 2 · Designing tools

Run each one and compare with the expected output.

**Exercise 1 – Fix a weak tool**
Rewrite a tool called `query` with the description "runs a query" into a well-designed `get_loans_by_status` tool: clear name, when-to-use description, enum for status, examples in the description.

**Exercise 2 – `tool_choice`**
Try `auto`, `any`, a named tool and `none`. Note which models accept forcing a tool, and what happens with a question that doesn't need one.

**Exercise 3 – `strict: true`**
Add `strict: true` and `additionalProperties: false` to a tool schema and send inputs that would previously drift (wrong types, extra fields).

**Exercise 4 – A tool as structured output**
Define an `extract_payment` tool whose input schema is the data you want, force it, and read the structured input as your result.
