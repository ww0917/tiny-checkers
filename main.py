import os,json,urllib.request as U
E=os.environ.get
S=[[]for _ in range(32)];J=[[]for _ in range(32)];M=[[0]*32 for _ in range(32)];P=[0]*32;K=[0]*32
for i in range(32):
 r,f=i//4,2*(i%4)+(i//4&1)
 P[i]=4*r+(2 if f in(3,4)else 0)+(6 if r==0 else 0)
 K[i]=(7-abs(2*f-7))//2+(7-abs(2*r-7))//2
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   x=a*4+((b-(a&1))//2);S[i].append(x)
   c,e=r+2*dr,f+2*df
   if 0<=c<8 and 0<=e<8:
    y=c*4+((e-(c&1))//2);J[i].append((x,y));M[i][y]=x
def jm(b,i,p,q,o):
 g=0
 for a,l in J[i]:
  if p&1 and(p<3)!=(a//4>i//4):continue
  v=b[a]
  if v and(v<3)!=(p<3)and not b[l]:
   g=1;b[l]=p;b[i]=0;b[a]=0
   if p&1 and l//4==(7 if p<3 else 0):o.append(q+[l])
   else:jm(b,l,p,q+[l],o)
   b[i]=p;b[l]=0;b[a]=v
 if not g and len(q)>1:o.append(q)
def gn(b,s):
 c=[];o=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):
   jm(b,i,p,[i],c)
   for l in S[i]:
    if p&1 and(p<3)!=(l//4>i//4):continue
    if not b[l]:o.append([i,l])
 return(c,1)if c else(o,0)
def mk(b,m):
 p=b[m[0]];b[m[0]]=0;z=[]
 for a,c in zip(m,m[1:]):
  if abs(c//4-a//4)==2:
   j=M[a][c];z.append((j,b[j]));b[j]=0
 b[m[-1]]=2 if p==1 and m[-1]//4==7 else 4 if p==3 and m[-1]//4==0 else p
 return p,z
def un(b,m,p,z):
 b[m[0]]=p;b[m[-1]]=0
 for j,q in z:b[j]=q
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   v=(100 if p&1 else 170)+(P[i] if p&1 else K[i])if p<3 else(100 if p&1 else 170)+(P[31-i]if p&1 else K[31-i])
   t+=v if p<3 else-v
 t+=t*(24-n)//32
 return t*s
T={};H=[[0]*32 for _ in range(32)];N=0;L=20000
class X(Exception):pass
def sr(b,s,d,a,be):
 global N;N+=1
 if N>L:raise X
 k=(bytes(b),s);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms,cp=gn(b,s)
 if not ms:return-9999
 if d<1 and not cp:return ev(b,s)
 a0=a;bs=-10**9;bm=0;fl=2;o=[]
 for m in ms:
  v=H[m[0]][m[-1]]
  if e and m==e[3]:v+=999999
  if cp:
   for x,y in zip(m,m[1:]):
    if abs(y//4-x//4)==2:v+=100 if b[M[x][y]]&1 else 170
  o.append((-v,m))
 o.sort();ms=[m for _,m in o]
 for m in ms:
  p,z=mk(b,m);v=-sr(b,-s,d-1,-be,-a);un(b,m,p,z)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   if not cp:H[m[0]][m[-1]]+=d*d
   fl=1;break
 else:fl=0 if bs>a0 else 2
 T[k]=(d,bs,fl,bm)
 return bs
def ch(b,s):
 ms,cp=gn(b,s)
 if len(ms)==1:return ms[0]
 global N;N=0;T.clear();bm=ms[0]
 for d in range(1,15):
  try:
   bs=-10**9
   for m in ms:
    p,z=mk(b,m);v=-sr(b,-s,d-1,-10**9,10**9);un(b,m,p,z)
    if v>bs:bs=v;bm=m
  except X:break
  ms.remove(bm);ms.insert(0,bm)
 return bm
C={'.':0,'b':1,'B':2,'w':3,'W':4}
def nm(i):
 r,f=i//4,2*(i%4)+(i//4&1);return chr(97+f)+str(r+1)
def po(p,o):
 q=U.Request(E('MAKEFUN_ENV_URL')+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'});return json.load(U.urlopen(q))
def main():
 while 1:
  g=po('/game',{})
  if g.get('status')=='done':return
  n=g['game']
  while g.get('status')=='your_move':
   q=g['position'].split(' ');b=bytearray(C[c]for c in q[0]);s=1 if q[1]=='b' else-1
   mv=''.join(nm(i)for i in ch(b,s))
   try:g=po('/move',{'game':n,'move':mv})
   except Exception:g=po('/move',{'game':n,'move':g['legal_moves'][0]})
main()
