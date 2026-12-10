# IAM Security Exceptions

Author: Tariq Hussain

- Customer-managed KMS keys excluded as permitted by
  the original lab. AES256 encryption is enabled.
- Bucket access logging excluded as permitted by
  the original lab.
- LocalStack Community Edition does not enforce IAM.
  Least privilege is verified through static scanning
  and inspection of deployed policy documents.
- Account-root trust is retained from the original
  emulator-specific configuration.

## Restricted S3 object-prefix wildcard

Rule: aws-iam-no-policy-wildcards

The only remaining tfsec findings concern GetObject
and PutObject on the restricted orders/* object prefix.

Checkov: 17 passed, 0 failed, 0 skipped.

This exception is explicitly permitted by the original
laboratory instructions after least-privilege verification.

No wildcard IAM actions are granted.
No unrestricted bucket resources are granted.

Original tfsec findings are preserved in:
evidence/task2/tfsec-before-exception.txt
