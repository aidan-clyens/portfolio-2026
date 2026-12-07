if [[ ! -f "$(pwd)/template.yaml" ]]; then
  echo "ERROR: This directory does not contain a template.yaml!" >&2
  exit 1
fi

echo "=== Validating AWS SAM App.. ==="
if ! sam validate; then
  echo "ERROR: Failed to validate" >&2
  exit 1
fi

echo "=== Building AWS SAM App... ==="
if ! sam build; then
  echo "ERROR: Failed to build" >&2
  exit 1
fi

STACK_NAME="portfolio-backend"

sam list resources --stack-name "$STACK_NAME"
sam list endpoints --stack-name "$STACK_NAME"
