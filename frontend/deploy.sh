DOMAIN_BUCKET="aidanclyens.com"
SUBDOMAIN_BUCKET="www.aidanclyens.com"
REGION="us-east-1"
DATA_PATH="dist/portfolio/browser"

aws s3api create-bucket \
              --bucket "$DOMAIN_BUCKET" \
              --region "$REGION"

aws s3api create-bucket \
              --bucket "$SUBDOMAIN_BUCKET" \
              --region "$REGION"

aws s3 ls

ng build

if ! aws s3 sync "$DATA_PATH" "s3://$DOMAIN_BUCKET/" ; then
  echo "Error: Failed to sync $DATA_PATH with $DOMAIN_BUCKET" >%2
  exit 1
fi

aws s3 website "s3://$DOMAIN_BUCKET/" \
  --index-document index.html
