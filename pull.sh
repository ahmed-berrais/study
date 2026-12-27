#!/usr/bin/env bash
# Bring down everything new from github.com/ahmed-berrais/study.
#
#   ./pull.sh
#
# Your own work is never overwritten. If a file changed both here and on
# GitHub and git can't combine them, nothing is touched and you are told why.
set -euo pipefail
cd "$(dirname "$0")"

branch=$(git branch --show-current)
if [ "$branch" != "main" ]; then
  echo "✗ you are on '${branch:-no branch}', not main. Run: git switch main"
  exit 1
fi

if [ -f "$(git rev-parse --git-path MERGE_HEAD)" ]; then
  echo "✗ a merge is not finished. Cancel it with: git merge --abort"
  exit 1
fi

git fetch -q origin main

before=$(git rev-parse HEAD)
new=$(git rev-list --count HEAD..origin/main)

if [ "$new" -eq 0 ]; then
  echo "Nothing new to pull."
else
  # Git refuses by itself when the update would overwrite unsaved work.
  if ! out=$(git merge --no-edit origin/main 2>&1); then
    if [ -f "$(git rev-parse --git-path MERGE_HEAD)" ]; then
      echo "✗ changed both here and on GitHub, pull cancelled:"
      git diff --name-only --diff-filter=U | sed 's/^/  /'
      git merge --abort
      echo "Your files are as they were. To choose what to keep: git merge origin/main"
    else
      echo "✗ pull cancelled, your files are as they were. Git says:"
      printf '%s\n' "$out" | sed 's/^/  /'
      echo "Save your work with ./push.sh (the push itself will be refused), then run ./pull.sh again."
    fi
    exit 1
  fi

  echo "Changes:"
  git diff --name-status "$before" HEAD | sed 's/^/  /'
  echo "✓ pulled: $new new commit(s)"
fi

ahead=$(git rev-list --count origin/main..HEAD)
if [ "$ahead" -gt 0 ]; then
  echo "$ahead commit(s) here are not on GitHub yet. Send them with: git push origin main"
fi
