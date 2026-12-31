#!/usr/bin/env bash
set -eu
nohup python3 server.py > /tmp/web.log 2>&1 &
until curl -sf http://localhost:3000/health > /dev/null; do sleep 1; done
echo "app is up"
