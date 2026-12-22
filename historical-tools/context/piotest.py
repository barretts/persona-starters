# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import subprocess, tempfile, os, json,sys,pathlib
sys.path.insert(0,str(pathlib.Path.cwd()))
import design as d
def go(w):
 with tempfile.TemporaryDirectory() as td:
  child=subprocess.Popen(['node',os.path.abspath('native/host.mjs')],cwd=td,env={'PATH':os.getenv('PATH'),'HOME':td,'PI_RUNTIME':os.getenv('EVAL_AGENTS_PREFIX')+'/pi/runtime'},text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
  def send(x):child.stdin.write(json.dumps(x)+'\n');child.stdin.flush()
  def read():return json.loads(child.stdout.readline())
  def cmd(n,op='prompt',**kw):
   send(dict(name=n,op=op,**kw)); v=read()
   if v['type']=='request':
    j=v['job']
    if op=='compact':print(j['system'][:112],j['messages'][0]['content'][:105].replace('\n',' '),len(j['messages'][0]['content']))
    send(dict(reply=('In brief: all done.' if op=='compact' else 'It is done. Thanks.'),input_tokens=None,output_tokens=None,wire_matches=True,stop='stop'))
    v=read()
   return v
  send(dict(op='init',writer=w,system=d.SYSTEM))
  read()
  cmd('a','open',record=d.seed(0,0))
  cmd('a',text='Try one.',limit=None)
  cmd('a',text=d.records(0,160)[0]['content'],limit=None)
  v=cmd('a',text=d.CLOSE[0]['content'],limit=None)
  print(w,v['facts']['system'].replace('\n',' '),v['proof']['branch'][-1]['role'])
  cmd('b','fork',source='a')
  cmd('a',text=d.prompt('persona','free'),limit=None)
  post=cmd('b','compact')
  print(post['facts']['roles'],post['proof']['events'][-1], post['facts']['keep'])
  cmd('c','open',record=post['facts']['messages'])
  cmd('d','fork',source='b')
  for n in ['b','c','d']:
   v=cmd(n,text=d.prompt('persona','free'),limit=None)
   print(n,len(v['facts']['messages']),v['facts']['compactCount'])
  for i in range(5):cmd('d',text='Log check '+str(i)+'.',limit=None)
  cmd('d','compact')
  child.stdin.close();assert child.wait(timeout=5)==0
go('mini')
