# IAM Least Privilege Example (AWS-style JSON)

Real example to study: allow read-only CloudWatch logs access to one log group.
Use as a learning template - replace account/region/log-group before use.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ReadOnlyOneLogGroup",
      "Effect": "Allow",
      "Action": [
        "logs:DescribeLogGroups",
        "logs:DescribeLogStreams",
        "logs:GetLogEvents",
        "logs:FilterLogEvents"
      ],
      "Resource": [
        "arn:aws:logs:ap-south-1:123456789012:log-group:/aws/lambda/my-app:*"
      ]
    }
  ]
}
```

## Why this is better than `*`
- Limits actions to read-only log actions.
- Limits scope to one log group.
- Easy to review during incident response.

## Common mistake
Giving `logs:*` or `Resource: "*"` when only one app log group is needed.
