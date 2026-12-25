# Lesson 4 · Terraform

Part of [Course 7: Deploying for Customers](../README.md).


### Infrastructure as code

Infrastructure as code means describing your cloud setup in files, instead of clicking around a console. Those files are reviewed in pull requests, just like application code. You can recreate exactly the same setup for development, staging and production. And banks usually require it, because it gives them change control and an audit trail. Terraform is the most widely used tool for this.

- Describe infrastructure in files, not console clicks
- Reviewed in pull requests like any code
- Same setup for dev, staging and production
- Banks require it for change control and audit

### Terraform building blocks

Here are the building blocks. Variables let you reuse the same code for each environment. A resource describes one piece of infrastructure, like an image repository. Resources can refer to each other. Here, a policy lets the API's role invoke Claude, but only for the specific model profiles listed. And outputs expose useful values, like the repository address, to other tools.

```python
variable "env" { type = string }

resource "aws_ecr_repository" "api" {
  name = "loan-ops-api-${var.env}"
}

resource "aws_iam_role_policy" "invoke_claude" {
  role   = aws_iam_role.api_task.id
  policy = jsonencode({
    Version   = "2012-10-17"
    Statement = [{ Effect = "Allow", Action = ["bedrock:InvokeModel"],
                   Resource = var.claude_profile_arns }]
  })
}

output "repo_url" { value = aws_ecr_repository.api.repository_url }
```

### The workflow

The Terraform workflow has four steps. Init downloads the providers, like the AWS plugin. Plan shows exactly what will be created, changed or destroyed. Nothing happens yet. The plan is attached to the pull request, and someone reviews it. Only after approval does apply make the changes.

**terraform init** (download providers) → **terraform plan** (preview every change) → **Review** (plan attached to the PR) → **terraform apply** (make the changes)

### State and safety

A few things about state and safety. Terraform keeps a state file, which records what it has created. Store it remotely, for example in S3, with locking, so two people can't apply changes at the same time. After that, don't change resources by hand, or Terraform's view of the world drifts from reality. Use modules to reuse patterns, and pin your provider versions. And read every destroy in a plan twice. A replaced database is a very bad day.

- State file: Terraform's record of what exists
- Store state remotely (e.g. S3) with locking
- Never edit cloud resources by hand afterwards
- Use modules to reuse patterns; pin provider versions
- Read every "destroy" in a plan twice

### Worked example: project layout

Here's a common way to organize Terraform. Modules hold reusable building blocks: the network, the application, and the database. Each environment has its own small configuration that calls the same modules, with different sizes and settings. Dev might use one small container, and production three larger ones, but the structure is identical. That's how you avoid the classic problem: it worked in dev, but production was set up differently.

```python
infra/
  modules/
    network/      # VPC, subnets, endpoints
    app/          # ECR, ECS service, ALB, task role
    database/     # RDS Postgres, security group
  envs/
    dev/main.tf   # module calls with dev sizes
    prod/main.tf  # same modules, prod sizes
```

### Remote state

Production state belongs in a remote backend, not on a laptop. This configuration stores state in an S3 bucket, encrypted. Each environment uses its own key, so dev and prod never collide. Use lockfile turns on state locking in S3, so two people can't apply changes at the same time. Treat the state file as sensitive. It can contain resource details and even secrets.

```python
terraform {
  backend "s3" {
    bucket       = "loan-ops-terraform-state"
    key          = "prod/terraform.tfstate"
    region       = "us-east-1"
    encrypt      = true
    use_lockfile = true      # S3-native state locking
  }
}
```

### Reading a plan

Learning to read a plan is an essential skill. A plus sign means a new resource will be created. A tilde means an existing resource will be updated in place, here scaling from two containers to three. And minus slash plus means a resource will be destroyed and recreated. On a database, that line should stop you cold. Always read the summary at the bottom, and investigate any destroy before approving.

```python
  + aws_ecr_repository.api                  will be created
  ~ aws_ecs_service.api                     will be updated in-place
        desired_count: 2 -> 3
-/+ aws_db_instance.main                    must be replaced
        engine_version: "15" -> "16" (forces replacement)

Plan: 1 to add, 1 to change, 1 to destroy.
```

### Common mistakes

Common Terraform mistakes. Keeping state on a laptop. Making console changes after Terraform created resources, which causes drift. Applying without a reviewed plan. And committing secrets in Terraform files. Use a secrets manager instead.

| Mistake | Fix |
| --- | --- |
| State on a laptop | remote backend with locking |
| Console edits after apply | change code, then apply |
| Apply without review | plan attached to every PR |
| Secrets in .tf files | secrets manager + variables |

### Variables per environment

Variables are how one set of Terraform code serves every environment. You declare variables once, like how many API containers to run, and the database size. Each environment gets its own values file. Dev runs one small container and a small database. Production runs three, with a bigger database. You choose the file with the var file option when you run plan and apply.

```python
# variables.tf
variable "api_task_count" { type = number }
variable "db_instance_class" { type = string }

# envs/dev.tfvars
api_task_count    = 1
db_instance_class = "db.t4g.medium"

# envs/prod.tfvars
api_task_count    = 3
db_instance_class = "db.r6g.large"
```

### Quick check

**A plan shows "-/+ aws_db_instance.main must be replaced". What should you do?**

- A. Apply immediately
- B. Stop and investigate before approving
- C. Ignore it
- D. Delete the state

<details><summary>Answer</summary>

**B.** Replacement destroys the old database; understand why first.

</details>
