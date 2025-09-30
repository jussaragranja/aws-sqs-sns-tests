import boto3
from moto import mock_aws

@mock_aws
def test_send_and_receive_message():
    sqs = boto3.resource('sqs', region_name='us-east-1')
    queue = sqs.create_queue(QueueName='test-queue')
    queue.send_message(MessageBody='Hello, SQS!')
    messages = queue.receive_messages(MaxNumberOfMessages=1)
    assert len(messages) == 1
    assert messages[0].body == 'Hello, SQS!'