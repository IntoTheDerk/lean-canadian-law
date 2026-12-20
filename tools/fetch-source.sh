#!/bin/sh
# Keep existing work intact. Only fetch the reviewed commit in a new checkout.
set -eu
cd "$(dirname "$0")/.."
dest=src-data/laws-lois-xml
pin=$(cat docs/source-commit.txt)
if [ -d "$dest/.git" ]; then
  if [ "$(git -C "$dest" rev-parse HEAD)" != "$pin" ] || [ -n "$(git -C "$dest" status --porcelain)" ]; then
    echo "Existing source differs from $pin. Preserve it and use a clean checkout." >&2
    exit 1
  fi
elif [ -e "$dest" ]; then
  echo "Existing source directory has no Git provenance. Move it aside before fetching." >&2
  exit 1
else
  mkdir -p src-data
  scratch=$(mktemp -d src-data/fetch.XXXXXX)
  trap 'rm -rf "$scratch"' EXIT
  git init -q "$scratch"
  git -C "$scratch" remote add origin https://github.com/justicecanada/laws-lois-xml.git
  git -C "$scratch" fetch --depth 1 origin "$pin"
  git -C "$scratch" checkout --detach "$pin"
  mv "$scratch" "$dest"
fi
echo "source ready: $dest ($pin)"
