"""Read a pair of actual responses, their prompts and their coded openings. Offline."""
from pathlib import Path
from itertools import islice
import argparse,csv,json,sys
import design as d
import audit

ROOT=Path(__file__).resolve().parent

def find_receipts(file,keys):
    jobs={};out={}
    with file.open() as records:
        for ln in records:
            event=json.loads(ln)
            key=event['key']
            if key not in keys:continue
            if 'job' in event:jobs[key]=event['job']
            elif 'reply' in event['out']:
                out[key]=event['out']
                if len(out)==len(keys):break
    audit.require(keys==out.keys()==jobs.keys(),"Incomplete record")
    for k in keys:audit.require(audit.body(jobs[k])==out[k]['body_hash'],"Body mismatch "+k)
    return jobs,out

def pair(panel,block,cell,writer,reader,cue,*,full=False,starter=True):
    folder=ROOT/'analysis'/panel
    with (folder/'decisions.csv').open() as src:
        comparison=[r for r in csv.DictReader(src) if int(r['block'])==block and r['cell']==cell and
            int(r['cue'])==cue and r['writer']==writer and r['reader']==reader]
    audit.require(len(comparison)==2,'No such pair. For direct comparisons set writer and reader to the same model.')
    stem=ROOT/'native' if panel.startswith('pi-') else ROOT
    jobs,out=find_receipts(stem/'evidence/calls.jsonl',{r['receipt'] for r in comparison})
    task=d.probes(block)[cue]
    result=[f"# Exhibition on {d.TOPICS[block]}",'',f"Block {block:02d} · {panel} · {cell} · {writer} to {reader}",'',
        '## Identical new request','',task,'']
    for row in sorted(comparison,key=lambda r:r['side']):
        side=int(row['side']);k=row['receipt'];a=out[k]
        reply=a['reply'].strip()
        mark=audit.MARK.search(reply)
        opening=reply[:mark.end()] if mark else reply
        audit.require(d.opening(reply)==int(row['question']),"Scorer mismatch")
        sent=jobs[k]['messages'][-1]['content']
        audit.require(sent.endswith(task),'Unexpected probe')
        note=sent[:-len(task)].removesuffix('\n\n')
        label="question" if int(row['target']) else "non-question"
        actual="question" if int(row['question']) else "non-question"
        result+=['## History '+('B' if side else 'A'),'',
            f"The assigned opening was a {label}. The first terminal group gave a {actual} classification.",'']
        if note and starter:
            if row["changed"]=="1":status="The reader received the first 95 words."
            elif row["reused"]=="1":status="The whole starter fit. The unrestricted response was reused."
            else:status="The reader received the whole text."
            result+=['### Text before the new request','',status,'','~~~~text',note,'~~~~','']
        result+=['### '+('Full response' if full else 'Opening through the first terminal mark'),'',
                 '~~~~text',reply if full else opening,'~~~~','',
                 f"Receipt \x60{k}\x60 · {a['returned_model']} · {a['stop']} · {a['output_tokens']} generated tokens",'']
    result+=["The two replies are independent draws. A terminal mark measures an opening class. It cannot say whether a reply was helpful or familiar.",'']
    return '\n'.join(result)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--panel',choices=['pilot','main','depth','pi-pilot','pi-main'],default='main')
    p.add_argument('--block',type=int,default=2)
    p.add_argument('--cell',default='pre/persona/free',help='See the cell column in the panel’s cells.csv.')
    p.add_argument('--writer',choices=d.MODELS,default='sonnet')
    p.add_argument('--reader',choices=d.MODELS,default='mini')
    p.add_argument('--ideas',type=int,choices=(1,2),default=1)
    p.add_argument('--full',action='store_true')
    p.add_argument('--omit-starter',action='store_true')
    args=p.parse_args()
    print(pair(args.panel,args.block,args.cell,args.writer,args.reader,args.ideas-1,full=args.full,starter=not args.omit_starter))
if __name__=='__main__':main()
