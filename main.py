import json,os,sys,urllib.request as R
U=os.environ.get('MAKEFUN_ENV_URL') or sys.exit('no env')
F=[((i%4)*2+i//4%2,i//4)for i in range(32)]
X={c:i for i,c in enumerate(F)}
M=[(7-i//4)*4+3-i%4 for i in range(32)]
N=[[(X.get((f+a,r+b)),X.get((f+2*a,r+2*b)))for a,b in((1,1),(1,-1),(-1,1),(-1,-1))]for f,r in F]
PM=[6*(i//4)+(4 if 2<=F[i][0]<=5 else 0)+(15 if i//4==0 else 0)+(20 if i//4==6 else 0)for i in range(32)]
PK=[10 if 2<=F[i][0]<=5 and 2<=i//4<=5 else 0 for i in range(32)]
V={'.':0,'b':1,'B':2,'w':-1,'W':-2}
TT={};K={}
ND=0;LM=99999
class E(Exception):pass
def J(b,i,p,s,h,c,o):
 g=0
 for m,l in N[i]:
  if l is not None and b[l]==0 and b[m]*s<0 and(abs(p)==2 or F[m][1]-F[i][1]==s):
   g=1;e=b[m];b[m]=0;b[i]=0;b[l]=p
   if abs(p)==1 and F[l][1]==7*(s>0):o.append((h+(l,),c+(m,)))
   else:J(b,l,p,s,h+(l,),c+(m,),o)
   b[l]=0;b[m]=e;b[i]=p
 if not g and len(h)>1:o.append((h,c))
def gen(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,i,p,s,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   for m,l in N[i]:
    if m is not None and b[m]==0 and(abs(p)==2 or F[m][1]-F[i][1]==s):o.append(((i,m),()))
 return o
def ap(b,v):
 p=v[0];c=v[1];b=b[:];q=b[p[0]];b[p[0]]=0
 for x in c:b[x]=0
 if abs(q)==1 and F[p[-1]][1]==7*(q>0):q*=2
 b[p[-1]]=q;return b
def ev(b):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:t+=100+PM[i]
   elif p==2:t+=170+PK[i]
   elif p==-1:t-=100+PM[M[i]]
   elif p==-2:t-=170+PK[M[i]]
 return t+t*(24-n)//48 if n<24 else t
def qs(b,s,a,be):
 global ND;ND+=1
 if ND>LM:raise E
 v=s*ev(b)+4
 if v>=be:return be
 if v>a:a=v
 m=gen(b,s)
 if not m:return-9999
 if not m[0][1]:
  for x in m:
   if abs(b[x[0][0]])==1 and F[x[0][-1]][1]==7*(s>0):
    v=-qs(ap(b,x),-s,-be,-a)
    if v>=be:return be
    if v>a:a=v
  return a
 for x in m:
  v=-qs(ap(b,x),-s,-be,-a)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be):
 global ND;ND+=1
 if ND>LM:raise E
 k=(tuple(b),s);e=TT.get(k)
 if e and e[3]>=d:
  v,f,mv,_=e
  if f==0:return v
  if f==1:a=max(a,v)
  else:be=min(be,v)
  if a>=be:return v
 m=gen(b,s)
 if not m:return-9999-d
 if d<=0:return qs(b,s,a,be)
 km=K.get(d)
 m.sort(key=lambda x:(-len(x[1]),x!=km))
 if e and e[2] in m:m.remove(e[2]);m.insert(0,e[2])
 ao=a;bv=-99999;bm=m[0]
 for x in m:
  v=-sr(ap(b,x),-s,d-1,-be,-a)
  if v>bv:bv=v;bm=x
  if v>a:a=v
  if a>=be:K[d]=x;break
 TT[k]=(bv,1 if a>=be else 2 if bv<=ao else 0,bm,d)
 return bv
def root(b,s):
 global ND
 m=gen(b,s)
 if len(m)<2:return m
 if len(TT)>200000:TT.clear()
 ND=0;K.clear();bm=m[0];d=1
 m.sort(key=lambda x:(-len(x[1]),x))
 while 1:
  try:
   a=-99999;nb=bm
   for x in m:
    v=-sr(ap(b,x),-s,d-1,-99999,-a)
    if v>a:a=v;nb=x
   bm=nb;d+=1;m.remove(bm);m.insert(0,bm)
  except E:break
 return[bm]+[x for x in m if x!=bm]
def nm(i):return chr(97+F[i][0])+str(F[i][1]+1)
def ms(v):return''.join(nm(i)for i in v[0])
def post(p,y):
 q=R.Request(U+p,data=json.dumps(y).encode(),headers={'Content-Type':'application/json'})
 try:
  with R.urlopen(q)as r:return json.load(r)
 except Exception:return None
if __name__=='__main__':
 while 1:
  g=post('/game',{})
  if not g or g.get('status')=='done':break
  while g.get('status')=='your_move':
   z=g['position'].split();b=[V[c]for c in z[0]];s=1 if z[1]=='b' else-1
   L=g.get('legal_moves')or[]
   cs=[ms(v)for v in root(b,s)]
   cs=[c for c in cs if not L or c in L]or(L[:1]if L else cs)
   for mv in cs:
    g2=post('/move',{'game':g['game'],'move':mv})
    if g2:g=g2;break
   else:sys.exit('move failed')
  print('game',g.get('game'),g.get('outcome'),g.get('reason'),file=sys.stderr)
 print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
