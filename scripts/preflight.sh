#!/bin/sh
set -eu

HONCHO_BASE_URL="${HONCHO_BASE_URL:-http://192.168.0.9:8000}"

echo "Hermes version"
hermes --version

echo "Hermes profiles"
hermes profile list

echo "Honcho health"
curl --fail --silent --show-error "${HONCHO_BASE_URL%/}/health"
echo

echo "Honcho API metadata"
curl --fail --silent --show-error "${HONCHO_BASE_URL%/}/openapi.json" |
  python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("info", {}).get("version", "unknown"))'

echo "Unauthenticated workspace-list status (expected after hardening: 401 or 403)"
curl --silent --show-error -o /dev/null -w '%{http_code}\n' \
  -X POST -H 'Content-Type: application/json' -d '{}' \
  "${HONCHO_BASE_URL%/}/v3/workspaces/list"

