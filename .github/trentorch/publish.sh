#!/usr/bin/env bash
set -euo pipefail

git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'

for attempt in 1 2 3; do
  git fetch --no-tags origin '+refs/heads/main:refs/remotes/origin/main'
  git switch --detach refs/remotes/origin/main
  python3 .github/trentorch/update_readme.py
  git add -- README.md
  if git diff --cached --quiet -- README.md; then
    echo 'README already up to date.'
    exit 0
  fi
  git commit -m 'docs: update TrenTorch solution index' -- README.md
  if git push origin HEAD:refs/heads/main; then
    exit 0
  fi
  echo "README push failed (attempt ${attempt}/3)." >&2
done
exit 1
