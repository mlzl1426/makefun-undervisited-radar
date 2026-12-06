import json,os,sys,time,base64,struct
from math import*
T0=time.time()
B="T0{rO1IP8Rxw%`usW0p-nm_;m005e@Aji4L003vmxyAqhT)<1FC#a{ycCeBx002?PzZt(7HBop_7En)IPgKEFPE_DrbVk-tfLl0O@lN1P3S2l(!%vWA3RH${>1uyfgIEe&0a$ZPi(89Z0tgQE@9+u@3Gn$A1`G!a2iqtR4h;kO=LHH13(9vF2H(ETEExy=?_bRPDNQH#Ed~+}B-h6j1^#c%0mJU4gEJ$bNi-M~^EJvQXf_!ft|u~C*n&gaw_X4M0Qdov|63Eb4Hov!bbLYO4(k8nhxEgmdC#wPrdtX_ifuml;S2L~pLi{UGaV;XHLCZ2_`rP8U}rkMFazze4$5HgKLF#0HS?b9;7lL6Zy1Ms5dIJ2H`v;WFUruITRt)v{13wTA@|KWLnL|)K~+OzAA}Fa4-K}q&Ydze=Kw$*1pkBofmknF{rMUKT8GZ|4)|aE07QeG>G;A7KsEX%gTepdhaVbjZJj%1XwCtEItcy;|AUbG<{W(!y@sH8L*oy^{~-JZTU(b;89I>f8Ha%X!w=#oPdfns00622007{B5dQx^dCoWh@TyT20000#fbjqS>t(CIXG1{imJgNy|BD~QPo8!H004k`2mk=U{~-MTfAX{w0002Y9RL6T{{P|s|C8rT2LNvvRRI71@BtA2|1WHj7c>^6Gkxv=fDeB7;s4}mCjbBds9yj80Q~>M|NrYSfjD;n00000_3M8C{{JC)+6e#v0Ok$=0094g@c;k97I|R_z&_L0%Zm8nhabRCo^}EN0D$@h006-MAN>En4ikuT2LJ#70D!#y2jG7Y-ZS#T5;A$F&z<V~!4E%tkUZ@K0002C0ssJj{{{H}e;p<e=MDe>0000Q{|~_b;3v<y0{{R({Q>|0;QtT)|9|<s=b2t**NdIR5Fda5egF"
R=base64.b85decode(B);U=lambda f,o:struct.unpack_from(f,R,o)
OF=U("<28e",0);SC=U("<28e",56);AL=U("<28b",112);BL=U("<e",140)[0];AR=U("<28b",142);BR=U("<e",170)[0];F0=U("<e",172)[0];MU=U("<8e",174);SD=U("<2e",190)
X=int.from_bytes(R[194:],"little");TR=[];p=0
for _ in range(32):
 sp=[((X>>p+13*i)&31,(X>>p+13*i+5)&255) for i in range(7)];p+=91;lv=[]
 for _ in range(8):v=(X>>p)&31;lv.append(v-32 if v>15 else v);p+=5
 TR.append((sp,lv))
W=[1/log2(i+1) for i in range(1,11)];S=[0];[S.append(S[-1]+w) for w in W]
R28=range(28);R30=range(1,31)
def mn(x):return sum(x)/len(x)
def sl(y):
 n=len(y);m=mn(y);c=(n-1)/2;return sum((i-c)*(y[i]-m) for i in range(n))/sum((i-c)**2 for i in range(n)) if n>1 else 0.
def ln_(a,n):return log(a/n) if a>0 else log(.5/n)
def ft(snap):
 rows=[];s14s=[];d5=[]
 for g in snap["games"]:
  DVG=g["daily_visits"];v=g["visits"]
  if v>=25000:
   if len(DVG)==14:s14s.append(sl([log1p(x) for x in DVG]))
   continue
  d=([0]*14+list(DVG))[-14:]
  f=g["favorites"];s=g["avg_session_min"];ag=g["days_since_release"]
  gp=max(100000-v,1);nd=gp/30;L=[log1p(x) for x in d]
  r3=mn(d[11:]);r7=mn(d[7:]);r14=mn(d);mx=max(d);fr=f/max(v,1)
  s7=sl(L[7:]);sf=sl(L[:7]);s14=sl(L);s4=sl(L[10:]);d5.append(s7) if len(DVG)==14 else 0
  ba=max(r3,1);g7=max(-.2,min(.35,s7));pj=lambda t:ba*sum(exp(g7*t*(1-exp(-k/t))) for k in R30)
  bo=sum((i-6.5)*(d[i]-r14) for i in range(14))/227.5;ao=r14-bo*6.5;pl=sum(max(ao+bo*(13+t),0) for t in R30)
  ac=sum(x>0 for x in d);fn=next((i for i,x in enumerate(d) if x>0),13);lm=d[13]/max(mx,1);m7=mn(L[7:])
  rs=[L[7+i]-(m7+s7*(i-3)) for i in range(7)];sn=sl(L[fn:]) if ac>=3 else s7
  lg=log((r3+1)/(mn(d[fn:fn+3])+1))/max(ac-2,1) if ac>=4 else s7;l7=ln_(r7,nd);lp=log(pj(5+150*fr+2*s)/gp);lv=log(max(v,1))
  x=[lv,l7,ln_(d[13],nd),s14,s4,s7-sf,sqrt(sum((v-r14)**2 for v in d)/14)/max(r14,1),sum(d[j]>d[j-1] for j in range(1,14))/13,s,log(max(ag,1)),ag<14,sn,log(pj(5)/gp),log((pl+1)/gp),d.count(0)/14,ln_(min(d[11:]),nd),ln_(mx,nd),sum(z>nd for z in d)/14,s7/(sqrt(sum((v-sum(rs)/7)**2 for v in rs)/7)+.05),0,0,log((f+1)/(v+100)),lg,ac/14,log((mx+1)/(r14+1))*(1-lm),lp,0,0]
  rows.append((g["id"],x,fr,l7,s7))
 s14s.sort();m=len(s14s);D3=(s14s[m//2] if m%2 else .5*(s14s[m//2-1]+s14s[m//2])) if m else 0.
 D5=sum(x>.08 for x in d5)/len(d5) if d5 else 0.;n=len(rows)
 def rk(vs):return [sum(xj<xi or xj==xi and j<i for j,xj in enumerate(vs))/(n-1) if n>1 else 0. for i,xi in enumerate(vs)]
 if n:
  a=rk([r[3] for r in rows]);b=rk([r[2] for r in rows])
  for k,r in enumerate(rows):r[1][19]=D3;r[1][20]=r[4]*D3;r[1][26]=a[k];r[1][27]=b[k]
 return D3,D5,rows
def pb_of(x):
 fi=[round((x[j]-OF[j])*SC[j]) for j in R28];zl=0.;zr=0.
 for j in R28:zl+=AL[j]/2500*fi[j];zr+=AR[j]/2500*fi[j]
 zl+=BL;zr+=BR;F=F0
 for sp,lv in TR:
  p=0
  while p<7:
   j,t=sp[p];p=p*2+1+(fi[j]>t)
  F+=lv[p-7]*7/100
 z=.2*max(-6,min(6,zl))+.55*max(-6,min(6,F))+.25*max(-6,min(6,zr))
 return 1/(1+exp(-max(-30,min(30,z))))
def ck(ps,post,n):
 et=3*post[1]+6*post[2]+14.5*post[3];tot=sum(ps);f=max(.25,min(3.5,et/tot)) if tot>0 else 3.5
 sp=[max(0,min(.97,p*f)) for p in ps];lam=sum(sp);r=[0.]*11;r[0]=exp(-lam)
 for i in range(min(10,len(sp))):
  li=lam-sp[i];ds=[exp(-li)]
  for t in range(1,13):ds.append(ds[-1]*li/t)
  for k in range(i+1,11):r[k]+=W[i]*sp[i]*sum(pr/S[max(k,min(t+1,10))] for t,pr in enumerate(ds))
 b=max(range(11),key=lambda k:(r[k],-k))
 return 1 if n==1 and ps and ps[0]>.3 else b
def solve(snap):
 D3,D5,rows=ft(snap);pa=[pb_of(r[1]) for r in rows]
 od=sorted(range(len(rows)),key=lambda i:(-pa[i],i));ps=[pa[i] for i in od]
 w=[exp(-.5*(((D3-MU[2*k])/SD[0])**2+((D5-MU[2*k+1])/SD[1])**2)) for k in range(4)];t=sum(w);post=[x/t for x in w]
 if time.time()-T0>.8:
  k=0 if post[0]>.5 else min(10,len(ps)) if post[3]>.5 else 0 if sum(ps)<.5 else max(1,min(10,sum(p>.3 for p in ps)))
 else:k=ck(ps,post,len(rows))
 return [rows[od[i]][0] for i in range(k)]
def one(inp,outp):
 ld=lambda q:json.load(open(q,encoding="utf-8-sig"))
 try:rk=solve(ld(inp))
 except Exception:
  try:
   _,_,rows=ft(ld(inp))
   sc=sorted((-r[1][25],i,r[0]) for i,r in enumerate(rows))
   rk=[s[2] for s in sc[:max(0,min(10,sum(s[0]<=0 for s in sc)))]]
  except Exception:rk=[]
 os.makedirs(OD,exist_ok=True);open(outp,"w").write(json.dumps({"ranked":rk}))
ID=os.getenv("MAKEFUN_INPUT_DIR","/input")
OD=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
if os.path.isdir(ID):
 for nm in sorted(os.listdir(ID)):
  if nm.endswith(".in"):one(ID+"/"+nm,OD+"/"+nm[:-3]+".out")
elif len(sys.argv)>=3:one(sys.argv[1],sys.argv[2])
