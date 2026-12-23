#!/usr/bin/env bash
# OpenAI Responses.
set -euo pipefail

MODEL="gpt-5.5"
: "${PLEUM_API_KEY:?Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx}"

curl -sS --fail-with-body https://apirouter.pleum.ai/v1/responses \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "'"$MODEL"'",
    "instructions": "You are a helpful assistant.",
    "input": "Hello"
  }'
echo
