#!/usr/bin/env bash
# Submit a video job, then poll until it finishes. Requires jq.
set -euo pipefail

MODEL="dreamina-seedance-2-0-260128"
: "${PLEUM_API_KEY:?Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx}"

BASE="https://apirouter.pleum.ai/v1"
AUTH="Authorization: Bearer $PLEUM_API_KEY"
command -v jq >/dev/null || { echo "Install jq first." >&2; exit 1; }

# Reuse the same Idempotency-Key when you retry one request, so it is not submitted twice.
if ! SUBMIT=$(curl -sS --fail-with-body "$BASE/video/generations" \
  -H "$AUTH" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: ${IDEMPOTENCY_KEY:-video-$(date +%s)-$RANDOM}" \
  -d '{
    "model": "'"$MODEL"'",
    "prompt": "A drone shot flying over a misty mountain valley at sunrise",
    "duration_seconds": 5,
    "resolution": "480p"
  }'); then
  echo "$SUBMIT" >&2
  exit 1
fi

JOB_ID=$(echo "$SUBMIT" | jq -r .job_id)
echo "job_id: $JOB_ID"

while :; do
  JOB=$(curl -sS --fail-with-body "$BASE/jobs/$JOB_ID" -H "$AUTH") || { echo "$JOB" >&2; exit 1; }
  [ "$(echo "$JOB" | jq -r .status)" = "processing" ] || break
  sleep 5
done
echo "$JOB" | jq .

# A /content URL needs the API key that submitted the job.
case "$(echo "$JOB" | jq -r '.result_url // ""')" in
  *"/jobs/$JOB_ID/content"*)
    curl -sS --fail-with-body -L "$BASE/jobs/$JOB_ID/content" -H "$AUTH" -o result.mp4
    echo "saved result.mp4"
    ;;
esac
