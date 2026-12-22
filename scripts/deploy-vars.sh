#!/usr/bin/env bash
# Prints the JSON "files" variable for themeFilesUpsert for the given theme-relative paths, pinned to HEAD.
set -euo pipefail
cd "$(dirname "$0")/.."
SHA=$(git rev-parse HEAD)
printf '['
sep=''
for f in "$@"; do
  printf '%s{"filename":"%s","body":{"type":"URL","value":"https://raw.githubusercontent.com/EstebanEsc2025/TESKY/%s/theme/%s"}}' "$sep" "$f" "$SHA" "$f"
  sep=','
done
printf ']\n'
