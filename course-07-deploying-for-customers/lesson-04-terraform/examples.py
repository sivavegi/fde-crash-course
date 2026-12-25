"""Lesson 4 · Terraform: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Terraform building blocks
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Worked example: project layout
# ----------------------------------------------------------------------

infra/
  modules/
    network/      # VPC, subnets, endpoints
    app/          # ECR, ECS service, ALB, task role
    database/     # RDS Postgres, security group
  envs/
    dev/main.tf   # module calls with dev sizes
    prod/main.tf  # same modules, prod sizes

# ----------------------------------------------------------------------
# Remote state
# ----------------------------------------------------------------------

terraform {
  backend "s3" {
    bucket       = "loan-ops-terraform-state"
    key          = "prod/terraform.tfstate"
    region       = "us-east-1"
    encrypt      = true
    use_lockfile = true      # S3-native state locking
  }
}

# ----------------------------------------------------------------------
# Reading a plan
# ----------------------------------------------------------------------

  + aws_ecr_repository.api                  will be created
  ~ aws_ecs_service.api                     will be updated in-place
        desired_count: 2 -> 3
-/+ aws_db_instance.main                    must be replaced
        engine_version: "15" -> "16" (forces replacement)

Plan: 1 to add, 1 to change, 1 to destroy.

# ----------------------------------------------------------------------
# Variables per environment
# ----------------------------------------------------------------------

# variables.tf
variable "api_task_count" { type = number }
variable "db_instance_class" { type = string }

# envs/dev.tfvars
api_task_count    = 1
db_instance_class = "db.t4g.medium"

# envs/prod.tfvars
api_task_count    = 3
db_instance_class = "db.r6g.large"
