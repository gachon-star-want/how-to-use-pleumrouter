#!/usr/bin/env bash
# Gemini generateContent.
set -euo pipefail

MODEL="gemini-3.8-flash"
: "${PLEUM_API_KEY:?Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx}"

curl -sS --fail-with-body "https://apirouter.pleum.ai/v1beta/models/$MODEL:generateContent" \
  -H "x-goog-api-key: $PLEUM_API_KEY" \
  -H "content-type: application/json" \
  -d '{
    "contents": [{"role": "user", "parts": [{"text": "Hello"}]}]
  }'
echo
