import json,os,re
W=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
e=os.environ
i=e.get('MAKEFUN_INPUT_DIR')or'/input';o=e.get('MAKEFUN_OUTPUT_DIR')or'/output'
f=os.listdir(i)[0];c=json.load(open(os.path.join(i,f),encoding='utf-8'))
m={w.lower()for w in W(c['message'])if len(w)>2}
u=[];p=''
for h in c['history']:
 if h[:6]=='user: ':u.append(h[6:])
 elif h[:11]=='companion: ':p=h[11:]
r=[]
for l in u:
 if any(len(w)>2 and w.lower()in m for w in W(l)):
  for n in N(l):
   if n not in r:r.append(n)
s='Oh %s, %s!'%(c['name'],M[c['mood']])
if r:s+=' I remember %s.'%' '.join(r)
q=' '.join(w.lower()for w in W(p))
while q and' '.join(w.lower()for w in W(s))==q:s+=' again'
b=[];t=''
for n in N(c['message']):
 if t and len(t)+1+len(n)>100:b.append(t);t=n
 else:t=t+' '+n if t else n
if t:b.append(t)
d=f[:-3]if f.endswith('.in')else f
open(os.path.join(o,d+'.out'),'w').write(json.dumps({'reply':s,'remember':b})+'\n')
