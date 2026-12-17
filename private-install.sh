#!/bin/bash
# Authenticate through gh. Homebrew receives the verified archive, never a token.
set -euo pipefail
export HOMEBREW_NO_AUTO_UPDATE=1
tap=viperssxt10/tap
cask=$tap/radio-cmd
dir=$(brew --repository "$tap")
if [[ ! -f "$dir/Casks/radio-cmd.rb" ]]; then echo "Tap viperssxt10/tap first." >&2; exit 1; fi
git -C "$dir" -c credential.helper= -c 'credential.helper=!gh auth git-credential' pull --ff-only
file="$dir/Casks/radio-cmd.rb"
version=$(awk -F'"' '/^  version "/ {print $2}' "$file")
digest=$(awk -F'"' '/^  sha256 "/ {print $2}' "$file")
[[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ && "$digest" =~ ^[0-9a-f]{64}$ ]]
cache=$(brew --cache --cask "$cask")
asset="Radio-CMD-$version-arm64.zip"
[[ "$cache" = */*"$asset" ]]
if [[ ! -f "$cache" ]] || [[ $(shasum -a 256 "$cache" | cut -d' ' -f1) != "$digest" ]]; then
  mkdir -p "$(dirname "$cache")"
  tmp=$(mktemp -d "$(dirname "$cache")/radio-cmd.XXXXXXXX")
  trap 'rm -f "$tmp/$asset"; rmdir "$tmp"' EXIT
  gh release download "v$version" -R viperssxt10/radio-cmd -p "$asset" -D "$tmp"
  [[ $(shasum -a 256 "$tmp/$asset" | cut -d' ' -f1) = "$digest" ]]
  mv "$tmp/$asset" "$cache"
fi
case "${1:-install}" in
  fetch) brew fetch --cask "$cask" ;;
  install) brew install --cask "$cask" ;;
  upgrade) brew upgrade --cask "$cask" ;;
  *) echo 'Choose install, upgrade or fetch'; exit 1 ;;
esac
