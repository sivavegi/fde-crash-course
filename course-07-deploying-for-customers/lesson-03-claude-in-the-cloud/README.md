# Lesson 3 · Claude in the cloud

Part of [Course 7: Deploying for Customers](../README.md).


### Why customers use their own cloud

Many enterprises won't call the Claude API directly. They'll use Claude through the cloud they already have. It bills through their existing cloud contract. Data stays inside their own cloud account, and in the regions they choose. It plugs into the security controls they already trust. And it's usually much faster to get approved. As an FDE, you need to be comfortable with all three platforms.

- Billing through an existing cloud contract
- Data stays in their account and chosen region
- Existing security: IAM, private networking, logging
- Faster approval from procurement and security

### Same SDK, three clients

The good news: it's the same Anthropic Python SDK, with a different client for each cloud. Anthropic Bedrock uses your AWS credentials, which in production come from the container's IAM role. Anthropic Vertex uses Google application default credentials. Anthropic Foundry can use a Microsoft Entra ID token. After that, messages.create works the same way, with the same tools, streaming, and structured output.

```python
from anthropic import AnthropicBedrock, AnthropicVertex, AnthropicFoundry

bedrock = AnthropicBedrock(aws_region="us-east-1")       # IAM role
vertex  = AnthropicVertex(project_id="my-project", region="global")
foundry = AnthropicFoundry(resource="my-resource",
                           azure_ad_token_provider=token_provider)

msg = bedrock.messages.create(model="global.anthropic.claude-sonnet-5-5",
                              max_tokens=1024, messages=messages)
```

### Model IDs and regions

The main difference is how you name the model. On the Claude API, it's the plain model id. On Bedrock, you use an inference profile, with a prefix like global, or us, or eu. On Vertex AI, it's the model id, and you choose a global or regional endpoint. On Foundry, you pass your deployment name. One more detail: on recent models, regional endpoints on Bedrock and Vertex cost about ten percent more than global ones, so choose them when you need data residency.

| Platform | Example model value |
| --- | --- |
| Claude API | claude-sonnet-5-5 |
| Bedrock | global.anthropic.claude-sonnet-5-5 |
| Vertex AI | claude-sonnet-5-5   (region="global") |
| Foundry | your deployment name |

### Practical rules

Some practical rules. Grant only the permissions needed to invoke models. Not every Claude API feature is available on every platform. For example, some server-side tools aren't on Bedrock, so check the docs before you design around one. Hide the client behind one small module, so switching clouds is a configuration change. Keep model ids and regions in configuration, not in code. And request model access in the customer's account early, because approvals can take days.

- Grant only invoke permissions (e.g. bedrock:InvokeModel)
- Some API features differ by platform: check the docs
- Put the client behind one small module in your app
- Model IDs and regions live in configuration
- Request model access early: approvals take time

### Worked example: one client factory

Here's the pattern that makes switching clouds painless. One small function reads the platform from configuration, and builds the right client. The model id also comes from configuration, because it's written differently on each platform. The rest of the application just uses client and model, and never knows which cloud it's on. When a new customer runs on a different cloud, you change environment variables, not code.

```python
import os
from anthropic import Anthropic, AnthropicBedrock, AnthropicVertex

def make_client():
    platform = os.environ["CLAUDE_PLATFORM"]          # api | bedrock | vertex
    if platform == "bedrock":
        return AnthropicBedrock(aws_region=os.environ["AWS_REGION"])
    if platform == "vertex":
        return AnthropicVertex(project_id=os.environ["GCP_PROJECT"], region="global")
    return Anthropic()

client, MODEL = make_client(), os.environ["CLAUDE_MODEL"]
```

### Which platform?

Which platform should you use? Usually, the customer's existing cloud decides. A customer on AWS will usually want Bedrock. On Google Cloud, Vertex AI. On Azure, Microsoft Foundry. With no preference, the Claude API directly is simplest. And if the design depends on a specific feature, confirm it's available on that platform first.

| Customer situation | Usually |
| --- | --- |
| Runs on AWS | Amazon Bedrock |
| Runs on Google Cloud | Vertex AI |
| Runs on Azure / Microsoft | Microsoft Foundry |
| No cloud preference | Claude API directly |
| Needs a specific feature | check it's available there |

### Quotas, throughput and resilience

Production traffic brings capacity questions. Check the account's quotas early, and request increases well before launch. They're not instant. Handle rate limit and overload errors with retries and backoff, as you learned in the Claude API course. Global endpoints generally help with capacity, while regional ones help with data residency. Choose based on the customer's requirements. And load test with realistic traffic before go-live, so you find limits before users do.

- Check quotas early; request increases before launch
- Handle 429 and overload errors with retries and backoff
- Global endpoints help with capacity; regional ones with residency
- Load-test with realistic traffic before go-live

### Common mistakes

Common mistakes on cloud platforms. Hard-coding model ids, which differ by platform and change over time. Using static keys where the cloud's own identity would work. Assuming every Claude API feature exists on every platform. And requesting quota increases on launch day.

| Mistake | Fix |
| --- | --- |
| Model IDs hard-coded | configuration per environment |
| API keys where roles work | IAM role / ADC / Entra ID |
| Assuming every feature exists | check platform docs |
| Quota request at launch | request in week one |

### Track usage on any platform

Whatever the platform, track usage from your own application. Every response includes token counts in its usage field. Log them with the platform, the model, the stop reason, and which feature made the call. Now you can answer questions like which feature costs the most, on any cloud. The cloud's own billing tools are useful too, but your logs connect cost directly to features and users.

```python
response = client.messages.create(model=MODEL, max_tokens=1024, messages=msgs)
u = response.usage
log.info("claude_call", extra={
    "platform": PLATFORM, "model": MODEL,
    "input_tokens": u.input_tokens, "output_tokens": u.output_tokens,
    "stop_reason": response.stop_reason, "feature": "policy_qa"})
```

### Quick check

**Your app must move from Bedrock to Vertex AI. What should need to change?**

- A. Most of the code
- B. Only configuration (platform, model, project)
- C. The prompts
- D. The database

<details><summary>Answer</summary>

**B.** A small client factory + config keeps the app cloud-agnostic.

</details>
