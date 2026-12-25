"""Lesson 2 · AWS core: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# A least-privilege task role policy
# ----------------------------------------------------------------------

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
