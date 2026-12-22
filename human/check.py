"""Offline structural tests using invented data only. No actual human judgments."""
import json,collections,re,tempfile,pathlib
from packet import *
def expect_fail(key,records):
    try:score(key,records)
    except ValueError:return
    raise AssertionError('invalid response accepted')
def main():
    bank=bank_demo()
    bank['pairs'][0][0]['question']='</script><script>throw Error("data should be text")</script>'
    for pair in bank['pairs']:pair[0]['question']=bank['pairs'][0][0]['question']
    with tempfile.TemporaryDirectory() as tmp:
        out=pathlib.Path(tmp)/'test'
        key=create(bank,out,seed=43)
        counters=collections.defaultdict(collections.Counter);positions=collections.defaultdict(set)
        for pid,lookup in key['packets'].items():
            page=(out/'packets'/('study-'+pid+'.html')).read_text()
            assert '</script><script>throw' not in page
            pkt=json.loads(re.search('<script id="data" type="application/json">(.*?)</script>',page).group(1))
            assert set(pkt)=={'mode','packet','items'} and not any(t in page for t in ['"own"','"reader"','"method"','"index"','"pair"'])
            assert len(set(x['id'] for x in pkt['items']))==12
            for x in pkt['items']:
                m=lookup[x['id']];a=bank['pairs'][m['pair']][m['index']]
                assert x['texts'][m['own']]==a['replies'][m['method']][m['reader']]
                assert x['texts'][1-m['own']]==a['replies'][m['method']][1-m['reader']]
                counters[m['index']][m['method'],m['ask']]+=1
                positions[pid,m['method'],m['ask']].add(m['own'])
        assert all(len(c)==6 and set(c.values())=={2} for c in counters.values())
        assert len(positions)==72 and all(p=={0,1} for p in positions.values())
        for k in (0,.5,1,None):
            records=[]
            for pid,keys in key['packets'].items():
                data=[]
                for tid,m in keys.items():
                    v={1:m['own'],.5:m['reader']^m['own'],0:1-m['own'],None:None}[k]
                    data.append({'id':tid,'side':v,'familiar':'yes' if v is not None and m['ask']=='continuation' else None})
                records.append(dict(mode=key['mode'],packet=pid,answers=data))
            summary=score(key,records)
            for row in summary['summary']:
                if k is None:assert row['skipped']==row['planned'] and row['answered']==0
                else:assert row['own']==row['answered']*k==24*k and row['complete_paired_items']==12
            expect_fail(key,records+[records[0]])
            expect_fail(key,[{**records[0],'mode':'reviewed-study'}])
            assert sum(s['missing'] for s in score(key,records[1:])['summary'])==12
    print('QA passed: allocation, sides, redaction, inert data, exact 0/50/100%, skips, missingness, duplicate and demo rejection.')
if __name__=='__main__':main()
