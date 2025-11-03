import boto3
ec2 = boto3.client('ec2')
sns = boto3.client('sns')

INSTANCE_ID = 'i-09dc79d000ef87375'
TOPIC_ARN = 'arn:aws:sns:ap-south-1:936474198549:EC2NotificationTopic'

def lambda_handler(event, context):
    ec2.stop_instances(InstanceIds=[INSTANCE_ID])
    print("Stopping EC2 instance:"+ INSTANCE_ID)
    message = "EC2 instance" + INSTANCE_ID + "is stopped"
    sns.publish(TopicArn=TOPIC_ARN, Message=message, Subject='EC2 Instance Stopped')
    return {'statusCode' :200 , 'body': 'EC2 Instance Stopped and SNS notification sent.'}
