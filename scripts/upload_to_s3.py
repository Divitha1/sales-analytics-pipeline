import boto3

AWS_ACCESS_KEY = 'YOUR_ACCESS_KEY_HERE'
AWS_SECRET_KEY = 'YOUR_SECRET_KEY_HERE'
AWS_REGION     = 'ap-southeast-2'
BUCKET_NAME    = 'sales-analytics-divitha'

s3 = boto3.client(
    's3',
    aws_access_key_id     = AWS_ACCESS_KEY,
    aws_secret_access_key = AWS_SECRET_KEY,
    region_name           = AWS_REGION
)

# Bucket already exists, skip creation
print(f"Using bucket: {BUCKET_NAME}")

# Upload file
s3_key = 'raw/sales/2024/sales_data.csv'
s3.upload_file('data/sales_data.csv', BUCKET_NAME, s3_key)
print(f"Uploaded to s3://{BUCKET_NAME}/{s3_key}")