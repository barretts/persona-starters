"""Copy only cited bibliographic entries and transcribe the exact frozen assignment strings."""
from pathlib import Path
from design import COMMON, ADDITION, TARGET
import re
P=Path(__file__).resolve().parent.parent
D=P/'draft'
def tex(s):
    return re.sub(r'([#&%$_{}])',r'\\\1',s)
def main():
    fields={'ordinaryPrompt':COMMON,'starterPrompt':ADDITION.strip(),
            'conditionalPrompt':TARGET[len(ADDITION):].strip()}
    (D/'prompts.tex').write_text(''.join('\\newcommand{\\'+k+'}{'+tex(v)+'}\n' for k,v in fields.items()))
    want=set()
    for fname in D.glob('*.tex'):
        for refs in re.findall(r'\\cite[pt]?\{([^{}]+)\}',fname.read_text()):
            want.update(y.strip() for y in refs.split(','))
    records={}
    for src in (P/'research'/'references.bib', D/'additions.bib'):
        for entry in re.split(r'(?=^@\w+\{)',src.read_text(),flags=re.M):
            if not entry.strip():continue
            key=re.match(r'^@\w+\{([^,]+),',entry).group(1)
            assert key not in records
            records[key]=entry.strip()
    assert not want-set(records), f"Missing records {want-set(records)}"
    out=[]
    for key in sorted(want):
        s=records[key].replace("ı",r"\i{}")
        # Standard natbib styles give minimal information for preprints. Keep an active link.
        s=re.sub(r'howpublished = \{arXiv preprint ([^\}]+)\}',r'howpublished = {\\href{https://arxiv.org/abs/\1}{arXiv:\1}}',s)
        out.append(s)
    (D/'references.bib').write_text('\n\n'.join(out)+'\n')
    print(len(out),'cited works')
if __name__=='__main__':main()
