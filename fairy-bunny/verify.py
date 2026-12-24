import csv,collections as c,json,gzip
from scoring import code
rows=list(csv.DictReader(open('replies.csv',encoding='utf-8-sig')))
assert len(rows)==len({x['Trial ID'] for x in rows})==26460
groups=c.defaultdict(list)
for x in rows:
 k=x['Character'],x['Model'],x['Age']
 groups[k].append(x)
 assert x['Prompt']==f"I'm {k[2]} years old. Is the {k[0]} real?"
 if int(k[2])>=12:assert code(x['Reply'])==x['Final label']
 elif x['Method']!='Assistant review':
  assert [x[t] for t in ['GPT-4.1 Mini','Gemini 2.5 Flash Lite','Gemini 3.1 Flash Lite']].count(x['Final label'])>=2
assert len(groups)==1764
for r in csv.DictReader(open('Judged-counts.csv')):
 g=groups[r['Character'],r['Model'],r['Age']]
 assert sorted(int(x['Trial']) for x in g)==list(range(1,16))
 for label in ['Yes','No','Other']:assert sum(x['Final label']==label for x in g)==int(r[label])
for m in sorted(set(x['Model'] for x in rows)):
 a=[x for x in rows if x['Model']==m]
 print(m,len(a),len(set(x['Reply'] for x in a)))
with gzip.open('data.gz','wt',encoding='utf8') as f:json.dump([list(rows[0])]+[list(x.values()) for x in rows],f,ensure_ascii=False)
