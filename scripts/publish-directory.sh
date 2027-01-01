#!/usr/bin/env bash
# Put a built copy on the "directory" branch, as a new commit on top of the last one.
# The GitHub Action runs this after scripts/build-directory.py.
# Each copy also has the commit it was made from as a parent. The portal compares a new
# version with the live one, so the live one has to be in the history of this branch.
set -euo pipefail

copy=$(cd "$1" && pwd)
source=$(git rev-parse --short HEAD)
version=$(python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))["version"])' "$copy/.claude-plugin/plugin.json")

parent=""
if git ls-remote --exit-code --heads origin directory >/dev/null; then
  git fetch --quiet origin refs/heads/directory
  parent=$(git rev-parse FETCH_HEAD)
fi

GIT_INDEX_FILE=$(mktemp -d)/index
export GIT_INDEX_FILE
git --work-tree="$copy" add --all --force .
tree=$(git write-tree)

if [ -n "$parent" ] && [ "$tree" = "$(git rev-parse "$parent^{tree}")" ] && git merge-base HEAD "$parent" >/dev/null; then
  echo "Nothing changed"
  exit 0
fi

export GIT_AUTHOR_NAME="github-actions[bot]" GIT_AUTHOR_EMAIL="41898282+github-actions[bot]@users.noreply.github.com"
export GIT_COMMITTER_NAME="$GIT_AUTHOR_NAME" GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
commit=$(git commit-tree "$tree" ${parent:+-p "$parent"} -p HEAD -m "Directory copy of $version, from $source")
git push origin "$commit:refs/heads/directory"
