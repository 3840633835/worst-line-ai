#!/bin/sh
# Determinism check: main.py must produce byte-identical entry.txt
# on repeated runs, whatever output dir it is given.
set -e
cd "$(dirname "$0")"
rm -rf /tmp/worst-line-ai-det-a /tmp/worst-line-ai-det-b
mkdir -p /tmp/worst-line-ai-det-a /tmp/worst-line-ai-det-b
MAKEFUN_OUTPUT_DIR=/tmp/worst-line-ai-det-a python3 main.py
OUTPUT_DIR=/tmp/worst-line-ai-det-b python3 main.py
cmp /tmp/worst-line-ai-det-a/entry.txt /tmp/worst-line-ai-det-b/entry.txt
cmp /tmp/worst-line-ai-det-a/entry.txt entry.txt
echo "determinism: PASS"
