import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
def P(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception:sys.exit(1)
R=[i>>2 for i in range(32)]
L=[(i&3)*2+((i>>2)&1) for i in range(32)]
def t(i,d,g):
 r,f=R[i],L[i];a,b=r+d,f+g;return a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 else -1
S=[[t(i,d,g)for d,g in((1,-1),(1,1),(-1,-1),(-1,1))]for i in range(32)]
J=[[t(i,2*d,2*g)for d,g in((1,-1),(1,1),(-1,-1),(-1,1))]for i in range(32)]
D={1:(0,1),0:(2,3)}
KL=[0]*64
HI=[0]*1024
M=100000
T={}
N=[0]
G=25000
class A(Exception):pass
def Y(b,w,k,q,f,t,c,r):
 if q:b^=1<<f|1<<t;w&=~c
 else:w^=1<<f|1<<t;b&=~c
 if k>>f&1:k^=1<<f|1<<t
 elif r:k|=1<<t
 return b,w,k
def X(b,w,k,q,f,t,c,n,o):
 if(not n)and((R[t]==7)if q else(R[t]==0)):
  o.append((f,t,c,1));return
 p=w if q else b;v=b|w;d=(0,1,2,3)if n else D[q];h=0
 for a in d:
  m=S[t][a];l=J[t][a]
  if m>=0 and l>=0 and(p>>m)&1 and not(v>>l)&1:
   h=1;nb,nw,nk=Y(b,w,k,q,t,l,1<<m,0);X(nb,nw,nk,q,f,l,c|1<<m,n,o)
 if not h:o.append((f,t,c,0))
def C(b,w,k,q):
 o=[];p=w if q else b;v=b|w;x=b if q else w
 while x:
  j=x&-x;s=j.bit_length()-1;x&=x-1;n=(k>>s)&1
  for a in((0,1,2,3)if n else D[q]):
   m=S[s][a];l=J[s][a]
   if m>=0 and l>=0 and(p>>m)&1 and not(v>>l)&1:
    nb,nw,nk=Y(b,w,k,q,s,l,1<<m,0);X(nb,nw,nk,q,s,l,1<<m,n,o)
 return list(dict.fromkeys(o))
def V(b,w,k,q):
 o=[];p=b if q else w;v=b|w;x=p
 while x:
  j=x&-x;s=j.bit_length()-1;x&=x-1;n=(k>>s)&1
  for a in((0,1,2,3)if n else D[q]):
   t=S[s][a]
   if t>=0 and not(v>>t)&1:o.append((s,t,0,(not n)and((R[t]==7)if q else(R[t]==0))))
 return o
def W(b,w,k,q):
 c=C(b,w,k,q)
 return(c,[])if c else([],V(b,w,k,q))
def H(b,w,k):
 s=0;m=0;t=0;x=b|w
 while x:
  j=x&-x;i=j.bit_length()-1;x&=x-1;t+=1;g=1 if(b>>i)&1 else-1;u=150 if(k>>i)&1 else 100;c=6-abs(2*L[i]-7)
  v=u+c*2 if(k>>i)&1 else u+(a:=(R[i]if g>0 else 7-R[i]))*4+c+6*(a==0);m+=g*u;s+=g*v
 return s+m*(24-t)//96
def K(b,w,k,q,d,a,e,n,y):
 N[0]+=1
 if N[0]>G:raise A
 if n>=40:return 0
 z=b|w<<32|k<<64|q<<96;t=T.get(z);m=None
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  if t[1]==1 and t[2]>a:a=t[2]
  if t[1]==2 and t[2]<e:e=t[2]
  if a>=e:return t[2]
  m=t[3]
 c,v=W(b,w,k,q)
 if not c and not v:return-M+y
 if d<=0 and not c:
  s=H(b,w,k);return s if q else-s
 o=c if c else v
 u=y&63
 o.sort(key=lambda x:(x!=m,x!=KL[u],-HI[x[0]*32+x[1]],-x[2].bit_count(),not x[3]))
 h=-M;j=None;z2=0
 for f,t,p,r in o:
  nb,nw,nk=Y(b,w,k,q,f,t,p,r);s=0 if p else n+1;d2=-K(nb,nw,nk,not q,d-1,(-a-1 if z2 else-e),-a,s,y+1)
  if z2 and a<d2<e:d2=-K(nb,nw,nk,not q,d-1,-e,-a,s,y+1)
  z2=1
  if d2>h:h=d2;j=(f,t,p,r)
  if h>a:a=h
  if a>=e:
   if not p:KL[u]=(f,t,p,r);HI[f*32+t]+=d*d
   break
 T[z]=(d,1 if h>=e else 2 if h<=a else 0,h,j)
 if len(T)>60000:T.clear()
 return h
def O(p):
 s=p.split();b=w=k=0
 for i,ch in enumerate(s[0]):
  if ch=="b":b|=1<<i
  elif ch=="B":b|=1<<i;k|=1<<i
  elif ch=="w":w|=1<<i
  elif ch=="W":w|=1<<i;k|=1<<i
 return b,w,k,s[1]=="b",int(s[2])
def U(v):
 a=[]
 for j in range(0,len(v),2):
  f=F.index(v[j]);r=int(v[j+1])-1;a.append(r*4+(f-(r&1))//2)
 return a
def I(b,w,k,q,p):
 f=p[0];c=0;r=0
 for a,t in zip(p,p[1:]):
  if abs(R[t]-R[a])==2:
   m=(R[a]+R[t])//2;g=(L[a]+L[t])//2;c|=1<<(m*4+(g-(m&1))//2)
  if(not((k>>f)&1))and((R[t]==7 and q)or(R[t]==0 and not q)):r=1
 return Y(b,w,k,q,f,p[-1],c,r)
def Z(p,l):
 b,w,k,q,n=O(p)
 if len(l)==1:return l[0]
 h=[]
 for v in l:
  a=U(v);nb,nw,nk=I(b,w,k,q,a);h.append((v,nb,nw,nk,0 if any(abs(R[t]-R[s])==2 for s,t in zip(a,a[1:]))else n+1))
 m=l[0];N[0]=0;d=1
 try:
  while d<=30:
   o=-M;g=m
   for v,nb,nw,nk,s in h:
    x=-K(nb,nw,nk,not q,d-1,-M,-o,s,1)
    if x>o:o=x;g=v
   m=g;d+=1
 except A:pass
 return m
if __name__=="__main__":
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  c=0
  while g["status"]=="your_move":
   c+=1;G=25000 if c<41 else 12000
   g=P("/move",{"game":g["game"],"move":Z(g["position"],g["legal_moves"])})
