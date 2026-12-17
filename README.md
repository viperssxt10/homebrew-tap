# Radio CMD private Homebrew tap

For the owner's Apple silicon Mac. This is a private channel. Sign in to the GitHub CLI on the target Mac with access to both private repositories. No API token belongs in the cask, URL or shell script.

## Install

Quit any previous Radio CMD first. If you installed it manually, move that copy out of Applications first and keep it as a backup. Do not use Homebrew's force flag.

```sh
brew install gh
gh auth login
GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0='!gh auth git-credential' brew tap viperssxt10/tap https://github.com/viperssxt10/homebrew-tap.git
bash "$(brew --repository viperssxt10/tap)/private-install.sh" install
```

## Update

```sh
bash "$(brew --repository viperssxt10/tap)/private-install.sh" upgrade
```

Use `fetch` instead to test the authenticated download without installing. The script pulls fast-forward changes, downloads the release with gh, verifies its SHA-256 and lets Homebrew use its cache. A plain browser URL or uncached brew install can return 404 for private assets. Settings stay under Application Support. No zap or uninstall cleanup removes them.

## Maintainer

The radio-cmd repository's distribution/release.py drives prepare.py. It requires the signed, stapled ZIP and checks the private release against that file before changing the cask. Keep both repositories private.
