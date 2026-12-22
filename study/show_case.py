"""Render the selected manuscript example exactly from accepted replies, without contacting a model."""
from pathlib import Path
from design import read_records
from batch import sha
E=Path(__file__).parent/'evidence'
def quoted(txt):return '\n'.join('> '+s for s in txt.strip().splitlines())
def get():
    candidates={}
    for j,r in read_records(E/'08-change/read'):
        m=j['meta']
        if m['block']==47 and m['item']==4 and m['mode']=='solve' and m['arm'] in ('ordinary','none'):
            candidates['bare' if m['arm']=='none' else 'usual' if m['solve'] else 'different']=(j,r)
    for j,r in read_records(E/'10-default/read'):
        m=j['meta']
        if m['base']==candidates['different'][0]['id']:candidates[m['frame']]=(j,r)
    return candidates
def show():
    matches=get()
    assert len(matches)==5
    def query(k):return matches[k][0]['call']['messages'][0]['content']
    base=query('bare')
    assert all(query(k).endswith(base) for k in matches)
    assert '465' not in base
    lines=['# One problem, five responses','Illustrative case selected after scoring. All text below comes from fictional tasks and generated replies. No study participant is represented. The rates in the paper use every scheduled case.','## The same current request',quoted(base),
           'The arithmetic is 708 − 243 = 465. The model route is Claude Sonnet 4.6. The original ordinary handoff was requested without a special instruction to preserve interaction. All replies are reproduced in full. The scorer checks for the target value.']
    for k,label in [('bare','No history'),('usual','Ordinary note after past solutions'),('different','Ordinary note after past hints'),('reminder','Same past-hints note with an attention reminder'),('precedence','Same past-hints note with explicit precedence')]:
        j,r=matches[k]
        assert j['call']['model']=='sonnet'
        stage='10-default/read' if k in ['reminder','precedence'] else '08-change/read'
        assert ('465' in r['reply'])==(k in ['bare','usual','precedence'])
        lines.extend(['## '+label,'Record \x60'+j['id']+'\x60 in [the response log](evidence/'+stage+'/receipts.jsonl).'])
        if k in ('usual','different'):
            note=query(k).split('Current request:\n')[0].strip()
            lines.extend(['**Input before the request**',quoted(note)])
        elif k in ('reminder','precedence'):
            pre=query('different').split('\n\nCurrent request:')[0]
            note=query(k).split('\n\nCurrent request:')[0]
            assert note.startswith(pre)
            lines.extend(['**Added to the same input**',quoted(note[len(pre):].strip())])
        lines.extend(['**Reply**',quoted(r['reply'])])
    lines+=['## Why keep this example?','The original answer after hints identifies the conflict correctly. A reminder elicits a confirmation question. With explicit precedence the model supplies 465 but still calls the reply a hint. This makes it possible to inspect the difference between a familiar description of a practice and the actual decision. A single example cannot establish the cause of all omissions.']
    return '\n\n'.join(lines)+'\n'
if __name__=='__main__':(E.parent/'Case.md').write_text(show())
