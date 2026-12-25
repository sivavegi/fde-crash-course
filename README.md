# AI Engineering Crash Course: Become a Forward Deployed Engineer

Companion repo for the **Easy Learn Crash Courses** video series: 57 days, 8 courses, one capstone.
Every lesson has notes, the code from the slides and practice exercises, all in a bank
loan-operations setting.

🎥 **Watch the series:** [YouTube playlist](link)  ·  Start with the [introduction video](link)

## Courses

| # | Course | Days |
| --- | --- | --- |
| 1 | [Python](course-01-python/README.md) | 1–8 |
| 2 | [LLMs and the Claude API](course-02-llms-and-claude-api/README.md) | 9–15 |
| 3 | [Tools and MCP](course-03-tools-and-mcp/README.md) | 16–22 |
| 4 | [RAG and Enterprise Data](course-04-rag-and-enterprise-data/README.md) | 23–29 |
| 5 | [Agents](course-05-agents/README.md) | 30–36 |
| 6 | [Evals and Security](course-06-evals-and-security/README.md) | 37–43 |
| 7 | [Deploying for Customers](course-07-deploying-for-customers/README.md) | 44–50 |
| 8 | [Customer Skills and Interviews](course-08-customer-skills-and-interviews/README.md) | 51–57 |

Plus the **[Loan Ops Copilot capstone](capstone/loan-ops-copilot/README.md)**, built one milestone per course.

## What's in each lesson folder

| File | What it is |
| --- | --- |
| `README.md` | Lesson notes, matching the video |
| `examples.py` | The code shown on the slides |
| `exercises.md` | Practice exercises with expected output |

Test days have the quiz with hidden answers. Build days link to a capstone milestone.

## Also here

- [`docs/python-reference.md`](docs/python-reference.md): every Python concept from Days 1–6 with examples
- [`docs/claude-api-reference.md`](docs/claude-api-reference.md): LLM and Claude API concepts from Days 9–13
- [`data/`](data/): sample loans, a credit memo, a lending policy and triage test cases used by the exercises

## Setup

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # then add your ANTHROPIC_API_KEY
```

You need Python 3.12+, a Claude API key for the hands-on parts from Course 2 onward,
and some programming experience in any language.

## Notes

- Loan IDs appear as `LN-001` in the early exercises and `L-1001` in the later lessons; both are sample data.
- API details (model names, SDK versions, parameters) reflect the docs as of December 2026. Check the
  [Claude docs](https://docs.claude.com) before relying on them.
- All data here is invented for training. The lending policy is a sample, not a real bank's policy.

## License

MIT. See [LICENSE](LICENSE).
