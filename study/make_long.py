"""Build a long-history copy of the sealed runner. No changes to the acquisition code."""
from pathlib import Path
import hashlib, json
p=Path(__file__).parent
s=(p/'batch.py').read_text()
assert hashlib.sha256(s.encode()).hexdigest()==json.loads((p/'protocol/methods-lock.json').read_text())['source']['batch.py']
assert s.count('len(canon(c))<30000')==1
out=s.replace('len(canon(c))<30000','len(canon(c))<95000')
dest=p/'batch_long.py'
if dest.exists():
    assert dest.read_text()==out
else:
    with dest.open('x') as f:f.write(out)
