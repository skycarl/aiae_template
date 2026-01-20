#!/bin/bash
set -e

echo "Bootstrapping LocalStack resources..."

# Create DynamoDB table
awslocal dynamodb create-table \
    --table-name items \
    --attribute-definitions \
        AttributeName=PK,AttributeType=S \
        AttributeName=SK,AttributeType=S \
    --key-schema \
        AttributeName=PK,KeyType=HASH \
        AttributeName=SK,KeyType=RANGE \
    --billing-mode PAY_PER_REQUEST \
    --region us-west-2

echo "Created DynamoDB table: items"

# Create S3 bucket
awslocal s3 mb s3://artifacts --region us-west-2

echo "Created S3 bucket: artifacts"

echo "LocalStack bootstrap complete!"
