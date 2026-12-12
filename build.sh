pushd shared
.venv/bin/python generate.py
popd

if [[ ! -f "shared/gen/project.ts" ]]; then
  echo "Error: Failed to generate shared/gen/project.ts" >&2
  exit 1
fi
echo "Generated shared/gen/project.ts"

if [[ ! -d "frontend/src/gen" ]]; then
  mkdir -p "frontend/src/gen"
fi

if [[ ! -f "frontend/src/gen/project.ts" ]]; then
  rm -f "frontend/src/gen/project.ts"
fi

ln -s "shared/gen/project.ts" "frontend/src/gen/project.ts"
echo "Created symlink 'frontend/src/gen/project.ts' -> 'shared/gen/project.ts'"

echo "Building Angular frontend..."
pushd frontend
npm install
ng build
popd
echo "Built Angular frontend!"

echo "Building AWS SAM backend..."
pushd backend
bash "scripts/sam-build.sh"
popd
echo "Built AWS SAM backend!"

