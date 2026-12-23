#!/usr/bin/env bash
# Anthropic Messages.
set -euo pipefail

MODEL="claude-sonnet-5"
: "${PLEUM_API_KEY:?Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx}"

curl -sS --fail-with-body https://apirouter.pleum.ai/v1/messages \
  -H "x-api-key: $PLEUM_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "'"$MODEL"'",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Hello"}]
  }'
echo
