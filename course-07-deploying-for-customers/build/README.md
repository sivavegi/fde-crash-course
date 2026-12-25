# Build

Part of [Course 7: Deploying for Customers](../README.md).

The build: deploy Loan Ops Copilot to AWS, with single sign-on.

### What you'll deploy

Here's what you'll deploy. Terraform creates the network, the container service, the database, the image repository, and the IAM roles. Your API and Angular images are built and pushed to ECR. They run on ECS Fargate, behind an HTTPS load balancer. The API calls Claude on Bedrock, using its IAM role, with no keys anywhere. And users sign in with Entra ID, where their groups control what they can see.

**Terraform** (VPC, ECS, RDS, ECR, IAM) → **Images** (API + Angular, in ECR) → **ECS Fargate** (behind HTTPS ALB) → **Bedrock** (Claude via IAM role) → **Entra ID SSO** (groups drive permissions)

### Done when...

You're done when these are true. Terraform can build a fresh environment from nothing. There are no secrets in code, images or CI settings. Users sign in with SSO, and their groups limit what RAG can return. A merged pull request reaches staging automatically, and production after approval. And dashboards show latency, cost and errors. That's the end of the deployment course. Great work, and see you in the final course, on customer skills and interviews!

- terraform apply builds a fresh environment from zero
- No secrets in code, images or CI settings
- Sign-in via SSO; groups limit RAG results
- A merged PR reaches staging automatically, prod after approval
- Dashboards show latency, cost and errors


---

This build adds to the capstone. See [capstone/loan-ops-copilot](../../capstone/loan-ops-copilot/README.md).
