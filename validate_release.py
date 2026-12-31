"""Check current local links, required dependencies and ZIP member hashes."""
from pathlib import Path
import hashlib,json,re,zipfile
from urllib.parse import unquote

def check_manifest(z,manifest_name):
    rows=json.loads(z.read(manifest_name));base=manifest_name.rsplit('/',1)[0]+'/' if '/' in manifest_name else ''
    for r in rows:
        name=base+r['path']
        if name not in z.namelist():raise ValueError('Missing member: '+name)
        data=z.read(name)
        if len(data)!=r['bytes'] or hashlib.sha256(data).hexdigest()!=r['sha256']:raise ValueError('Changed member: '+name)
    return len(rows)

def validate(root):
    errors=[];verified=0
    req=(root/'requirements.txt').read_text().lower()
    if not re.search(r'(?m)^openpyxl==',req):errors.append('Missing pinned openpyxl dependency')
    for p in root.rglob('*.md'):
        if any(x.startswith('.')for x in p.relative_to(root).parts):continue
        for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)',p.read_text()):
            if '://' in link or link.startswith(('#','mailto:')):continue
            target=unquote(link.split('#')[0].split(' "')[0])
            if target and not (p.parent/target).exists():errors.append(str(p.relative_to(root))+': missing '+target)
    for p in root.glob('*.zip'):
        with zipfile.ZipFile(p)as z:
            manifests=[n for n in z.namelist()if n.endswith('FILE_MANIFEST.json')]
            if not manifests:errors.append(p.name+': missing manifest')
            for name in manifests:
                try:verified+=check_manifest(z,name)
                except ValueError as e:errors.append(str(e))
    return {'passed':not errors,'verified_pack_members':verified,'errors':errors}

if __name__=='__main__':
    result=validate(Path(__file__).resolve().parent)
    print(json.dumps(result,indent=2))
    raise SystemExit(0 if result['passed'] else 1)
