import boto3
import random
import time

cloudwatch = boto3.client('cloudwatch', region_name='us-east-1')

def publish_custom_metrics():
    while True:
        cpu = random.randint(10, 90)
        mem = random.randint(1000, 8000)

        cloudwatch.put_metric_data(
            Namespace='CustomApp',
            MetricData=[
                {
                    'MetricName': 'CPUUtilization',
                    'Unit': 'Percent',
                    'Value': cpu
                },
                {
                    'MetricName': 'MemoryUsage',
                    'Unit': 'Megabytes',
                    'Value': mem
                }
            ]
        )
        print(f"Published CPU: {cpu}%, Memory: {mem}MB")
        time.sleep(60)

if __name__ == "__main__":
    publish_custom_metrics()
