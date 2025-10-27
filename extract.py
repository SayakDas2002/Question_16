import boto3
import pandas as pd
from io import StringIO

def extract_from_s3(bucket_name, object_key, aws_access_key=None, aws_secret_key=None, region="ap-south-1"):
    """
    Extracts CSV data from an S3 bucket and loads it into a pandas DataFrame.
    
    :param bucket_name: str, name of the S3 bucket
    :param object_key: str, path to the object in the bucket
    :param aws_access_key: str (optional), AWS Access Key
    :param aws_secret_key: str (optional), AWS Secret Key
    :param region: str, AWS region
    :return: pandas DataFrame
    """

    # Create S3 client (use credentials if provided, else use default profile/role)
    if aws_access_key and aws_secret_key:
        s3_client = boto3.client(
            "s3",
            aws_access_key_id=aws_access_key,
            aws_secret_access_key=aws_secret_key,
            region_name=region
        )
    else:
        s3_client = boto3.client("s3", region_name=region)

    # Get object from S3
    response = s3_client.get_object(Bucket=bucket_name, Key=object_key)

    # Read data into pandas DataFrame
    file_content = response["Body"].read().decode("utf-8")
    df = pd.read_csv(StringIO(file_content))

    return df
