"""CLI-only adapter for the locked tutoring functions, avoiding __main__ shadowing a()."""
from pathlib import Path
import sys
from teach import build,score
if __name__=='__main__':
    root=Path(sys.argv[1]);stage=sys.argv[2]
    if stage=='score':score(root)
    else:build(root,stage)
