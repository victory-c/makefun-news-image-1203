# SPDX-License-Identifier: MIT
"""Exercise the committed snapshot under the competition's exact sandbox limits."""
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import tarfile
import tempfile
import time

ROOT = Path(__file__).resolve().parent
IMAGE = 'python@sha256:d98cc29d3266e535dd9da1099688d9cb3ca4753813571e071763d17725460962'


def run():
    scratch = Path(os.environ['TMPDIR'])
    base = Path(tempfile.mkdtemp(prefix='news-sandbox-',dir=scratch))
    bot = base/'bot'
    bot.mkdir()
    archive = base/'snapshot.tar'
    with archive.open('wb') as stream:
        subprocess.run(['git','archive','HEAD'],cwd=ROOT,stdout=stream,check=True)
    with tarfile.open(archive) as bundle:
        bundle.extractall(bot,filter='data')
    for p in bot.rglob('*'):
        p.chmod(0o555 if p.is_dir() or p.stat().st_mode & stat.S_IXUSR else 0o444)
    bot.chmod(0o555)
    reports=[]
    for number in (1,2):
        output=base/f'output-{number}'
        output.mkdir(mode=0o777)
        output.chmod(0o777)
        command=['sudo','-n','docker','run','--rm','--network','none',
                 '--cap-drop','ALL','--security-opt','no-new-privileges',
                 '--read-only','--tmpfs','/tmp:rw,size=256m','-u','65534:65534',
                 '--memory','512m','--memory-swap','512m','--cpus','1','--pids-limit','64',
                 '--workdir','/','-v',f'{bot}:/bot:ro','-v',f'{output}:/output',
                 '--entrypoint','/usr/bin/env',IMAGE,'-i',
                 'PATH=/usr/local/bin:/usr/bin:/bin','TZ=UTC','PYTHONHASHSEED=0',
                 'LANG=C.UTF-8','MAKEFUN_BOT_DIR=/bot','MAKEFUN_OUTPUT_DIR=/output',
                 '/usr/bin/timeout','60','python3','-P','-s','/bot/main.py']
        start=time.monotonic()
        result=subprocess.run(command,cwd='/',capture_output=True,text=True,timeout=80)
        elapsed=round(time.monotonic()-start,3)
        if result.returncode:
            raise RuntimeError(f'Sandbox run {number} exited {result.returncode}: {result.stderr}')
        assert sorted(p.name for p in output.iterdir())==['entry.png']
        data=(output/'entry.png').read_bytes()
        assert (output/'entry.png').stat().st_mode & 0o777==0o644
        assert len(data)<=1048576
        assert data[:8]==b'\x89PNG\r\n\x1a\n'
        reports.append({'run':number,'exit':result.returncode,'seconds_including_container':elapsed,
                        'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),
                        'output':str(output/'entry.png')})
    assert reports[0]['sha256']==reports[1]['sha256']
    report={'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
            'image':IMAGE,'uid':65534,'cwd':'/','network':'none','read_only':True,
            'env':'env -i','wall_seconds':60,'memory_mb':512,'cpus':1,'pids':64,
            'runs':reports,'deterministic':True,'readonly_snapshot':str(bot)}
    (base/'result.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    print('Evidence:',base/'result.json')


if __name__=='__main__':
    run()
