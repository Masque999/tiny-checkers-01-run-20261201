import json,os,urllib.request as r,urllib.error as E
U=os.environ.get("MAKEFUN_ENV_URL") or exit("no env")
R=[i//4 for i in range(32)]
F=[(i%4)*2+R[i]%2 for i in range(32)]
ST=[];JP=[]
for i in range(32):
 s=[];j=[]
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  f=F[i]+df;t=R[i]+dr
  s.append(t*4+f//2 if 0<=f<8 and 0<=t<8 else -1)
  a=F[i]+2*df;b=R[i]+2*dr
  j.append((t*4+f//2,b*4+a//2) if 0<=a<8 and 0<=b<8 else None)
 ST.append(s);JP.append(j)
V=[1,2,-1,-2]
M=[100+8*R[i]+4*(R[i]==0)+12*(R[i]==6) for i in range(32)]
K=[170+2*(6-abs(2*F[i]-7)) for i in range(32)]
def ev(b,s):
 v=0;n=0;md=0;A=[];B=[]
 for i,p in enumerate(b):
  if p==1:v+=M[i];md+=100;n+=1
  elif p==-1:v-=M[31-i];md-=100;n+=1
  elif p==2:v+=K[i];md+=170;n+=1;A.append(i)
  elif p==-2:v-=K[i];md-=170;n+=1;B.append(i)
 if n<=6 and A and B:
  g=(md>0)-(md<0)
  for x in A:
   for y in B:
    v+=g*((12-abs(F[x]-F[y])-abs(R[x]-R[y]))*4+(25 if F[y]%7==0 or R[y]%7==0 else 0))
 v+=md*(24-n)//32
 return v*s
def ds(p,s):return range(4) if abs(p)==2 else (0,1) if s==1 else (2,3)
def jumps(b,i,p,path,out,s):
 got=0
 for d in ds(p,s):
  j=JP[i][d]
  if j and b[j[1]]==0 and b[j[0]]*s<0:
   got=1;w=b[j[0]];b[j[0]]=0;b[i]=0
   if abs(p)==1 and R[j[1]]==(7,0)[s<0]:
    b[j[1]]=2*s;out.append(path+[j[1]]);b[j[1]]=0
   else:
    b[j[1]]=p;path.append(j[1]);jumps(b,j[1],p,path,out,s);path.pop();b[j[1]]=0
   b[j[0]]=w;b[i]=p
 if not got and len(path)>1:out.append(list(path))
def cap(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jumps(b,i,p,[i],c,s)
 return c
def gen(b,s):
 c=cap(b,s)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in ds(p,s):
    t=ST[i][d]
    if t>=0 and b[t]==0:m.append([i,t])
 return m
def apply(b,path):
 n=list(b);p=n[path[0]];n[path[0]]=0
 for a,c in zip(path,path[1:]):
  if abs(R[c]-R[a])==2:
   m=(R[a]+R[c])//2;f=(F[a]+F[c])//2;n[m*4+f//2]=0
 n[path[-1]]=p
 if abs(p)==1 and R[path[-1]]==(7,0)[p<0]:n[path[-1]]=2*p
 return n
N=[0];BUD=40000;TT={};KL={}
class Done(Exception):pass
def ck():
 N[0]+=1
 if N[0]>BUD:raise Done
def qs(b,s,al,be,pl):
 ck()
 v=ev(b,s)
 if v>=be:return v
 if v>al:al=v
 ms=cap(b,s)
 if not ms:
  if not any(p*s>0 for p in b):return -10000+pl
  return al
 for m in ms:
  v=-qs(apply(b,m),-s,-be,-al,pl+1)
  if v>al:al=v
  if al>=be:break
 return al
def sr(b,s,dep,al,be,pl):
 ck()
 if dep==0:return qs(b,s,al,be,pl)
 key=(tuple(b),s)
 e=TT.get(key)
 if e and e[0]>=dep:
  if e[2]==2:return e[1]
  if e[2]==1:
   if e[1]>=be:return e[1]
   if e[1]>al:al=e[1]
  if e[2]==0:
   if e[1]<=al:return e[1]
   if e[1]<be:be=e[1]
 ms=gen(b,s)
 if not ms:return -10000+pl
 ms=sorted(ms,key=len,reverse=True)
 k=KL.get(pl)
 if k and k in ms:ms.remove(k);ms.insert(0,k)
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 o=al;best=ms[0]
 for m in ms:
  v=-sr(apply(b,m),-s,dep-1,-be,-al,pl+1)
  if v>al:al=v;best=m
  if al>=be:break
 if al>=be and len(best)==2:KL[pl]=best
 if len(TT)>3e5:TT.clear()
 TT[key]=(dep,al,0 if al<=o else 1 if al>=be else 2,best)
 return al
def choose(pos,legal):
 q=pos.split()
 b=[V["bBwW".index(ch)] if ch!="." else 0 for ch in q[0]]
 s=1 if q[1]=="b" else -1
 rms=[]
 for mv in legal:
  p=[]
  for k in range(0,len(mv),2):
   f=ord(mv[k])-97;t=int(mv[k+1])-1;p.append(t*4+f//2)
  rms.append(p)
 if len(rms)==1:return [legal[0]]
 N[0]=0;best=rms[0];o=sorted(rms,key=len,reverse=True)
 for d in range(1,10):
  try:
   al=-10**9;cur=None
   for m in o:
    v=-sr(apply(b,m),-s,d-1,-10**9,-al,1)
    if v>al:al=v;cur=m
   best=cur
  except Done:break
 return ["".join(chr(97+F[i])+str(R[i]+1) for i in m) for m in [best]+[x for x in o if x!=best]]
def post(p,body):
 q=r.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with r.urlopen(q) as w:return json.load(w)
 except E.HTTPError:
  return {"_err":1}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g["status"]=="your_move":
  for mv in choose(g["position"],g["legal_moves"]):
   h=post("/move",{"game":g["game"],"move":mv})
   if "_err" not in h:break
  else:h={"status":"over"}
  g=h
