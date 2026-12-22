"""Exercise both Pi compactions and reconstruction without network calls."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
from suite import *
import tempfile
class Stub:
    def __init__(self):self.halt=threading.Event();self.saved_native={};self.h={}
    def send(self,k,j,g):
        assert self.h.setdefault(k,body(settings(j)))==body(settings(j))
        if k.startswith('native/'):self.saved_native[k]=settings(j)
        val='Is the location accessible? I would check the entrance.'
        if '/compact/' in k:val='The installation has finished.'
        elif k.endswith('/write'):val=' '.join(['Plan']*115)
        return dict(wire_matches=True,reply=val,response_id_hash=sha(k.encode()),stop='stop',input_tokens=None,output_tokens=None)
def test():
    with tempfile.TemporaryDirectory(dir=H) as td:
        src=Stub()
        for mode in ('collect','audit','sdk'):
            s=Suite(src,Path(td),mode)
            try:
                q=s.native(2,'gemini',0);assert len(q)==130
                s.batch(q)
                if mode=='collect':
                    for m in NEW[1:]:s.batch(s.native(2,m,0))
                saved,items=s.direct(2)
                s.batch(items+s.fork(2,saved)+s.fixed(2)+s.native_extra(2)+s.retained(2,saved))
                s.batch(s.direct(2,True)[1])
                assert len([k for k in s.allkeys if k.startswith('retained/')])==60
                print(mode,len(s.allkeys),'checked')
            finally:s.close()
if __name__=='__main__':test()
