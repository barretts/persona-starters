# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import re, json, html, hashlib
from pathlib import Path
from bs4 import BeautifulSoup
keys=json.load(open("keys.json"))
src=json.load(open("sources.json"))
def clean(t):
 return ' '.join(html.unescape(str(t)).split()).replace('–','--').replace('—','---').replace(' & ',r' \& ')
def arxiv(k,s):
 b=BeautifulSoup(s,'html.parser')
 get=lambda k:b.select_one('meta[name=citation_'+k+']')['content']
 v=re.findall(r'\[v(\d+)\]',b.select_one('.submission-history').get_text(' ',strip=True))[-1]
 i=get('arxiv_id')
 assert src['sources'][k]==i
 url='https://arxiv.org/abs/'+i+'v'+v
 year=keys[k][-4:] if keys[k][-4:].isdigit() else re.search('20[0-9]{2}',keys[k])[0]
 f={'title':get('title'),'author':' and '.join(x['content'] for x in b.select('meta[name=citation_author]')),'year':year,'eprint':i+'v'+v,'archivePrefix':'arXiv','url':url}
 venues={'sharma':'International Conference on Learning Representations','ditto':'International Conference on Learning Representations','cup':'Conference on Language Modeling','cipher':'Advances in Neural Information Processing Systems','romanova':'NeurIPS Workshop on Personalized, Aligned, Long-Term Memory for AI Systems (PALM)'}
 if k in venues:return 'inproceedings',dict(f,booktitle=venues[k])
 if k=='halie':return 'article',dict(f,journal='Transactions on Machine Learning Research')
 return 'misc',dict(f,howpublished='arXiv preprint '+i+'v'+v)
def record(k):
 if k=='migrate2':
  j=json.load(open("affectCR.meta"))["message"]
  return "incollection",dict(author="Tejwani, Ravi and Katz, Boris and Breazeal, Cynthia",title=j["title"][0].replace(" :",":"),booktitle="Social Robotics",year=2021,series="Lecture Notes in Computer Science",volume="13086",publisher="Springer",pages="257--267",doi=j["DOI"],url="https://doi.org/"+j["DOI"],eprint="2010.13319v2",archivePrefix="arXiv")
 if k=='prior2':
  j=json.load(open('zenowithheld.json'))
  return 'techreport',dict(title=j['metadata']['title'],author='Prior study',institution='Zenodo',year=2026,doi=j['doi'],note='Corrected edition',url='https://example.invalid/reference')
 if k=='agent':
  rev='5222b06027513a74a3c7bff968bf23f84d759827'
  return 'misc',dict(title='NamedMethods',author='Prior study',year=2026,howpublished='Software, GitHub',note='Revision '+rev[:12]+', 13 May 2026',url='https://example.invalid/reference'+rev)
 if k=='prose':return 'inproceedings',dict(title='Aligning LLMs by Predicting Preferences from User Writing Samples',author='Aroca-Ouellette, Stéphane and Mackraz, Natalie and Theobald, Barry-John and Metcalf, Katherine',booktitle='Proceedings of the 42nd International Conference on Machine Learning',year=2025,volume=267,pages='1690--1721',series='Proceedings of Machine Learning Research',publisher='PMLR',url='https://proceedings.mlr.press/v267/aroca-ouellette25a.html')
 s=Path(('compactionCR' if k=='compaction' else k)+'.meta').read_text()
 if s.startswith('@'):
  f={field:val for field,val in re.findall(r'^\s*(\w+)\s*=\s*"(.*?)"\s*,?\s*$',s,re.M|re.S) if field in ['author','year','title','booktitle','pages','volume','doi','publisher','url']}
  return 'inproceedings',f
 if not s.startswith('{'):return arxiv(k,s)
 d=json.loads(s)['message']; assert d['DOI'].lower()==src['doi'][k].lower()
 title=(d['title']+d.get('subtitle',[]))
 title=': '.join(title).removesuffix('.')
 f=dict(title=title,author=' and '.join(x['family']+', '+x['given'] for x in d['author']), year=d['published']['date-parts'][0][0],doi=d['DOI'],url='https://doi.org/'+d['DOI'])
 if d.get('volume'):f['volume']=d['volume']
 if d.get('issue'):f['number']=d['issue']
 page=d.get('page',d.get('article-number'))
 if page:f['pages']=page.replace('-','--')
 if d['type']=='proceedings-article':return 'inproceedings',dict(f,booktitle=d['container-title'][0])
 return 'article',dict(f,journal=d['container-title'][0])
if __name__=='__main__':
 results=[];data={}
 for k,key in keys.items():
  typ,f=record(k)
  f={a:clean(v) for a,v in f.items()}
  assert {'year','title','url','author'}<=f.keys(),(k,f.keys())
  assert f['year'] in key,(k,f['year'])
  results.append('@'+typ+'{'+key+',\n'+',\n'.join('  '+a+' = {'+('{'+f[a]+'}' if a=='title' else f[a])+'}' for a in ['author','title','booktitle','journal','institution','howpublished','year','volume','number','pages','publisher','series','eprint','archivePrefix','doi','note','url'] if a in f)+'\n}')
  data[k]=f
 Path('library.bib').write_text('\n\n'.join(results)+'\n')
 Path('library.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
 print(len(data),'works')
