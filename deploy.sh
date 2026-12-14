#!/bin/sh
# Rebuild and deploy to Cloudflare (personal account): https://light-or-dark.hellogeorgetaylor.workers.dev
# Files served are set by wrangler.jsonc + .assetsignore. GitHub Pages also serves this repo on push.
set -e
cd "$(dirname "$0")"
python3 build.py
npx wrangler --profile personal deploy
