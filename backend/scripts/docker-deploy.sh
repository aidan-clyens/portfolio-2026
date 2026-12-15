IMAGE="portfolio-backend"
TAG="latest"

ACCOUNT_ID="$AWS_ACCOUNT_ID"
REGION="us-east-1"
ECR_URL="$ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com"

IMAGE_FULL_NAME="$ECR_URL/$IMAGE:$TAG"

docker buildx build --platform linux/amd64 --provenance=false -t "$IMAGE_FULL_NAME" .

if ! aws ecr get-login-password --region "$REGION" | docker login --username AWS --password-stdin "$ECR_URL"; then
  echo "Error: Failed to login to AWS ECR" >&2
  exit 1
fi

aws ecr create-repository --repository-name "$IMAGE" --region "$REGION" --image-scanning-configuration scanOnPush=true --image-tag-mutability MUTABLE
aws ecr describe-repositories

docker push "$IMAGE_FULL_NAME"
