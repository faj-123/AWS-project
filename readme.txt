 Overview:
This project automates the start and stop of an EC2 instance using AWS Lambda and EventBridge. It also sends real-time notifications via Amazon SNS when the instance state changes.

##  Implementation Steps
1. Launched an EC2 instance and hosted a static website using Nginx.
2. Created an SNS topic and email subscription.
3.Created IAM role for lambda.
4. Developed two Lambda functions using Python (Boto3) to:
   - Start the EC2 instance and send notification.
   - Stop the EC2 instance and send notification.
5. Configured EventBridge rules with cron schedules to trigger both Lambdas.
6. Verified notifications and website availability.

##  Key Learning
- Automated AWS resource management.
- Implemented event-driven cloud workflows.
- Enhanced cost efficiency by managing EC2 runtime.
