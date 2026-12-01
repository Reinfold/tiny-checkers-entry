import json,os,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or exit("e")
M=(1<<64)-1;A=0x101010101010101;H=0x8080808080808080
C=(0,3,6,9,9,6,3,0)
P=tuple((i>>3)*13+C[i&7] for i in range(64))
Q=tuple((7-(i>>3))*13+C[i&7] for i in range(64))
V=tuple(C[i&7]*3 for i in range(64))
G=0xFF00000000000000
TT={};ND=[0];BG=20000;MX=12
class AB(Exception):pass
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except Exception as e:exit(str(e))
def S(x,d):
 m=~H if (d>0)==(abs(d)==9) else ~A
 return (x&m)<<d&M if d>0 else (x&m)>>-d
def ps(s):
 t=s.split();b=w=k=0
 for i,c in enumerate(t[0]):
  r=i>>2;f=(i&3)*2+r%2;j=r*8+f
  if c=='b':b|=1<<j
  elif c=='B':b|=1<<j;k|=1<<j
  elif c=='w':w|=1<<j
  elif c=='W':w|=1<<j;k|=1<<j
 return b,w,k,t[1]=='b'
def J(b,w,k,p,blk,path):
 us=b if blk else w;th=w if blk else b;E=~(b|w)&M
 ik=p&k;ds=(7,9,-7,-9) if ik else ((7,9) if blk else (-7,-9))
 r=[];f=0
 for d in ds:
  o=S(p,d)
  if o&th:
   l=S(o,d)
   if l&E:
    f=1;q=l.bit_length()-1
    if blk:nb=(b^p)|l;nw=w^o
    else:nw=(w^p)|l;nb=b^o
    far=l&G if blk else l&255
    nk=(k^p)|l if ik else (k|l if far else k)
    np=path+(q,)
    if ik or not far:r+=J(nb,nw,nk,l,blk,np)
    else:r.append((nb,nw,nk,np))
 if not f and len(path)>1:r.append((b,w,k,path))
 return r
def gn(b,w,k,blk):
 us=b if blk else w;E=~(b|w)&M;r=[]
 x=us
 while x:
  p=x&-x;x^=p
  r+=J(b,w,k,p,blk,(p.bit_length()-1,))
 if r:return r
 men=us&~k;kgs=us&k;ds=(7,9) if blk else (-7,-9)
 for d in ds:
  t=S(men,d)&E
  while t:
   l=t&-t;t^=l
   f=S(l,-d);q=l.bit_length()-1
   if blk:nb=(b^f)|l;nw=w
   else:nw=(w^f)|l;nb=b
   far=l&G if blk else l&255
   r.append((nb,nw,k|l if far else k,(f.bit_length()-1,q)))
 for d in (7,9,-7,-9):
  t=S(kgs,d)&E
  while t:
   l=t&-t;t^=l
   f=S(l,-d);q=l.bit_length()-1
   if blk:nb=(b^f)|l;nw=w
   else:nw=(w^f)|l;nb=b
   r.append((nb,nw,(k^f)|l,(f.bit_length()-1,q)))
 return r
def od(mv,blk):
 c=abs(mv[0][3][1]//8-mv[0][3][0]//8)==2
 if c:mv.sort(key=lambda m:len(m[3]),reverse=True)
 else:mv.sort(key=lambda m:(P if blk else Q)[m[3][-1]],reverse=True)
 return c
def pm(x,T):
 s=0
 while x:
  t=x&-x;s+=T[t.bit_length()-1];x^=t
 return s
def ev(b,w,k):
 bm=b&~k;bk=b&k;wm=w&~k;wk=w&k
 return 100*(bm.bit_count()-wm.bit_count())+300*(bk.bit_count()-wk.bit_count())+pm(bm,P)-pm(wm,Q)+pm(bk,V)-pm(wk,V)
def sr(b,w,k,blk,dep,al,be,ply):
 ND[0]+=1
 if ND[0]>BG:raise AB
 if len(TT)>200000:TT.clear()
 key=(b,w,k,blk);e=TT.get(key)
 if e and e[0]>=dep:
  _,sc,fl,bm=e
  if fl==0:return sc
  if fl==1 and sc>=be:return sc
  if fl==2 and sc<=al:return sc
 mv=gn(b,w,k,blk)
 if not mv:return -100000+ply
 cap=od(mv,blk)
 if dep<=0 and not cap:return ev(b,w,k) if blk else -ev(b,w,k)
 if e and e[3]:
  for i,m in enumerate(mv):
   if m[3]==e[3]:mv.insert(0,mv.pop(i));break
 bs=-10**9;bp=None;fl=2;a=al
 for j,(nb,nw,nk,path) in enumerate(mv):
  if j:
   sc=-sr(nb,nw,nk,not blk,dep-1,-a-1,-a,ply+1)
   if a<sc<be:sc=-sr(nb,nw,nk,not blk,dep-1,-be,-a,ply+1)
  else:sc=-sr(nb,nw,nk,not blk,dep-1,-be,-a,ply+1)
  if sc>bs:bs=sc;bp=path
  if sc>a:a=sc
  if a>=be:fl=1;break
 TT[key]=(dep,bs,fl,bp)
 return bs
def ch(pos,legal):
 if len(legal)==1:return legal[0]
 b,w,k,blk=ps(pos);ND[0]=0;best=None
 for d in range(1,MX+1):
  try:
   mv=gn(b,w,k,blk)
   if not mv:return legal[0]
   od(mv,blk)
   bs=-10**9;bp=None;a=-10**9
   for nb,nw,nk,path in mv:
    sc=-sr(nb,nw,nk,not blk,d-1,-10**9,-a,1)
    if sc>bs:bs=sc;bp=path
    if sc>a:a=sc
   best=bp
  except AB:break
 if not best:return legal[0]
 s=''.join("abcdefgh"[i&7]+str((i>>3)+1) for i in best)
 return s if s in legal else legal[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
