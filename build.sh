MODEL_NAME="project"

OUTPUT_DIR="$(pwd)/shared/build"
FRONTEND_OUTPUT_DIR="$(pwd)/frontend/src/shared"
BACKEND_OUTPUT_DIR="$(pwd)/backend/lambda_handler/shared"

### Generate shared data ###

pushd shared
if ! .venv/bin/python generate.py generate --output "$OUTPUT_DIR"; then
  echo "Error: Failed to generate shared models in $OUTPUT_DIR" >&2
  exit 1
fi
cp "models/$MODEL_NAME.py" "$OUTPUT_DIR"
popd

echo "Generated shared models in $OUTPUT_DIR"
ls -l "$OUTPUT_DIR"

### Copy to frontend ###

if [[ ! -d "$FRONTEND_OUTPUT_DIR" ]]; then
  mkdir -p "$FRONTEND_OUTPUT_DIR"
fi

path="$OUTPUT_DIR/$MODEL_NAME.ts"
if ! cp "$path" "$FRONTEND_OUTPUT_DIR"; then
  echo "Error: Failed to copy $path to $FRONTEND_OUTPUT_DIR"
  exit 1
fi
echo "Copied '$path' to '$FRONTEND_OUTPUT_DIR'"

### Copy to backend ###

if [[ ! -d "$BACKEND_OUTPUT_DIR" ]]; then
  mkdir -p "$BACKEND_OUTPUT_DIR"
fi

path="$OUTPUT_DIR/$MODEL_NAME.py"
if ! cp "$path" "$BACKEND_OUTPUT_DIR"; then
  echo "Error: Failed to copy $path to $BACKEND_OUTPUT_DIR"
  exit 1
fi
touch "$BACKEND_OUTPUT_DIR/__init__.py"
echo "Copied '$path' to '$BACKEND_OUTPUT_DIR'"

### Build Angular frontend ###

echo "Building Angular frontend..."
pushd frontend
npm install
ng build
popd
echo "Built Angular frontend!"

### Build AWS SAM backend ###

echo "Building AWS SAM backend..."
pushd backend
bash "scripts/sam-build.sh"
popd
echo "Built AWS SAM backend!"

