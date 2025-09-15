import json
import boto3
import time
import random
import uuid


def lambda_handler(event, context):
    client = boto3.client('kinesis')

    while True:
        data = {
            "id": str(uuid.uuid4()),  # un identificador único
            "latitude": round(random.uniform(-90, 90), 6),  # coordenadas reales
            "longitude": round(random.uniform(-180, 180), 6),
            "speed": round(random.uniform(0, 120), 2),  # km/h
            "temperature": round(random.uniform(-20, 50), 1)  # °C
        }

        response = client.put_record(
            StreamName='telemetricsDataStream',
            Data=json.dumps(data),
            PartitionKey='geoLocation'
        )

        print(response)

        ## Error forced by lambda TIMEOUT: 30secs
        time.sleep(random.random())
