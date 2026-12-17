#!/bin/sh
# Generates Pydantic models from the single contract api/openapi.yaml.
# Never edit generated code by hand: change the contract and re-run this script.
set -eu
cd "$(dirname "$0")/.."
uv run datamodel-codegen \
  --input ../api/openapi.yaml \
  --input-file-type openapi \
  --output app/generated/models.py \
  --output-model-type pydantic_v2.BaseModel \
  --target-python-version 3.12 \
  --use-standard-collections \
  --use-union-operator \
  --enum-field-as-literal all \
  --field-constraints \
  --disable-timestamp \
  --use-double-quotes \
  --strict-nullable
