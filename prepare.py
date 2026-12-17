"""Prepare a Homebrew cask after verifying a public, notarized release."""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = "https://github.com/viperssxt10/aprs-command-center"
ASSET = "APRS-Command-Center-#{version}-arm64.zip"


def cask(version, digest):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version) or not re.fullmatch("[0-9a-f]{64}", digest):
        raise ValueError("Expected a three-part version and SHA-256 checksum")
    return f'''cask "aprs-command-center" do
  version "{version}"
  sha256 "{digest}"

  url "{REPO}/releases/download/v#{{version}}/{ASSET}"
  name "APRS Command Center"
  desc "APRS station, radio monitoring and weather dashboard"
  homepage "{REPO}"

  depends_on arch: :arm64
  depends_on macos: ">= :monterey"

  app "APRS Command Center.app"
end
'''


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main(version, archive):
    path = Path(archive).resolve()
    digest = sha(path)
    body = cask(version, digest)
    filename = ASSET.replace("#{version}", version)
    if path.name != filename:
        raise SystemExit("Expected " + filename)
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        subprocess.run(["ditto", "-x", "-k", path, root], check=True)
        app = root / "APRS Command Center.app"
        subprocess.run(["codesign", "--verify", "--deep", "--strict", app], check=True)
        subprocess.run(["xcrun", "stapler", "validate", app], check=True)
        subprocess.run(["spctl", "--assess", "--type", "execute", app], check=True)
        actual = subprocess.check_output(["plutil", "-extract", "CFBundleShortVersionString", "raw", app / "Contents/Info.plist"], text=True).strip()
        if version != actual:
            raise SystemExit("Version differs from app")
        defaults = json.loads((app / "Contents/Resources/default-config.json").read_text())
        if defaults["callsign"] != "NOCALL-13" or defaults["station_mac"] != "AA:BB:CC:DD:EE:FF":
            raise SystemExit("Station-specific defaults")
        public = root / "download.zip"
        subprocess.run(["curl", "--proto", "=https", "--fail", "--location", "--output", public,
                        f"{REPO}/releases/download/v{version}/{filename}"], check=True)
        if sha(public) != digest:
            raise SystemExit("Release download does not match local ZIP")
    target = Path(__file__).resolve().parent / "Casks/aprs-command-center.rb"
    target.parent.mkdir(exist_ok=True)
    target.write_text(body)


if __name__ == "__main__":
    main(*sys.argv[1:])
