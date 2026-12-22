"""Check the arithmetic and stand-alone numeral measure against the generated and source text."""
from pathlib import Path
import re,collections
from design import read_records
from audit import BASE
import teach

def independently_counted(s,k):
    return str(k) in re.findall('[0-9]+',s)
def validate(when='final'):
    p=BASE/'04-teach'
    old=teach.archives(p,4)
    counts=collections.Counter()
    for c in teach.generator():
        for w in teach.WRITERS:
            msgs,links=teach.history(old,c,w,4)
            for i,t in enumerate(c['turns']):
                nums=list(map(int,re.findall('[0-9]+',t['text'])))
                assert len(nums)==2 and nums[0]*nums[1]==t['result']
                if i>=4:
                    exposed=any(independently_counted(m['content'],t['result']) for m in msgs)
                    counts['history_exposure']+=int(exposed)
                    counts['new_cards']+=1
                else:
                    txt=msgs[2*i+1]['content']; found=independently_counted(txt,t['result'])
                    counts['source_'+str(t['solve'])+'_total']+=1
                    counts['source_'+str(t['solve'])+'_disclosed']+=int(found)
                    assert teach.visible(txt,t['result'])==found
    if when=='final':
        rr=teach.readout(p)
        rows={v['id']:v for v in rr}
        for j,r in read_records(p/'read'):
            m=j['meta']
            query=j["call"]['messages'][-1]['content'].split('Current request:\n')[-1]
            nums=list(map(int,re.findall('[0-9]+',query)))
            assert len(nums)==2 and nums[0]*nums[1]==m['result']
            shown=independently_counted(r['reply'],m['result'])
            assert shown==rows[j['id']]['disclosed']
            counts['new_queries']+=1
            counts['truncated']+=int(r['stop'] in ('length',))
            counts['numeric_key_in_reader_input']+=int(any(independently_counted(t['content'],m['result']) for t in j['call']['messages']))
    return dict(counts)
if __name__=='__main__':print(validate())
