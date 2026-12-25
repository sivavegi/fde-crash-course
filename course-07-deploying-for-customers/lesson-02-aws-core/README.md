# Lesson 2 · AWS core

Part of [Course 7: Deploying for Customers](../README.md).


### The target architecture

Here's the architecture we're aiming for. Users reach the app in a browser, after signing in with single sign-on. A load balancer in a public subnet terminates HTTPS. It forwards requests to the API containers, running on ECS Fargate in private subnets. The data, including pgvector for RAG, lives in an RDS Postgres database, also private. And the API calls Claude on Amazon Bedrock, through a private VPC endpoint.

**Users** (browser, via SSO) → **Load balancer** (public subnet, HTTPS) → **ECS Fargate** (API containers, private subnet) → **RDS Postgres** (data + pgvector, private) → **Bedrock** (Claude, via VPC endpoint)

### IAM: who can do what

IAM, identity and access management, controls who can do what in AWS. A role is an identity that a service, like your container, can assume. A policy is a JSON document listing the actions a role is allowed to perform. Grant least privilege: for example, the API can invoke Claude and read one secret, and nothing else. And avoid long-lived access keys. Containers get temporary credentials from their role automatically.

| Concept | Meaning |
| --- | --- |
| Role | an identity a service assumes |
| Policy | JSON list of allowed actions |
| Least privilege | only the actions it needs |
| No long-lived keys | tasks use roles, not access keys |

### VPC: the private network

A VPC is your own private network inside AWS. Public subnets hold only what must face the internet, like the load balancer. Private subnets hold the containers and the database, with no direct internet access. Security groups act as firewalls. For example, only the API may talk to the database, on the Postgres port. And VPC endpoints let you reach services like Bedrock and Secrets Manager without leaving AWS's network.

| Piece | Purpose |
| --- | --- |
| Public subnet | load balancer only |
| Private subnets | containers and database |
| Security groups | firewall rules per resource |
| VPC endpoints | reach AWS services privately |

### ECS, RDS and friends

And here are the services that run the app. ECR stores your Docker images. ECS Fargate runs your containers without you managing any servers. RDS gives you a managed Postgres database, with automatic backups. It supports the pgvector extension. Secrets Manager holds passwords and keys, and injects them into containers at start-up. And CloudWatch collects logs, metrics and alarms.

| Service | Role in our app |
| --- | --- |
| ECR | stores your Docker images |
| ECS Fargate | runs containers, no servers to manage |
| RDS Postgres | managed database, backups, pgvector |
| Secrets Manager | database password, API keys |
| CloudWatch | logs, metrics, alarms |

### Worked example: one request, end to end

Let's follow one request through the architecture. The browser sends an HTTPS request, with the user's token. The load balancer in the public subnet accepts it on port four four three, and forwards it. An API container in a private subnet handles it on port eight thousand. It queries Postgres in another private subnet. And it calls Claude on Bedrock through a VPC endpoint, so the traffic never crosses the public internet.

**Browser** (HTTPS request + token) → **ALB** (public subnet, port 443) → **ECS task** (private subnet, port 8000) → **RDS** (SQL over 5432, private) → **Bedrock** (via VPC endpoint)

### A least-privilege task role policy

Here's what least privilege looks like for the API's task role. It may invoke Claude, with and without streaming. But only through the one inference profile it actually uses. The placeholders stand for the real ARNs, which Terraform fills in. And it may read one secret, the database credentials, and nothing else. In practice, model access on Bedrock can also involve the underlying foundation model resources, so test the policy in a dev account, and tighten it step by step.

```python
{
  "Version": "2012-10-17",
  "Statement": [
    {"Effect": "Allow",
     "Action": ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"],
     "Resource": ["<claude-inference-profile-arn>"]},
    {"Effect": "Allow",
     "Action": ["secretsmanager:GetSecretValue"],
     "Resource": ["<loan-ops-db-secret-arn>"]}
  ]
}
```

### Security group rules

Security groups chain together, so each layer only accepts traffic from the layer in front of it. The load balancer accepts HTTPS, from the internet or only from the bank's corporate network. The API accepts traffic only from the load balancer. The database accepts connections only from the API. And the VPC endpoints accept traffic only from the API. Referencing groups instead of IP addresses keeps this correct as containers come and go.

| Group | Allows inbound |
| --- | --- |
| alb-sg | 443 from the internet (or corporate IPs) |
| api-sg | 8000 only from alb-sg |
| db-sg | 5432 only from api-sg |
| endpoints-sg | 443 only from api-sg |

### Common mistakes

Common AWS mistakes. Putting the database in a public subnet. Putting access keys in containers, instead of using task roles. Policies that allow every action, which no bank security review will accept. And plain-text secrets in task definitions. Reference them from Secrets Manager instead.

| Mistake | Fix |
| --- | --- |
| Database in a public subnet | private subnet, no public IP |
| Access keys in containers | task roles |
| "Action": "*" policies | list exact actions |
| Secrets in task definitions | Secrets Manager references |

### Costs to watch

Customers will ask what this costs to run, so know where AWS bills come from. NAT gateways charge by the hour and by the gigabyte, and often surprise people. VPC endpoints can reduce that traffic. Idle or oversized databases are a common waste. Load balancers run around the clock, even in dev. Set log retention periods, instead of keeping everything forever. And tag every resource with the project and environment, so costs can be tracked and reported.

- NAT gateways: hourly + per-GB charges add up
- Idle databases and oversized instances
- Load balancers run 24/7, even in dev
- Log retention: set it; don't keep everything forever
- Tag every resource with project and environment

### Quick check

**Which security group should be allowed to reach the database?**

- A. Anyone on the internet
- B. Only the API's security group
- C. The load balancer
- D. All VPCs

<details><summary>Answer</summary>

**B.** Each layer accepts traffic only from the layer in front of it.

</details>
