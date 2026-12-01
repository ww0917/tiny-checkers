import json,os,sys,random
import urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
K=175;L=10000;D=14;M=100000
R=[i//4 for i in range(32)];F=[(i%4)*2+R[i]%2 for i in range(32)]
N=["abcdefgh"[F[i]]+str(R[i]+1) for i in range(32)]
A=(1,1,-1,-1);B=(-1,1,-1,1)
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)];W=[[-1]*4 for _ in range(32)]
for i in range(32):
 for d in range(4):
  r,f=R[i]+A[d],F[i]+B[d]
  if 0<=r<8 and 0<=f<8 and (r+f)%2==0:
   t=r*4+f//2;S[i][d]=t
   r2,f2=r+A[d],f+B[d]
   if 0<=r2<8 and 0<=f2<8:J[i][d]=r2*4+f2//2;W[i][d]=t
PM=[R[i]*6+(F[i]in(3,4))*3+(R[i]==0)*4+(R[i]==6)*8 for i in range(32)]
PK=[round(6-(abs(F[i]-3.5)+abs(R[i]-3.5)))*2 for i in range(32)]
V=[[0]*32 for _ in range(5)]
for i in range(32):
 V[3][i]=100+PM[i];V[4][i]=K+PK[i];V[1][i]=-(100+PM[31-i]);V[0][i]=-(K+PK[31-i])
R=random.Random(42)
Z=[[R.getrandbits(64) for _ in range(32)]for _ in range(5)];Y=R.getrandbits(64)
H=[0]*1024
def jp(b,i,p,s):
 o=[]
 def c(x,q,k):
  a=0
  for d in range(4):
   if abs(p)==1 and A[d]*s<0:continue
   m,l=W[x][d],J[x][d]
   if l<0 or b[l] or not b[m] or b[m]*s>0:continue
   a=1
   if abs(p)==1 and((s==1 and l>=28)or(s==-1 and l<4)):o.append((q+(l,),k+(m,)));continue
   v=b[m];b[x],b[m],b[l]=0,0,p;c(l,q+(l,),k+(m,));b[l],b[m],b[x]=0,v,p
  if not a and k:o.append((q,k))
 c(i,(i,),())
 return o
def gn(b,s):
 c=[]
 for i in range(32):
  p=b[i]
  if p and p*s>0:c+=jp(b,i,p,s)
 if c:return c
 m=[]
 for i in range(32):
  p=b[i]
  if p and p*s>0:
   for d in range(4):
    if abs(p)==1 and A[d]*s<0:continue
    t=S[i][d]
    if t>=0 and not b[t]:m.append(((i,t),()))
 return m
def do(b,m,e,h):
 q,k=m;p=b[q[0]];b[q[0]]=0;v=[]
 e-=V[p+2][q[0]];h^=Z[p+2][q[0]]
 for c in k:
  v.append(b[c]);e-=V[b[c]+2][c];h^=Z[b[c]+2][c];b[c]=0
 w=2 if p==1 and q[-1]>=28 else -2 if p==-1 and q[-1]<4 else p
 b[q[-1]]=w;e+=V[w+2][q[-1]];h^=Z[w+2][q[-1]]
 return (p,w,v),e,h^Y
def un(b,m,f):
 q,k=m;p,w,v=f;b[q[-1]]=0;b[q[0]]=p
 for c,x in zip(k,v):b[c]=x
class X(Exception):pass
C=[0];T={}
def sc(b,s,d,a,be,e,h,nc,pl):
 C[0]+=1
 if C[0]>L:raise X
 if nc>=40:return 0
 t=T.get(h)
 if t and t[0]>=d and t[4]>=nc:
  v,f=t[1],t[2]
  if f==0:return v
  if f==1:a=max(a,v)
  else:be=min(be,v)
  if a>=be:return v
 m=gn(b,s)
 if not m:return -(M-pl)
 if d<=0 and not m[0][1] or pl>60:return(e*s+4)*(48-sum(map(bool,b)))/24
 if t and len(t)>3:
  z=t[3]
  if z in m:m.remove(z);m.insert(0,z)
 if m[0][1]:m.sort(key=lambda x:-sum(-V[b[c]+2][c] for c in x[1]))
 else:m.sort(key=lambda x:-H[x[0][0]*32+x[0][-1]])
 bs=-M;bm=m[0];al=a
 for x in m:
  f,e2,h2=do(b,x,e,h)
  v=-sc(b,-s,d-1,-be,-al,e2,h2,0 if x[1] else nc+1,pl+1)
  un(b,x,f)
  if v>bs:bs=v;bm=x
  if v>al:al=v
  if al>=be:
   if not x[1]:H[x[0][0]*32+x[0][-1]]+=1<<d
   break
 if abs(bs)<M-1000:
  fl=1 if bs>=be else 2 if bs<=a else 0
  if not(t and t[0]>d):T[h]=(d,bs,fl,bm,nc)
 return bs
def ch(ps,lg):
 p=ps.split();b=[0]*32
 for i,c in enumerate(p[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 s=1 if p[1]=='b' else -1;nc=int(p[2])
 e=sum(V[x+2][i] for i,x in enumerate(b) if x)
 h=0
 for i,x in enumerate(b):
  if x:h^=Z[x+2][i]
 if s<0:h^=Y
 mv=gn(b,s);bt={''.join(N[q] for q in x[0]):x for x in mv}
 lm=[bt[t] for t in lg if t in bt]
 if len(lm)<=1:return lg[0]
 C[0]=0;bs=lm[0];od=lm
 for d in range(1,D+1):
  try:
   q=[];al=-M
   for x in od:
    f,e2,h2=do(b,x,e,h)
    v=-sc(b,-s,d-1,-M,-al,e2,h2,0 if x[1] else nc+1,1)
    un(b,x,f);q.append((v,x))
    if v>al:al=v
   q.sort(key=lambda z:-z[0]);bs=q[0][1];od=[x for _,x in q]
  except X:break
 return ''.join(N[q] for q in bs[0])
def po(p,y):
 q=u.Request(U+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except e.HTTPError as ex:sys.exit(f"{p}: HTTP {ex.code}")
while 1:
 g=po('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=po('/move',{'game':g['game'],'move':ch(g['position'],g['legal_moves'])})
 print('game',g['game'],g['outcome'],g['reason'],file=sys.stderr)
