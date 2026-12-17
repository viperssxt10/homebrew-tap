"""Validate a private Radio CMD release before updating the tap."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

REPO = "viperssxt10/radio-cmd"
URL = "https://github.com/" + REPO
TARGET = Path(__file__).resolve().parent / "Casks/radio-cmd.rb"


def run(*args):
    return subprocess.check_output(args, text=True).strip()


def check_private(repo):
    meta = json.loads(run("gh", "repo", "view", repo, "--json", "nameWithOwner,visibility"))
    if meta != {"nameWithOwner":repo,"visibility":"PRIVATE"}:
        raise SystemExit("Private repositories only")


def sha(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify(version, file):
    if not re.fullmatch(r'\d+\.\d+\.\d+',version) or file.name != f'Radio-CMD-{version}-arm64.zip':
        raise SystemExit("Unexpected version or filename")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        run('ditto','-x','-k',file,root)
        app = root/'Radio CMD.app'
        if set(root.iterdir()) != {app}:
            raise SystemExit("Unexpected archive layout")
        run('codesign','--verify','--deep','--strict','-R=anchor apple generic and identifier "com.seelbachgroup.aprscommandcenter" and certificate leaf[subject.OU] = "47A4UF25A3"',app)
        run('xcrun','stapler','validate',app)
        run('spctl','--assess','--type','execute',app)
        if run('plutil','-extract','CFBundleShortVersionString','raw',app/'Contents/Info.plist') != version:
            raise SystemExit('Version mismatch')
        config=json.loads((app/'Contents/Resources/default-config.json').read_text())
        if config['callsign']!='NOCALL-13' or config['station_mac']!='AA:BB:CC:DD:EE:FF':
            raise SystemExit('Station-specific defaults')
        run(app/'Contents/MacOS/WeatherStation','--check-bundle')
    return sha(file)


def main(version, archive):
    file=Path(archive).resolve()
    check_private(REPO)
    check_private('viperssxt10/homebrew-tap')
    digest=verify(version,file)
    with tempfile.TemporaryDirectory() as tmp:
        run('gh','release','download','v'+version,'-R',REPO,'-p',file.name,'-D',tmp)
        if sha(Path(tmp)/file.name)!=digest:
            raise SystemExit('Remote checksum mismatch')
    if TARGET.exists():
        old=re.search(r'version "([^"]+)"',TARGET.read_text())[1]
        if tuple(map(int,old.split('.')))>tuple(map(int,version.split('.'))):
            raise SystemExit('Refusing downgrade')
    TARGET.parent.mkdir(exist_ok=True)
    TARGET.write_text(f'''cask "radio-cmd" do
  version "{version}"
  sha256 "{digest}"

  url "{URL}/releases/download/v#{{version}}/Radio-CMD-#{{version}}-arm64.zip"
  name "Radio CMD"
  desc "APRS station, radio monitoring and weather dashboard"
  homepage "{URL}"

  depends_on arch: :arm64
  depends_on macos: ">= :monterey"

  app "Radio CMD.app"
end
''')


if __name__=='__main__':
    main(*sys.argv[1:])
