import boto3
from botocore.exceptions import ClientError
import argparse

client = boto3.client("ec2", region_name="us-east-1")
parse = argparse.ArgumentParser(description="manejo de instancias ec2 aws")
parse.add_argument("--stop")
parse.add_argument("--start")
parse.add_argument("--list")
args = parse.parse_args()

def list_instances():
    response = client.describe_instances()
    instances = []
    try:
        for reservation in response["Reservations"]:
            for instance in reservation["Instances"]: 
                instancia = instance["InstanceId"]
                state = instance["State"]["Name"]
                print(f"instancia id: {instancia}, y su estado: {state}")
                instances.append({
                    "id":instancia,
                    "status": state
                    })
        return instances
    except ClientError as error:
        print(error)
        return []
    
            
def ec2_start(id):
    try:
        client.start_instances(InstanceIds=[id])
    except ClientError as e:
        print(e)

def start_instances():
    instances = list_instances()
    try:
        for i in instances:
            id= i["id"]
            if i["status"]=='stopped':
                ec2_start(id)
                print("se inicio instancia") 
    except ClientError as e:
        print(f"error al iniciar la instancia {e}")


def stop_instances():
    instances = list_instances()
    try:
        for i in instances:
            id= i["id"]
            if i["status"]=='running':
                stop_instance(id)
                print("se detuvo instancia") 
    except ClientError as e:
        print(f"error al detener la instancia {e}")



def stop_instance(id):
    try:
        client.stop_instances(InstanceIds=[id])
        print("se detuvo instancia") 
    except ClientError as e:
        print(f"error al detener la instancia {e}")

def opcions():
    if args.stop:
        stop_instances()
    elif args.list:
        list_instances()
    elif args.start:
        start_instances()



if __name__=="__main__":
    opcions()