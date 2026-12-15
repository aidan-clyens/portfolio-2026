IMAGE="portfolio-backend"
TAG="latest"

ACCOUNT_ID="$AWS_ACCOUNT_ID"
REGION="us-east-1"
ECR_URL="$ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com"

IMAGE_FULL_NAME="$ECR_URL/$IMAGE:$TAG"
CONTAINER_NAME="portfolio-backend"

docker buildx build --platform linux/amd64 --provenance=false -t "$IMAGE_FULL_NAME" .
docker run -it --rm --platform linux/amd64 -p 9000:8080 --name "$CONTAINER_NAME" "$IMAGE_FULL_NAME"

docker container stop "$CONTAINER_NAME"
