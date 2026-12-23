#!/usr/bin/env bash
# Chat Completions.
set -euo pipefail

MODEL="gpt-5.5"
: "${PLEUM_API_KEY:?Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx}"

curl -sS --fail-with-body https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "'"$MODEL"'",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
echo
