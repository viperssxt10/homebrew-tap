"""Local maintainer job. Only update the cask for a newer stable public release."""
import base64
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path
from prepare import check_public, run, REPO, URL

TAP = 'viperssxt10/homebrew-tap'
endpoint = 'repos/' + TAP + '/contents/Casks/radio-cmd.rb'

def newer(version, current):
    def parts(v):
        if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+', v):
            raise ValueError('Invalid release version')
        return tuple(map(int,v.split('.')))
    return parts(version) > parts(current)

def update():
    check_public(TAP)
    check_public(REPO)
    tag = run('gh','api','repos/'+REPO+'/releases/latest','--jq','.tag_name')
    if not tag.startswith('v'):
        raise ValueError('Unexpected tag')
    version = tag[1:]
    remote = json.loads(run('gh','api',endpoint+'?ref=main'))
    old = base64.b64decode(remote['content']).decode()
    current = re.search(r'^  version "([^"]+)"',old,re.M)[1]
    if not newer(version,current):
        print('No upgrade needed',current,flush=True)
        return
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        asset = 'Radio-CMD-'+version+'-arm64.zip'
        archive = root/asset
        run('curl','--proto','=https','-fsSL',URL+'/releases/download/'+tag+'/'+asset,'-o',archive)
        script = shutil.copy(Path(__file__).with_name('prepare.py'),root)
        run(sys.executable,script,version,archive)
        cask = root/'Casks/radio-cmd.rb'
        run('/usr/bin/ruby','-c',cask)
        def template(text):
            return re.sub(r'^  (version|sha256) "[^"]+"$',r'  \1',text,flags=re.M)
        if template(old)!=template(cask.read_text()):
            raise ValueError('Cask layout changed. Review manually.')
        run('gh','api','--method','PUT',endpoint,'-f','branch=main','-f','sha='+remote['sha'],
            '-f','message=Radio CMD '+version,'-f','content='+base64.b64encode(cask.read_bytes()).decode())
        print('Updated to',version)

if __name__=='__main__':
    update()
