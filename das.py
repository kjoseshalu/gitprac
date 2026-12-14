import boto3

ec2 = boto3.resource('ec2', region_name='ap-south-1')

instances = ec2.create_instances(
    ImageId='ami-xxxxxxxx',
    MinCount=1,
    MaxCount=1,
    InstanceType='t2.micro',
    KeyName='my-keypair'
)

for instance in instances:
    print("Instance launched:", instance.id)