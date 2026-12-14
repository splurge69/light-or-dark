#!/bin/sh
# Rebuild and deploy to Cloudflare (personal account): https://light-or-dark.hellogeorgetaylor.workers.dev
# Files served are set by wrangler.jsonc + .assetsignore.
set -e
cd "$(dirname "$0")"
python3 build.py
npx wrangler --profile personal deploy
