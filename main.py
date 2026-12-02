import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
A=0x0101010101010101
H=0x8080808080808080
M=(1<<64)-1
D1B=0x00FF000000000000
D23B=0x0000FFFF00000000
D1W=D1B>>40
D23W=D23B>>16
C=0x00003C3C3C3C0000
N=[0]
T={}
class S(Exception):pass
def P(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
def pp(s):
 p=s.split();z=[0,0,0,0]
 for i,ch in enumerate(p[0]):
  if ch!=".":
   r=i//4;z["bBwW".index(ch)]|=1<<(r*8+(i%4)*2+(r&1))
 return *z,p[1]!="b",int(p[2])
def jl(p,E,Em,K,B):
 l=0
 ds=(9,7) if B else (-7,-9)
 if K:ds+=(-7,-9) if B else (9,7)
 for d in ds:
  F=~H if d==9 or d==-7 else ~A
  if d>0:m=(p&F)<<d&E;l|=(m&F)<<d&Em
  else:m=(p&F)>>-d&E;l|=(m&F)>>-d&Em
 return l
def js(p,b,k,w,v,s,ph,cp,o):
 B=s==0
 E=(w|v) if B else (b|k)
 Em=~(b|k|w|v)&M
 K=bool((k if B else v)&p)
 l=jl(p,E,Em,K,B)
 if not l:
  if len(ph)>1:o.append((ph,cp,False))
  return
 while l:
  t=l&-l;l^=t
  to=t.bit_length()-1
  fr=p.bit_length()-1
  j=1<<((fr+to)//2)
  mn=b if B else w
  kn=k if B else v
  en=w if B else b
  ek=v if B else k
  if K:kn^=p^t
  else:mn^=p^t
  en&=~j;ek&=~j
  nb,nk,nw,nv=(mn,kn,en,ek) if B else (en,ek,mn,kn)
  cr=(not K) and (to>=56 if B else to<8)
  if cr:o.append((ph+(to,),cp|j,True))
  else:js(t,nb,nk,nw,nv,s,ph+(to,),cp|j,o)
def gm(b,k,w,v,s):
 B=s==0
 mn=b if B else w
 kn=k if B else v
 E=(w|v) if B else (b|k)
 Em=~(b|k|w|v)&M
 fw=((9,~H),(7,~A)) if B else ((-7,~H),(-9,~A))
 bw=((-7,~H),(-9,~A)) if B else ((9,~H),(7,~A))
 jp=0
 qm=[]
 for src,ds in ((mn,fw),(kn,fw+bw)):
  for d,F in ds:
   if d>0:m=((src&F)<<d)&E;l=((m&F)<<d)&Em;jp|=(l>>(2*d))&src;t=((src&F)<<d)&Em
   else:m=((src&F)>>-d)&E;l=((m&F)>>-d)&Em;jp|=(l<<(2*-d))&src;t=((src&F)>>-d)&Em
   while t:
    x=t&-t;t^=x;to=x.bit_length()-1;qm.append(((to-d,to),0,False))
 if jp:
  m=[]
  t=jp
  while t:
   p=t&-t;t^=p;js(p,b,k,w,v,s,(p.bit_length()-1,),0,m)
  return m
 return qm
def am(b,k,w,v,s,mv):
 ph,cp,cr=mv
 fb,tb=1<<ph[0],1<<ph[-1]
 mn=b if s==0 else w
 kn=k if s==0 else v
 en=w if s==0 else b
 ek=v if s==0 else k
 if cr:mn&=~fb;kn|=tb
 elif kn&fb:kn^=fb|tb
 else:mn^=fb|tb
 en&=~cp;ek&=~cp
 return (mn,kn,en,ek) if s==0 else (en,ek,mn,kn)
def ev(b,k,w,v,s):
 a=b.bit_count()-w.bit_count()
 c=k.bit_count()-v.bit_count()
 e=100*a+260*c
 for X,Y,t in ((D1B,D1W,26),(D23B,D23W,10)):
  e+=t*((b&X).bit_count()-(w&Y).bit_count())
 e+=8*((k&C).bit_count()-(v&C).bit_count())
 return e if s==0 else -e
def od(mv,tm):
 return sorted(mv,key=lambda x:-(x[1].bit_count()*10+(x[0]==tm)*1000+x[2]*5))
def sr(b,k,w,v,s,d,al,be,nc,pl):
 N[0]+=1
 if N[0]>12000:raise S
 if nc>=40:return 0
 y=(b,k,w,v,s)
 mv=gm(b,k,w,v,s)
 if not mv:return -100000+pl
 if d<=0:return qs(b,k,w,v,s,al,be,nc,pl)
 mv=od(mv,T.get(y))
 bs=-10**9;bm=None;a=al
 for x in mv:
  nb=am(b,k,w,v,s,x)
  q=0 if x[1] else nc+1
  z=-sr(*nb,1-s,d-1,-be,-a,q,pl+1)
  if z>bs:bs=z;bm=x[0]
  if z>a:a=z
  if a>=be:break
 T[y]=bm
 return bs
def qs(b,k,w,v,s,al,be,nc,pl):
 N[0]+=1
 if N[0]>12000:raise S
 if nc>=40:return 0
 st=ev(b,k,w,v,s)
 if st>=be:return be
 if st>al:al=st
 mv=gm(b,k,w,v,s)
 if not mv:return -100000+pl
 cp=[x for x in mv if x[1]]
 if not cp:return al
 for x in cp:
  nb=am(b,k,w,v,s,x)
  z=-qs(*nb,1-s,-be,-al,0,pl+1)
  if z>al:al=z
  if al>=be:break
 return al
def ch(b,k,w,v,s,nc,lg):
 N[0]=0;T.clear();bs=None
 mv=gm(b,k,w,v,s)
 if not mv:return None
 mv=od(mv,None)
 try:
  for d in range(40):
   a=-10**9;cu=None
   for x in mv:
    nb=am(b,k,w,v,s,x)
    q=0 if x[1] else nc+1
    z=-sr(*nb,1-s,d,-10**9,-a,q,1)
    if z>a:a=z;cu=x
   bs=cu
 except S:pass
 if bs is None:return None
 r="".join("abcdefgh"[x&7]+str((x>>3)+1) for x in bs[0])
 if r not in lg:
  for m in lg:
   if m[:2]==r[:2] and m[-2:]==r[-2:]:return m
  return lg[0]
 return r
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,k,w,v,s,nc=pp(g["position"])
  m=ch(b,k,w,v,s,nc,g["legal_moves"])
  if m:g=P("/move",{"game":g["game"],"move":m})
  else:g=P("/resign",{"game":g["game"]})
