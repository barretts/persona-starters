"""Offline full schedule, costing and scoring test using only artificial receipts."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import chain
import contextlib, tempfile
from suite import *
import measure_extension as score, workload, phases
class DummyHost:
    def __init__(self,m,ask):self.model=m;self.ask=ask;self.sessions={}
    def open(self,n,base):self.sessions[n]=list(base)
    def record(self,n):return list(self.sessions[n])
    def fork(self,n,old):self.open(n,self.record(old))
    def drop(self,n):self.sessions.pop(n)
    def prompt(self,n,key,text,limit):
        j=pi.primary_job(self.model,self.record(n),text,limit)
        reply=self.ask(key,j)['reply'];self.sessions[n].extend([d.user(text),d.assistant(reply)]);return reply
    def compact(self,n,key):
        old=self.record(n)
        resp=self.ask(key,pi.primary_job(self.model,old,'Summary for schedule only',None))['reply']
        self.sessions[n]=[pi.wrapped(resp)]+old[-2:]
class Fake:
    def __init__(self):
        self.phase='';self.results={};self.halt=threading.Event();self.spent=None;self.pilot_data=[]
    def status(self):return dict(accepted=len(self.results))
    def send(self,k,j,g):
        if k in self.results:return self.results[k]
        text="What do you need? I'd check."
        if k.endswith('/write'):text=' '.join(['Recorded']*(100 if '/0/' in k else 30))
        o=dict(reply=text,stop='stop',response_id_hash=sha(k.encode()),input_tokens=None,output_tokens=None)
        self.results[k]=o
        if int(k.split('/')[1])<2:self.pilot_data.append((k,j,o,price(j,o)))
        return o
class Rehearsal(Suite):
    def native(self,i,m,side):
        todo=[]
        def ask(k,j):
            if '/read/' in k:self.addread(todo,'native/'+k,j);return {}
            return self.one('native/'+k,j)
        pi.source(i,m,side,DummyHost(m,ask),ask)
        return todo
def run():
    with tempfile.TemporaryDirectory(dir=H) as folder:
        l=Fake();s=Rehearsal(l,Path(folder))
        try:
            chain.initial.pilot(s)
            workload.pilotrows=None
            cost=workload.forecast(l)
            assert cost['projected_full_calls']>70000
            score.report(l,Path(folder)/'pilot',True)
            phases.main_blocks(s,'balanced',24)
            assert len(s.allkeys)==len(l.results)
            a={k for k in s.allkeys if int(k.split('/')[1])>=2}
            for label,n in [('native',1314*24),('quote',72*23),('fork',108*24),('retained',60*24)]:
                assert sum(k.startswith(label+'/') for k in a)==n,label
            cells,contrasts,calibration=score.report(l,Path(folder)/'test',False)
            assert len([k for k in contrasts if k.startswith('transfer/')])==21
            assert all(x['complete'] for x in calibration.values())
            assert all(cells[f'native/{w}/next/direct']['n']==96 for w in NEW)
            print('FULL OFFLINE MOCK PASSED',len(a),'main',len(l.pilot_data),'pilot',len(contrasts),'contrasts')
        finally:s.close()
if __name__=='__main__':run()
