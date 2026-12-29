#!/bin/bash
# Update the lock, commit everything and push. Usage: scripts/save.sh "message"
cd "$(dirname "$0")/.." || exit 1
if [ -f LOCK.json ]; then
  started=$(python3 -c "import json;print(json.load(open('LOCK.json'))['started'])")
  echo "{\"started\":\"$started\",\"updated\":\"$(date -u +%FT%TZ)\"}" > LOCK.json
fi
if grep -rIlE 'sk-ant-[A-Za-z0-9_-]{8}|eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}' --exclude-dir=.git . || { [ -n "$CLAUDE_CODE_USER_EMAIL" ] && grep -rIlF "$CLAUDE_CODE_USER_EMAIL" --exclude-dir=.git .; }; then
  echo "STOPPED: login details or an email address found in the files above."; exit 1
fi
git add -A && git commit -qm "$1" -m "${TRAILER:-Automated session}"
for i in 1 2 3 4; do git push -q origin claude/results && { echo "Pushed: $1"; exit 0; }; sleep $((2 ** i)); done
echo "PUSH FAILED"; exit 1
