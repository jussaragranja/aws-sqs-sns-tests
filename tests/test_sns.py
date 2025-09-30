import boto3
from moto import mock_aws

@mock_aws
def test_sns_publish_to_sqs():
    sns = boto3.client('sns', region_name='us-east-1')
    sqs = boto3.resource('sqs', region_name='us-east-1')
    topic = sns.create_topic(Name='test-topic')
    queue = sqs.create_queue(QueueName='test-queue')
    queue_arn = queue.attributes['QueueArn']
    sns.subscribe(TopicArn=topic['TopicArn'], Protocol='sqs', Endpoint=queue_arn)
    sns.publish(TopicArn=topic['TopicArn'], Message='Hello, SNS!')
    messages = queue.receive_messages(MaxNumberOfMessages=1, WaitTimeSeconds=1)
    assert len(messages) == 1
    assert 'Hello, SNS!' in messages[0].body    