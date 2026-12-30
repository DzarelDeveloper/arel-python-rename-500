"""Dedicated demo. Run without options first. --apply changes working copies only."""
from pathlib import Path
import argparse,json,os,time
root=Path(__file__).resolve().parent
folder=root/'photos_working'
backup=root/'photos_original'
manifest=root/'rename_manifest.json'
def plan():
    for d in (folder,backup):
        if d.is_symlink() or not d.is_dir() or d.resolve().parent != root:
            raise ValueError('Invalid demo directory')
    files = sorted(folder.iterdir())
    jobs=[]
    for photo in files:
        if photo.is_symlink() or not photo.is_file():
            raise ValueError('Unexpected entry')
        if photo.suffix.lower() in {'.jpg','.jpeg','.png'}:
            jobs.append(photo)
    changes=[]
    for i, photo in enumerate(jobs,1):
        stem = f"Foto_Keluarga_{i:04d}"
        name = stem + photo.suffix
        changes.append((photo,folder/name))
    return changes
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    start=time.perf_counter()
    changes=plan()
    existing={p.name.casefold() for p in folder.iterdir()}
    conflicts=sum(dst.name.casefold() in existing for _,dst in changes)
    print('APPLY' if args.apply else 'DRY RUN')
    print('Files detected:',len(changes))
    print('Proposed renames:',len(changes))
    print('Filename conflicts:',conflicts)
    if conflicts or len(changes)!=500:
        raise SystemExit('Refused: invalid batch')
    for src,dst in changes:
        ref=backup/src.name
        if ref.is_symlink() or not ref.is_file() or ref.read_bytes()!=src.read_bytes():
            raise SystemExit('Backup mismatch')
    if not args.apply:
        print('Files modified: 0')
        for src,dst in changes:print(src.name,'->',dst.name)
        return
    with manifest.open('x') as f:
        json.dump([dict(before=a.name,after=b.name) for a,b in changes],f,indent=2)
    begin=time.perf_counter()
    for src,dst in changes:
        os.link(src,dst,follow_symlinks=False) # exclusive destination
        src.unlink()
    end=time.perf_counter()
    print(f'{len(changes)}/500 files processed')
    print(f'Rename: {(end-begin)*1000:.2f} ms')
    print(f'Total: {(end-start)*1000:.2f} ms')
if __name__=='__main__':main()
