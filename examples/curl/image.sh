#!/usr/bin/env bash
# Image generation.
set -euo pipefail

MODEL="seedream-5-0-260128"
: "${PLEUM_API_KEY:?Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx}"

curl -sS --fail-with-body https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "'"$MODEL"'",
    "prompt": "A red panda coding at a tiny laptop, watercolor style",
    "response_format": "url"
  }'
echo
