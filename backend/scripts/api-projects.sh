if [[ "$@" < 1 ]]; then
  echo "Usage: ./api-projects.sh <STAGE>"
  exit 1
fi

STAGE="$1"

if [[ "$STAGE" = "Dev" ]]; then
  URL="http://127.0.0.1:3000"
else
  URL="https://cndwkr54dd.execute-api.us-east-1.amazonaws.com/$STAGE"
fi

echo "### Testing API using stage $STAGE - $URL ###"
echo ""

PROJECT='{"ID": "123", "Name": "Hello"}'
ID="123"

PROJECT_FILE="data/project.json"

bash scripts/sync-aws-s3.sh
echo ""

echo "### POST /api/project ###"
echo ""

if ! curl -d "$PROJECT" "$URL/api/project"; then
  echo "ERROR: Failed to execute API POST /api/project" >&2
  exit 1
fi
echo ""
echo ""

echo "### GET /api/project ###"
echo ""

if ! curl "$URL/api/project"; then
  echo "ERROR: Failed to execute API GET /api/project" >&2
  exit 1
fi
echo ""
echo ""

echo "### POST /api/project (from JSON file) ###"
echo ""
if ! curl -d "@$PROJECT_FILE" "$URL/api/project"; then
  echo "ERROR: Failed to execute API POST /api/project" >&2
  exit 1
fi
echo ""
echo ""

echo "### GET /api/project ###"
echo ""

if ! curl "$URL/api/project"; then
  echo "ERROR: Failed to execute API GET /api/project" >&2
  exit 1
fi
echo ""
echo ""

echo "### GET /api/project/$ID ###"
echo ""

if ! curl "$URL/api/project/$ID"; then
  echo "ERROR: Failed to execute API GET /api/project/$ID" >&2
  exit 1
fi
echo ""
echo ""

echo "### DELETE /api/project/$ID ###"
echo ""

if ! curl -X "DELETE" "$URL/api/project/$ID"; then
  echo "ERROR: Failed to execute API DELETE /api/project/$ID" >&2
  exit 1
fi
echo ""
echo ""

echo "### GET /api/project ###"
echo ""

if ! curl "$URL/api/project"; then
  echo "ERROR: Failed to execute API GET /api/project" >&2
  exit 1
fi
echo ""
echo ""
