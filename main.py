from math import*
import os,base64,struct
from json import load,dump
from sys import argv
from time import time
T0=time();R=range;E=enumerate
B=base64.b85decode("S(_$8AO8+QuEYXDuGNV{%+ZNL*e{qusl#_e4YP?t005jropa7Wg2oy`003}9Ck!V;TO8g&AO^faxoHVP6gz=K_Iw9H4mk`$?kHJ7wr%)9007cNV?%*LEw2tjf3lE8JQ7_+tmCgj<XR9z6gz=KmMQ>4xoHVP)iVx47i^9}ty*zIty*zIty*zIXCv><I@3=1U-o0@gaMoZumt7;00000MfqLXsnqw-002<X4gsO`I@bUIeB=ud#Oapl8n6=ln*#s<_s~$$kme!)A^;))1^^uZ9suS4p#Rwa9{>&jFaRb1#{cF2GXN0)B>)`&836bHBmm_95CCNVssJDWJperbHUJm^=l{X~9RL*o6#y&%Dgf^PhX5P^1pwdwp#RtZ2LK}g9RLUb`~UC%Q2^2Z_x}t4F#st5{{P(nF97lXH~<X*2LKcR4FEa-&;Q8(3;+oL9RLUb|Ns5}N6J7&6gUCH?xlk>BcMq%7!>n0$|h(w862)B{|AySYy}Ph`Z8V^IsSO0AN?PKF8`d4|9@-+U>$lX(lIIx<T6kZn*2Nd?)++ndV+74EB!Ts|9@r}%p<rX(lIDDNDpi}n*90xi2b#LM*Y==ZIEyM|9|>GUIhjV(lHV`)HL)mr2LEi284+H=KqY3@cq(+|9@r}%p(Rh(lK%e#v?*Hr~DKD@`8%}M*R|l6N-NQ|9@Z|(lIVN1`Zw_1~q~$#Qu@|>iqP8CxG9F#{5Bp|9@Z|S~V^@h6?5|d>Dc)fq=36EB!@*tbw<O&;0I!|7Tzw(lIIx1`gCH^ZbGm@cx?o{QMVz0)T;q|9@T>)J4K02oCBp&JuP+K>rQ>fc~b1^!*5g>HfQh|7TzwS~Yesh6?5|===sXvVg<<OZ{wtdjD;N|9|>G<}ltedIbm$8W<!xp!|UUt%F7WY=J)gSA^yM|7TzwS~V&Sh6?5|0R46_#(>cLX8lcpDgE_=|7Tzw(lIIx1`gCH3;lc;SpTs6ApLfMb$}d%|9@T>)J4D}2oCBpU^8|^y8k!*oBlzCUjEmEjQ(qc9|k-XCN{17-uw<V7yt8up9ee@<}kGU#v`f{2mPaf{{JY19|k-XCN{hL==^pt2L0xN|7S8Eh6*YTq7qs)8~t`L)Bc}?^!ynAJ^kl_p9ee@suITh#v{@(i2YxI=>JKC9|k-XCN|Fe_x!#z?ftWX|9{LQyb>fjk}c9Pb})Q3U;R9QasD2I0{&KnBK>259|k-XCN|pq1^sp~BmG%{p9ee@4mINZWFK}gcl{rLQT@Jw|9^ZK%p=k<WHnwGt_C1Fa{bQ#Pyc>{r-AhST7%*K9|k-XCN}Z>7yZ68|NTXQ|9|2z&?Bl6njii|#v?ox?EJ8R5dMXO+x=C6FM`tj|9^ZK%p>$NWHoXJt_BbVlKss8OM*E5d4a6`F#fuNe_+Bw5CwKH@%;aQEB(9@w*LWw9|k-XCN>QHEd44rwS-H6e_+Bw5CwKH{rvKPIQ_mf9{vr1XBZ|n8vQ&K2o5^^mxM-u|9|2z&?9^pnjii|2o5ef2>q&n9{wML3WNgx9D=(2|9{LQyb>fjHWbn^UKk=6!hpy9y#6ABdH-93M1eN_e`dZkh!}P-@cdXQM*Tb$;r*k5?0{|kXLu$yGX1_ZY8#9x3;p*0)qq$1e;C3-a3zc>6#dtLb}&QzZT-K1|9{LQyb>fjk}c9PUKo5e!~F+<%l^=TeE<1^OZ{PiXLu$yM*Y4tY8y5b8~yA5&Vx9Be|W+|5CsShB>mNZ<}fM^i~gU5J^e|5XLxonO#RFwyb>fjS^mv{K!Rxgp9ee@2o6^LEH+w4E`@^rME-JsXLxonS^d5=h!{2$Dg6Y1u7faue|W+|5Czy8IQ_nWC^~!?vWBbvK>z)KXLu$yY5j60<}z#rBZg1@3IET4p9ee@2o7rf<}d~|nf|tfi~f6n");o=0
def U(f):
 global o;n=struct.calcsize(f);r=struct.unpack_from(f,B,o);o+=n;return r
SC=U('<36f');BB=[x/50 for x in U('<36h')];LA,RA=[[x/1e4 for x in U('<36h')] for _ in R(2)]
LB,RB,SG,F0=U('<4e');MU=[U('<2e') for _ in R(4)];SD=U('<2e');TR=[]
while o<len(B):
 m,=U('<H');TR.append([U('<H')[0] if m>>i&1 else 32768 for i in R(15)])
def slp(y):n=len(y);return (sum(i*v for i,v in E(y))-(n-1)/2*sum(y))/(n*(n*n-1)/12)
def build(games):
 D3v=[];d5n=d5d=0;Q=[]
 for g in games:
  v=g['visits'];dv=g['daily_visits'];d=([0]*14+dv)[-14:];L=[log1p(x) for x in d]
  if len(dv)==14:
   if v>=25000:D3v.append(slp(L))
   else:d5d+=1;d5n+=slp(L[7:])>.08
  if v>=25000:continue
  f,s,age=g['favorites'],g['avg_session_min'],g['days_since_release'];gap=100000-v;nd=gap/30;q=lambda a,b=nd:log(max(a,1e-9)/b)
  r3=sum(d[11:])/3;r7=sum(d[7:])/7;r14=sum(d)/14;mx=max(d);fv=f/(v or 1);lv=log(v or 1);s7=slp(L[7:]);sf=slp(L[:7]);s14=slp(L);s4=slp(L[10:]);bs=max(r3,1);g7=min(max(s7,-.2),.35)
  pj=lambda tau:bs*sum(exp(g7*tau*(1-exp(-t/tau))) for t in R(1,31));b=slp(d);a=r14-b*6.5;pl=sum(max(a+b*(13+t),0) for t in R(1,31));act=14-d.count(0);fn=next((i for i,x in E(d) if x>0),0);lm=d[13]/(mx or 1);m7=sum(L[7:])/7;sdr=sqrt(max(sum((x-m7)**2 for x in L[7:])-28*s7*s7,0)/7);pr=pj(5+150*fv+2*s)
  x=[lv,q(r7),q(d[13]),s14,s4,s7-sf,lm,sqrt(max(sum(z*z for z in d)/14-r14*r14,0))/(r14 or 1),sum(y>w for w,y in zip(d,d[1:]))/13,s,log(age or 1),age<14,slp(L[fn:]) if act>2 else s7,q(pj(5),gap),q(pl+1,gap),q(r3),d.count(0)/14,q(min(d[11:])),d[13]/(r7 or 1),s7*lv,q(mx),sum(z>nd for z in d)/14,s7/(sdr+.05),log(sum(d[11:])+1),0,s7,log((f+1)/(v+100)),log((r3+1)/(sum(d[fn:fn+3])/3+1))/(act-2) if act>3 else s7,act/14,log((mx+1)/(r14+1))*(1-lm),q(bs*30,gap),q(sum(d[12:])/2+1),q(pr,gap),r7,fv,pr]
  Q.append((g['id'],x))
 a=sorted(D3v);D3=(a[len(a)//2]+a[(len(a)-1)//2])/2 if a else 0;D5=d5n/d5d if d5d else 0;n=len(Q)
 def pct(k):
  xs=[x[k] for _,x in Q];od=sorted(R(n),key=lambda i:(xs[i],i));rk=[0]*n
  for p,i in E(od):rk[i]=p/(n-1) if n>1 else 0
  return rk
 p7,pf,pp=pct(33),pct(34),pct(35)
 for i,(gid,x) in E(Q):x[24]=D3;x[25]*=D3;x[33]=p7[i];x[34]=pf[i];x[35]=pp[i]
 return Q,D3,D5,n
def cl(z):return max(min(z,6),-6)
def score(x):
 F=[round(a*b-c) for a,b,c in zip(x,SC,BB)];Fg=F0
 for t in TR:
  i=0
  while t[i]<32768:i=2*i+1+(F[(t[i]>>9)&63]>(t[i]>>1)&255)
  v=t[i]&32767;Fg+=(v-32768 if v&16384 else v)/1e4
 zl=LB+sum(a*b for a,b in zip(LA,F));zr=RB+sum(a*b for a,b in zip(RA,F))
 return 1/(1+exp(-(.2*cl(zl)+.55*cl(Fg)+.25*cl((zr-11.5129)/(SG*.55)))))
ET=[0,3,6,14.5];RG=[0,(2,4),(4,8),(11,18)];W=[1/log2(i+1) for i in R(1,11)];SV=[0]+[sum(W[:m]) for m in R(1,11)]
def cv(a,b):return[sum(a[i]*b[k-i] for i in R(max(0,k-len(b)+1),min(len(a),k+1))) for k in R(len(a)+len(b)-1)]
def pb(ps):
 d=[1.]
 for p in ps:d=cv(d,[1-p,p])
 return d
def poi(l):return[exp(-l)*l**i/factorial(i) for i in R(41)]
def epts(ps,po):
 res=[0.]*11
 for kind in R(1,4):
  pk=po[kind]
  if pk<1e-9:continue
  sp=[min(p*min(max(ET[kind]/(sum(ps)or 1e-9),.2),4),.97) for p in ps];tp=sp[:10];do=cv(pb(sp[10:60]),poi(sum(sp[60:])));lo,hi=RG[kind];cw=[]
  for h in R(11):
   td=[(h+t,p) for t,p in E(do) if lo<=h+t<=hi];tt=sum(p for _,p in td);cw.append([(T,p/tt) for T,p in td] if tt else [])
  ep=[0.]*11
  for mask in R(1024):
   prb=prod(tp[i] if mask>>i&1 else 1-tp[i] for i in R(10))
   if prb<1e-15:continue
   h=bin(mask).count('1');ws=[sum(W[i] for i in R(k) if mask>>i&1) for k in R(11)]
   for T,w in cw[h]:
    for k in R(1,11):ep[k]+=prb*w*2*sum(ws[k]>=b*SV[max(k,min(T,10))] for b in (.2,.4,.6))
  res=[r+pk*e for r,e in zip(res,ep)]
 res[0]+=po[0]*5;return res
def esco(ps,po):
 et=sum(p*e for p,e in zip(po,ET));sp=[min(p*min(max(et/(sum(ps)or 1e-9),.25),3.5),.97) for p in ps];pt=poi(sum(sp[60:]));res=[cv(pb(sp[:60]),pt)[0]]+[0.]*10
 for k in R(1,11):res[k]=sum(W[i]*sp[i]*sum(p/SV[max(k,min(t+1,10))] for t,p in E(cv(pb(sp[:i]+sp[i+1:60]),pt))) for i in R(min(k,len(sp))))
 return res
def simple(ps,po):return 0 if po[0]>.5 else 10 if po[3]>.5 else 0 if sum(ps)<.5 else min(max(sum(p>.3 for p in ps),1),10)
def run(path):
 rows,D3,D5,n=build(load(open(path))['games'])
 p0=[exp(-.5*(((D3-a)/SD[0])**2+((D5-b)/SD[1])**2)) for a,b in MU];z=sum(p0)or 1;po=[p/z for p in p0]
 try:
  ps=[score(r[1]) for r in rows];od=sorted(R(n),key=lambda i:-ps[i]);sps=[ps[i] for i in od]
  if time()-T0>1:k=simple(sps,po)
  else:
   es=esco(sps,po);ep=epts(sps,po) if n>=25 else [0]*11;k=max(R(11),key=lambda k:(ep[k]+2*es[k] if n>=25 else es[k],-k))
  return[rows[i][0] for i in od[:k]]
 except Exception:
  od=sorted(R(n),key=lambda i:-rows[i][1][32]);return[rows[i][0] for i in od[:simple([score(rows[i][1]) for i in od],po)]]
if os.path.isdir('/input'):
 os.makedirs('/output',exist_ok=True)
 for fn in sorted(os.listdir('/input')):
  try:r=run('/input/'+fn)
  except Exception:r=[]
  dump({'ranked':r},open('/output/'+fn[:-3]+'.out','w'))
else:dump({'ranked':run(argv[1])},open(argv[2],'w'))
