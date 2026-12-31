import io,json,hashlib,zipfile,importlib.util
from pathlib import Path
import pytest
spec=importlib.util.spec_from_file_location('release',Path(__file__).parents[1]/'validate_release.py')
release=importlib.util.module_from_spec(spec);spec.loader.exec_module(release)

def archive(data=b'current',include=True):
    b=io.BytesIO()
    with zipfile.ZipFile(b,'w')as z:
        if include:z.writestr('input.csv',data)
        z.writestr('FILE_MANIFEST.json',json.dumps([{'path':'input.csv','bytes':7,'sha256':hashlib.sha256(b'current').hexdigest()}]))
    b.seek(0);return zipfile.ZipFile(b)

def test_current_member_passes():
    assert release.check_manifest(archive(),'FILE_MANIFEST.json')==1
def test_changed_member_rejected():
    with pytest.raises(ValueError,match='Changed member'):release.check_manifest(archive(b'changed'),'FILE_MANIFEST.json')
def test_missing_member_rejected():
    with pytest.raises(ValueError,match='Missing member'):release.check_manifest(archive(include=False),'FILE_MANIFEST.json')
def test_missing_dependency_and_link_rejected(tmp_path):
    (tmp_path/'requirements.txt').write_text('numpy==2.3.5\n')
    (tmp_path/'README.md').write_text('[Old notebook](missing.ipynb)')
    result=release.validate(tmp_path)
    assert not result['passed'] and len(result['errors'])==2
