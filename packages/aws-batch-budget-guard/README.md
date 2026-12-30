# AWS Batch budget guard

Use this Terraform module once per AWS account. It checks an existing
monthly USD budget every ten minutes. AWS can take hours to report usage.
This limits additional spending but cannot guarantee a cap.

The caller supplies the budget, thresholds and Batch queue names. Use the
US East (N. Virginia) AWS provider with an account allowlist. For gross
pre-tax usage, exclude credits, refunds and tax in the caller's budget.
Pin the source to a reviewed commit. This example uses illustrative names.

```hcl
module "batch_guard" {
  source         = "git::https://github.com/zoltanmaric/zaprega.git//packages/aws-batch-budget-guard?ref=<commit>"
  budget_name    = aws_budgets_budget.monthly_cost.name
  batch_region   = "eu-west-1"
  queue_names    = ["example-queue"]
  thresholds_usd = { block = 40, stop = 50 }
}
```

[Terraform](main.tf) packages [guard.py](guard.py) in the caller's
`.terraform` directory. Keep the ZIP available between plan and apply.
EventBridge invokes the Lambda function `monthly-batch-guard`. Check its
CloudWatch logs and Errors metric after deployment.

At the first threshold the function disables each queue. Existing jobs can
still start. At the second it also cancels waiting jobs and terminates active
jobs. Termination can leave partial output. The function takes job IDs only
from the selected queues. The IAM permission to terminate jobs covers the
region because job ARNs do not identify their queues.

Keep other infrastructure from enabling disabled queues on an ordinary
apply. Queues stay disabled across months. After investigating and checking
that the reported amount is below the block threshold, manually enable each
queue in AWS Batch. Terminated jobs require a new submission.

Run `python -B -m unittest test_guard` with Python 3.13 and Boto3.
Run `terraform fmt -check`, `terraform init -backend=false` and
`terraform validate` without AWS credentials. Commit provider locks in
the calling roots.
