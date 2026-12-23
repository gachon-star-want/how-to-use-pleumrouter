#!/usr/bin/env bash
# Text to speech. Writes speech.wav.
set -euo pipefail

MODEL="gemini-3.8-flash-tts"
: "${PLEUM_API_KEY:?Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx}"

curl -sS --fail-with-body https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "'"$MODEL"'",
    "input": "Hello from PleumRouter.",
    "voice": "Kore",
    "response_format": "wav"
  }' \
  --output speech.wav || { cat speech.wav >&2; rm -f speech.wav; exit 1; }
echo "saved speech.wav"
