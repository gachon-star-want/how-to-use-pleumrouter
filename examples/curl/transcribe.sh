#!/usr/bin/env bash
# Speech to text. Usage: ./transcribe.sh [AUDIO_FILE] (default: speech.wav)
set -euo pipefail

MODEL="whisper-1"
: "${PLEUM_API_KEY:?Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx}"

FILE="${1:-speech.wav}"
[ -f "$FILE" ] || { echo "Audio file not found: $FILE. Run speech.sh first or pass a file path." >&2; exit 1; }

curl -sS --fail-with-body https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F "file=@$FILE" \
  -F "model=$MODEL"
echo
