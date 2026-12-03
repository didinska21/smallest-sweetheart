import glob,json,os,re
w=re.compile(r'[^\W_]+').findall
def n(s):return dict.fromkeys(t for t in w(s)if t[0].isupper()and t!='I')
def l(s):return[t.lower() for t in w(s)]
e=os.getenv
i=e('MAKEFUN_INPUT_DIR','/input')
o=e('MAKEFUN_OUTPUT_DIR','/output')
p=glob.glob(i+'/*.in')[0]
d=json.load(open(p,encoding='utf-8'))
m={t.lower() for t in w(d['message'])if len(t)>2}
r={}
c=''
for h in d['history']:
 if h.startswith('user: '):
  s=h[6:]
  if any(len(t)>2 and t.lower() in m for t in w(s)):r.update(n(s))
 else:c=h[11:]
r=' '.join([d['name']+',',dict(happy='yay',sad='sorry',tired='rest',anxious='breathe',angry='vent',excited='thrilling',lonely='company',bored='game')[d['mood']],*r])
if l(r)==l(c):r+=' yes'
a=[]
for t in n(d['message']):
 if a and len(a[-1]+' '+t)<=100:a[-1]+=' '+t
 else:a.append(t)
os.makedirs(o,exist_ok=True)
open(o+p[len(i):-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':a},ensure_ascii=False)+'\n')
