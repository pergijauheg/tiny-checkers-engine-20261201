import json,os,sys,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
R=[i//4 for i in range(32)]
C=[(i%4)*2+i//4%2 for i in range(32)]
Q={}
for i in range(32):Q[R[i],C[i]]=i
D=(1,1,-1,-1);F=(-1,1,-1,1)
J=[];S=[]
for i in range(32):
 r,c=R[i],C[i];j=[];s=[]
 for d in range(4):
  a,b=r+D[d],c+F[d];e,f=r+2*D[d],c+2*F[d]
  s.append(Q.get((a,b),-1));j.append((Q[a,b],Q[e,f])if(e,f)in Q else(-1,-1))
 J.append(tuple(j));S.append(tuple(s))
A=[-1]*1024
for a in range(32):
 for b in range(32):
  if abs(R[a]-R[b])==2 and abs(C[a]-C[b])==2:A[a*32+b]=Q[(R[a]+R[b])//2,(C[a]+C[b])//2]
M=[R[i]*8+3-abs(C[i]-3)for i in range(32)]
W=[(7-R[i])*8+3-abs(C[i]-3)for i in range(32)]
K=[7-abs(R[i]-3)-abs(C[i]-3)for i in range(32)]
H=[abs(R[a]-R[b])==2 for a in range(32)for b in range(32)]
V={1:(0,1),-1:(2,3)};U=(0,1,2,3)
def c(b,s,i,p,t,o):
 w=abs(p)==1
 for d in V[s] if w else U:
  m,l=J[i][d]
  if m<0 or b[l] or b[m]*s>=0:continue
  q=b[m];b[m]=0;b[i]=0;b[l]=p;n=t+(l,)
  if w and(R[l]==7 if s>0 else R[l]==0):b[l]=2*s;o.append(n)
  else:
   k=len(o);c(b,s,l,p,n,o)
   if len(o)==k:o.append(n)
  b[l]=0;b[i]=p;b[m]=q
def g(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:c(b,s,i,p,(i,),o)
 if o:return o
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in V[s] if abs(p)==1 else U:
    l=S[i][d]
    if l>=0 and not b[l]:m.append((i,l))
 return m
def y(b,s,t):
 p=b[t[0]];b[t[0]]=0;z=[]
 for k in range(1,len(t)):
  a,q=t[k-1],t[k]
  if H[a*32+q]:
   m=A[a*32+q];z.append((m,b[m]));b[m]=0
 w=abs(p)==1 and(R[t[-1]]==7 if s>0 else R[t[-1]]==0)
 b[t[-1]]=2*s if w else p
 return p,z,w
def n(b,s,t,v):
 p,z,w=v;b[t[-1]]=0;b[t[0]]=p
 for m,q in z:b[m]=q
def e(b):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+M[i]+(8 if R[i]==0 else 0)
  elif p==2:t+=300+2*K[i]
  elif p==-1:t-=100+W[i]+(8 if R[i]==7 else 0)
  elif p==-2:t-=300+2*K[i]
 return t
class X(Exception):pass
N=0;L=25000;T={}
def f(b,s,d,a,x,p):
 global N
 N+=1
 if N>L:raise X
 m=g(b,s)
 if not m:return -9000+p
 if d<=0:
  if len(m[0])>1 and H[m[0][0]*32+m[0][1]]:pass
  else:return e(b)*s
 k=(tuple(b),s,d);q=T.get(k)
 v=q[3]if q else None
 if q and q[0]>=d:
  j=q[1];u=q[2]
  if u==0 or(u==1 and j>=x)or(u==2 and j<=a):return j
 m.sort(key=lambda t:(t!=v,-len(t)))
 I=a
 r=-100000;z=None
 for t in m:
  v=y(b,s,t)
  try:o=-f(b,-s,d-1,-x,-a,p+1)
  finally:n(b,s,t,v)
  if o>r:r=o;z=t
  if r>a:a=r
  if a>=x:break
 if z and abs(r)<8000:T[k]=(d,r,0 if I<r<x else(1 if r>=x else 2),z)
 return r
def h(b,s):
 global N,T
 m=g(b,s)
 if not m:return
 if len(m)==1:return "".join("abcdefgh"[C[i]]+str(R[i]+1)for i in m[0])
 T={};N=0;B=m[0]
 for d in(2,4,6,8,10):
  try:
   q=None;v=-100000;a=-100000
   for t in sorted(m,key=lambda t:-len(t)):
    w=y(b,s,t)
    try:o=-f(b,-s,d-1,-100000,-a,1)
    finally:n(b,s,t,w)
    if o>v:v=o;q=t
    if o>a:a=o
   if q:B=q
  except X:break
 return "".join("abcdefgh"[C[i]]+str(R[i]+1)for i in B)
def P(p,y):
 q=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as z:sys.exit(str(z))
while 1:
 G=P("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  s=G["position"].split()
  B=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[j]for j in s[0]]
  v=h(B,1 if s[1]=="b" else -1)
  if v is None:v=G["legal_moves"][0]
  elif v not in G["legal_moves"]:v=max(G["legal_moves"],key=len)
  G=P("/move",{"game":G["game"],"move":v})
