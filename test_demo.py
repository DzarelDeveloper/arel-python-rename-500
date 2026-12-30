from rename_photos import *
import hashlib,subprocess,sys
from PIL import Image
def snap(d):
    return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in d.iterdir()}
def run(*args,ok=True):
    p=subprocess.run([sys.executable,str(root/'rename_photos.py'),*args],text=True,capture_output=True)
    assert (p.returncode==0)==ok
    return p.stdout
src=snap(backup)
assert len(src)==500 and src==snap(folder)
for f in backup.iterdir():
    with Image.open(f) as im:im.verify()
out=run()
assert snap(folder)==src==snap(backup) and not manifest.exists()
with (root/'dry_run_report.txt').open('x') as f:f.write(out)
out=run('--apply')
result=snap(folder)
jobs=json.loads(manifest.read_text())
assert snap(backup)==src and len(result)==500
assert all(result[row['after']]==src[row['before']] for row in jobs)
assert sorted(result)==[f'Foto_Keluarga_{i:04d}.jpg' for i in range(1,501)]
run('--apply',ok=False)
run('../',ok=False)
assert snap(folder)==result and snap(backup)==src
print(out+'PASS 500 valid originals, dry-run unchanged, names and hashes verified, repeat and external path rejected')
