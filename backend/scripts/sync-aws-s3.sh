BUCKET_NAME="portfolio-backend-data"
BUCKET_PATH="s3://$BUCKET_NAME"
REGION="us-east-1"
DATA_PATH="data"

if ! aws s3 ls "$BUCKET_PATH" >/dev/null ; then
  echo "$BUCKET_NAME does not exist. Creating..."
  aws s3api create-bucket \
      --bucket "$BUCKET_NAME" \
      --region "$REGION"

  echo "Created $BUCKET_NAME S3 bucket in region $REGION"
fi

if ! aws s3 ls "$BUCKET_PATH" --recursive; then
  echo "Error: Failed to created S3 bucket $BUCKET_NAME" >&2
  exit 1
fi

if ! aws s3 sync "$DATA_PATH" "$BUCKET_PATH"/data ; then
  echo "Error: Failed to sync $DATA_PATH with $BUCKET_PATH" >%2
  exit 1
fi

echo "Synced '$DATA_PATH' with AWS S3 bucket '$BUCKET_PATH'"

# aws s3api delete-bucket \
#     --bucket "$BUCKET_NAME"
