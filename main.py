import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
w=re.compile(r'[^\W_]+')
def W(s):return w.findall(s)
def N(s):return[x for x in W(s)if x!='I'and x[0].isupper()]
i=[f for f in os.listdir('/input')if f.endswith('.in')][0]
d=json.load(open('/input/'+i))
m=d['message'];mw={x.lower()for x in W(m)if len(x)>=3}
u=[h[6:]for h in d['history']if h.startswith('user: ')]
c=[h[11:]for h in d['history']if h.startswith('companion: ')]
b=[l for l in u if any(x.lower()in mw for x in W(l)if len(x)>=3)]
r=[]
for l in b:
 for n in N(l):
  if n not in r:r.append(n)
p=d['name']+', '+M[d['mood']]+'!'
if r:p+=' I remember '+' '.join(r)+'.'
if c and[x.lower()for x in W(p)]==[x.lower()for x in W(c[-1])]:p+=' truly.'
rem=[];cur=''
for n in dict.fromkeys(N(m)):
 s=n if not cur else cur+', '+n
 if len(s)>95:rem.append(cur);cur=n
 else:cur=s
if cur:rem.append(cur)
os.makedirs('/output',exist_ok=True)
open('/output/'+i[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':p,'remember':rem},ensure_ascii=False)+'\n')
