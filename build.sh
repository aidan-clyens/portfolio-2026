PROJECT_PATH="shared/models/project.py"

GEN_DIR="gen"
GEN_PROJECT_PATH="$GEN_DIR/project.ts"

FRONTEND_GEN_DIR="frontend/src/gen"
FRONTEND_GEN_PROJECT_PATH="$FRONTEND_GEN_DIR/project.ts"

BACKEND_GEN_DIR="backend/src/gen"
BACKEND_GEN_PROJECT_PATH="$BACKEND_GEN_DIR/project.py"

### Generate shared data ###

if ! .venv/bin/python shared/generate.py generate; then
  echo "Error: Failed to generate $GEN_PROJECT_PATH" >&2
  exit 1
fi

if [[ ! -f "$GEN_PROJECT_PATH" ]]; then
  echo "Error: Failed to generate $GEN_PROJECT_PATH" >&2
  exit 1
fi
echo "Generated $GEN_PROJECT_PATH"

### Copy to frontend ###

if [[ ! -d "$FRONTEND_GEN_DIR" ]]; then
  mkdir -p "$FRONTEND_GEN_DIR"
fi

if [[ -f "$FRONTEND_GEN_PROJECT_PATH" ]]; then
  rm -f "$FRONTEND_GEN_PROJECT_PATH"
fi

if ! cp "$GEN_PROJECT_PATH" "$FRONTEND_GEN_DIR"; then
  echo "Error: Failed to copy to $FRONTEND_GEN_DIR"
  exit 1
fi
echo "Copied '$GEN_PROJECT_PATH' to '$FRONTEND_GEN_PROJECT_PATH'"

### Copy to backend ###

if [[ ! -d "$BACKEND_GEN_DIR" ]]; then
  mkdir -p "$BACKEND_GEN_DIR"
fi

if [[ -f "$BACKEND_GEN_PROJECT_PATH" ]]; then
  rm -f "$BACKEND_GEN_PROJECT_PATH"
fi

if ! cp "$PROJECT_PATH" "$BACKEND_GEN_DIR"; then
  echo "Error: Failed to copy to $BACKEND_GEN_DIR"
  exit 1
fi
echo "Copied '$PROJECT_PATH to $BACKEND_GEN_PROJECT_PATH'"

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

