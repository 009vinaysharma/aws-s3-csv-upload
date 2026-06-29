import boto3
from botocore.exceptions import ClientError

# S3 Client
s3 = boto3.client("s3")

# Bucket name
bucket_name = "amzn-s3-task-by-vinay-sharma-arya"

# Local CSV file
file_name = "student_test_data_with_names.csv"

# S3 me upload location
object_name = "uploads/student_test_data_with_names.csv"

try:
    s3.upload_file(file_name, bucket_name, object_name)
    print("✅ CSV uploaded successfully!")

except ClientError as e:
    print("❌ Upload failed!")
    print(e)

except FileNotFoundError:
    print("❌ student_test_data_with_names.csv file not found!")