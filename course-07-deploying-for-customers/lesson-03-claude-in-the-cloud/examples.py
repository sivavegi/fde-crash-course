"""Lesson 3 · Claude in the cloud: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Same SDK, three clients
# ----------------------------------------------------------------------

from anthropic import AnthropicBedrock, AnthropicVertex, AnthropicFoundry

bedrock = AnthropicBedrock(aws_region="us-east-1")       # IAM role
vertex  = AnthropicVertex(project_id="my-project", region="global")
foundry = AnthropicFoundry(resource="my-resource",
                           azure_ad_token_provider=token_provider)

msg = bedrock.messages.create(model="global.anthropic.claude-sonnet-5-5",
                              max_tokens=1024, messages=messages)

# ----------------------------------------------------------------------
# Worked example: one client factory
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Track usage on any platform
# ----------------------------------------------------------------------

response = client.messages.create(model=MODEL, max_tokens=1024, messages=msgs)
u = response.usage
log.info("claude_call", extra={
    "platform": PLATFORM, "model": MODEL,
    "input_tokens": u.input_tokens, "output_tokens": u.output_tokens,
    "stop_reason": response.stop_reason, "feature": "policy_qa"})
