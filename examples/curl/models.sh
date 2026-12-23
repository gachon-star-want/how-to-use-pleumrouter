#!/usr/bin/env bash
# List models.
set -euo pipefail

: "${PLEUM_API_KEY:?Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx}"

curl -sS --fail-with-body https://apirouter.pleum.ai/v1/models \
  -H "Authorization: Bearer $PLEUM_API_KEY"
echo
