# Capstone: Loan Ops Copilot

An AI assistant for a bank's loan operations team, built one milestone per course.
Loan officers ask questions in an Angular app; a Python/FastAPI service uses Claude with tools,
retrieval and agents over the bank's loans, payments and policies. By the end it is evaluated,
secured and deployed to AWS.

```
Angular UI ──> FastAPI service ──> Claude (API / Bedrock / Vertex / Foundry)
                    │                 │
                    │                 ├── loan-ops MCP server (tools: loans, payments)
                    │                 └── policy retrieval (hybrid search + citations)
                    └── Postgres (loans, payments), eval suite, tracing
```

## Start here

`backend/` is the Day 8 service: a FastAPI loan API with Pydantic validation and tests.

```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload      # docs at http://127.0.0.1:8000/docs
pytest -q
```

> **About the front end:** the series uses Angular for the UI but doesn't teach Angular.
> Any web front end works, or you can drive the backend from FastAPI's `/docs` page.

## Milestones

Each build is an assignment: the spec and a "Done when" checklist. Build it yourself
with that course's lessons, and tick the boxes.

### Milestone 1 · Day 8: a FastAPI loan service

Here's the service, and it uses almost everything from this course. We create a FastAPI app. A Pydantic model describes and validates every loan: the id must match a pattern, and the balance can't be negative. For now, loans live in a dictionary in memory. Later in the course, this becomes a real Postgres database.

**Done when:**

- [ ] Runs with: uvicorn main:app --reload
- [ ] Interactive docs work at /docs
- [ ] Valid loans save; invalid ones get a 422
- [ ] Missing loans return a clear 404
- [ ] A small httpx script tests every endpoint

Lesson notes: [course-01-python/day-08-build](../../course-01-python/day-08-build/README.md)

### Milestone 2 · Day 15: Claude inside FastAPI

Here's the build for this course. The Angular UI gets a chat panel and a loan summary view. FastAPI exposes two endpoints: chat, and summarize. Chat streams Claude's answer, and summarize uses parse to return a typed loan summary. Every call logs its tokens and cost.

**Done when:**

- [ ] /chat streams the first words in about a second
- [ ] /summarize returns a validated LoanSummary
- [ ] Empty replies are never saved to history
- [ ] Retries, timeouts and a concurrency limit are in place
- [ ] Every call logs model, tokens and cost

Lesson notes: [course-02-llms-and-claude-api/day-15-build](../../course-02-llms-and-claude-api/day-15-build/README.md)

### Milestone 3 · Day 19: Building an MCP server

Here's a complete MCP server, using version two of the official Python SDK. You create an MCP server object, and give it a name. The tool decorator turns a normal function into a tool. The SDK builds the input schema from your type hints, and uses the docstring as the description. So write both carefully. To report a problem, raise a tool error. The client receives it as an error result, not a crash. Finally, run it with the standard I/O transport.

**Done when:**

- [ ] All tools work in MCP Inspector
- [ ] Claude Code can answer "Which loans are past due?"
- [ ] record_payment previews first and never double-posts
- [ ] Bad IDs return clear ToolError messages
- [ ] Every write is logged with who, what and when

Lesson notes: [course-03-tools-and-mcp/day-19-building-an-mcp-server](../../course-03-tools-and-mcp/day-19-building-an-mcp-server/README.md)

### Milestone 4 · Day 29: policy Q&A with citations

Here's the architecture for this build. An ingestion job chunks the policies, adds context, and embeds each chunk. The vectors go into a vector store, with metadata for sources and permissions. A FastAPI ask endpoint runs hybrid search, filtered by the user's groups, then reranks. Claude answers with citations turned on. And the Angular UI shows the answer, with clickable sources.

**Done when:**

- [ ] Answers cite policy, section and page
- [ ] Says "not found in the policies" instead of guessing
- [ ] Users never see chunks outside their groups
- [ ] Recall@20 ≥ 90% on a 30-question test set
- [ ] Every question, source and answer is logged

Lesson notes: [course-04-rag-and-enterprise-data/day-29-build](../../course-04-rag-and-enterprise-data/day-29-build/README.md)

### Milestone 5 · Day 36: exception-review agent

Here's the build. Payment exceptions arrive in a queue. For each one, an agent built with the Agent SDK investigates, using your loan tools and the collections policy. It produces a proposal: the likely cause, the evidence, and one recommended fix. A reviewer approves or rejects it in the Angular UI. Only after approval does the write happen, and every step is logged.

**Done when:**

- [ ] Read tools run freely; record_payment always needs approval
- [ ] Stops at 15 turns or $0.50 and escalates
- [ ] Proposals cite loan records and policy sections
- [ ] Notes file lets a case resume after a restart
- [ ] Correct cause on 8 of 10 past exceptions

Lesson notes: [course-05-agents/day-36-build](../../course-05-agents/day-36-build/README.md)

### Milestone 6 · Day 43: eval suite, tracing and defenses

Here's what you'll add to Loan Ops Copilot. A golden set of fifty real policy questions and exception cases. Code graders, plus a judge you've checked against your own labels. A CI gate that blocks any change that lowers the scores. OpenTelemetry tracing on every model and tool call. And defenses: injection test cases, redaction, and approvals for every write.

**Done when:**

- [ ] Eval report by tag, with sample sizes
- [ ] Judge agrees with your labels on ≥ 85% of 20 cases
- [ ] A PR that breaks citations fails CI
- [ ] Every request has a trace with cost and prompt version
- [ ] 10 injection cases: none leads to an unapproved write

Lesson notes: [course-06-evals-and-security/day-43-build](../../course-06-evals-and-security/day-43-build/README.md)

### Milestone 7 · Day 50: deploy to AWS with SSO

Here's what you'll deploy. Terraform creates the network, the container service, the database, the image repository, and the IAM roles. Your API and Angular images are built and pushed to ECR. They run on ECS Fargate, behind an HTTPS load balancer. The API calls Claude on Bedrock, using its IAM role, with no keys anywhere. And users sign in with Entra ID, where their groups control what they can see.

**Done when:**

- [ ] terraform apply builds a fresh environment from zero
- [ ] No secrets in code, images or CI settings
- [ ] Sign-in via SSO; groups limit RAG results
- [ ] A merged PR reaches staging automatically, prod after approval
- [ ] Dashboards show latency, cost and errors

Lesson notes: [course-07-deploying-for-customers/day-50-build](../../course-07-deploying-for-customers/day-50-build/README.md)

### Milestone 8 · Day 57: capstone polish, README, demo, portfolio

Here's your shipping checklist for Loan Ops Copilot. A README that explains the problem, shows an architecture diagram, and gets someone running in five minutes. A three minute demo video: problem, demo, results. Your eval report, with metrics and sample sizes. Security notes describing the controls, data handling and known limitations. And everything linked from GitHub and your portfolio site.

Lesson notes: [course-08-customer-skills-and-interviews/day-57-ship](../../course-08-customer-skills-and-interviews/day-57-ship/README.md)
