# Radio CMD for Apple silicon Macs

[Public releases and source materials](https://github.com/viperssxt10/radio-cmd-releases/releases)

Quit Radio CMD before installation or upgrade. If you installed it manually, move Radio CMD.app out of Applications and keep it as a backup first.

    brew tap viperssxt10/tap
    brew trust --cask viperssxt10/tap/radio-cmd
    brew install --cask viperssxt10/tap/radio-cmd

To update an existing Homebrew installation, run

    brew update
    brew upgrade --cask viperssxt10/tap/radio-cmd

Homebrew versions without the trust command can skip that step. No GitHub login is required. The bundled ADS-B decoder requires macOS 26.0 or later and SDR++ requires macOS 27.3 or later.

Maintainers can regenerate the cask with Python 3.11 or later and GitHub CLI using prepare.py VERSION ARCHIVE. The updater checks the latest stable public release, published hashes, signing identity, notarization and station defaults. It never publishes app binaries.
