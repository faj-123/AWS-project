import boto3
ec2 = boto3.client('ec2')
sns = boto3.client('sns')

INSTANCE_ID = 'i-09dc79d000ef87375'
TOPIC_ARN = 'arn:aws:sns:ap-south-1:936474198549:EC2NotificationTopic'

def lambda_handler(event, context):
    ec2.start_instances(InstanceIds=[INSTANCE_ID])
    print("Starting EC2 instance:"+ INSTANCE_ID)
    waiter = ec2.get_waiter('instance_running')
    print("Waiting for instance to enter 'running' state...")
    waiter.wait(InstanceIds=[INSTANCE_ID])
    response = ec2.describe_instances(InstanceIds=[INSTANCE_ID])
    public_ip = response['Reservations'][0]['Instances'][0]['PublicIpAddress']
    message = "EC2 instance" + INSTANCE_ID + "is running.\n website: http://" + public_ip
    sns.publish(TopicArn=TOPIC_ARN, Message=message, Subject='EC2 Instance Started')
    return {'statusCode' :200 , 'body': 'EC2 Instance Started and SNS notification sent.'}