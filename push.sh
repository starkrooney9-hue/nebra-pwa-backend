#!/data/data/com.termux/files/usr/bin/bash
set -e

msg="${*:-Update backend}"
git add -A

if git diff --cached --quiet; then
  echo "No local changes to commit. Pushing current HEAD..."
  git push origin main
  exit 0
fi

git commit -m "$msg"
git push origin main
