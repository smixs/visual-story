#!/usr/bin/env bash
# Deploy a built dist directory to Cloudflare Pages with automatic retry.
# For a brand-new project, create it once first:
#   npx wrangler pages project create <name> --production-branch main --force
# Usage: deploy.sh <dist-dir> <pages-project>
set -euo pipefail
D=${1:?dist dir}
NAME=${2:?pages project name}
for t in 1 2 3; do
  out=$(npx --no-install wrangler pages deploy "$D" --project-name "$NAME" --branch main --commit-dirty=true 2>&1) || true
  if echo "$out" | grep -q "Deployment complete"; then
    echo "$out" | grep "Deployment complete"
    exit 0
  fi
  echo "attempt $t failed: $(echo "$out" | grep -iE 'error|✘' | head -1)"
  sleep 3
done
exit 1
