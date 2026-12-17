# APRS Command Center Homebrew tap

Private release preparation for Apple silicon. No installable cask has been published.

## Maintainer workflow

After authorizing a public distribution, upload the Developer ID signed and notarized archive to a public GitHub release on viperssxt10/aprs-command-center. The tag must be vX.Y.Z and the asset must be APRS-Command-Center-X.Y.Z-arm64.zip.

Run the following with the release version and path to the final ZIP.

```sh
python3 prepare.py X.Y.Z /path/to/APRS-Command-Center-X.Y.Z-arm64.zip
ruby -c Casks/aprs-command-center.rb
```

The tool checks the local app, compares the published download with the archive and generates the cask. Review the changes before committing. Private GitHub release downloads require authentication, so the cask is intentionally inactive while the repositories are private.

Once the source release and tap are public, installation will use `brew install --cask viperssxt10/tap/aprs-command-center`. Updates will use `brew upgrade --cask aprs-command-center`.
