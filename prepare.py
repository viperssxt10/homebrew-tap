"""Validate a public Radio CMD release before updating the tap."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

REPO = "viperssxt10/radio-cmd-releases"
URL = "https://github.com/" + REPO
TARGET = Path(__file__).resolve().parent / "Casks/radio-cmd.rb"


def run(*args):
    return subprocess.check_output(args, text=True).strip()


def check_public(repo):
    meta = json.loads(run("gh", "repo", "view", repo, "--json", "nameWithOwner,visibility"))
    if meta != {"nameWithOwner":repo,"visibility":"PUBLIC"}:
        raise SystemExit("Public repositories only")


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
    check_public(REPO)
    release=json.loads(run('gh','api','repos/'+REPO+'/releases/latest'))
    if release['tag_name']!='v'+version or release['draft'] or release['prerelease']:
        raise SystemExit('Expected latest stable release')
    assets={a['name']:a['digest'] for a in release['assets']}
    digest=verify(version,file)
    if assets.get(file.name)!='sha256:'+digest:
        raise SystemExit('Published digest mismatch')
    published=run('curl','-fsSL',URL+'/releases/download/v'+version+'/'+file.name+'.sha256')
    if published.split()!=[digest,file.name]:
        raise SystemExit('Published checksum mismatch')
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
  depends_on macos: :monterey

  app "Radio CMD.app"
end
''')


if __name__=='__main__':
    main(*sys.argv[1:])
