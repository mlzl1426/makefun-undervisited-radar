import json,math,os,statistics as st,sys
W=[-10.4189,.0664,.6598,-.0379,-.0222,-.0612,.012,.5048,.0949,.1823,-.2058,.2456,1.3905,-.1267,.511,.6615,.8152,-.014,2.144,.1871,.8096,1.1827,.213,-.1987,.0606,-.3473,-.2113,.2538,.0652,.4185,.1041,-.4783,-.0178,-1.02,.0075,.6056,.6264]
def M(a):return st.median(a) if a else 0.
def S(d):
 p=[(i,math.log(x)) for i,x in enumerate(d) if x>0]
 if len(p)<3:return 0.
 mx=sum(q[0] for q in p)/len(p);my=sum(q[1] for q in p)/len(p);dn=sum((q[0]-mx)**2 for q in p)
 return sum((q[0]-mx)*(q[1]-my) for q in p)/dn if dn else 0.
def F(g,dr):
 d=[float(x) for x in g.get("daily_visits",[])];v=float(g.get("visits",0));n=len(d);nz=[x for x in d if x>0]
 bs=M(d[-3:]) if n>=3 else(d[-1] if d else 0.)
 if n>=4 and d[-1]>2.2*max(M(d[-5:-1]),1.):bs=M(d[-4:-1])
 bs=max(bs,.5);sl=S(d);s5=S(d[-5:]);ss=S([sum(d[i:i+3])/3 for i in range(n-2)] if n>=5 else d)
 p=[(i,math.log(x)) for i,x in enumerate(d) if x>0];r2=0.;no=.3
 if len(p)>=4:
  mx=sum(q[0] for q in p)/len(p);my=sum(q[1] for q in p)/len(p);dn=sum((q[0]-mx)**2 for q in p)
  b=sum((q[0]-mx)*(q[1]-my) for q in p)/dn if dn else 0.
  e=sum((q[1]-(my+b*(q[0]-mx)))**2 for q in p);t=sum((q[1]-my)**2 for q in p)
  r2=1-e/t if t>0 else 0.;no=math.sqrt(e/len(p))
 fv=float(g.get("favorites",0))/max(1.,v);se=float(g.get("avg_session_min",0))
 rt=.6*min(fv/.1,1.5)+.4*min(se/20.,1.5);nd=100000.-v;rq=math.log(nd/(30*bs))
 w=min(len(nz),14)/14.;s=w*(.6*ss+.4*s5)+(1-w)*(.01+.05*rt)+dr;s=max(min(s,.17),-.06)
 du=max(min(4+14*rt,26),2);tt=0.
 for t in range(1,31):tt+=bs*min(math.exp(max(min(s*min(t,du)-.05*max(0,t-du),3.2),-3.)),25.)
 mg=math.log(tt/nd);ea=[x for x in d[:9] if x>0]
 jp=max(d[-5:])/max(M(ea),1.) if ea and n>=9 else 1.
 pk=max(range(n),key=lambda i:d[i]) if n else 0
 po=M(d[pk:])/max(d[pk],1.) if n and pk<n-1 else 1.
 sp=max(d)/max(1.,sum(d)) if n else 0.;su=min(d[-3:])/max(M(d[-3:]),1.) if n>=3 else 1.
 gn=nz[-1]/max(nz[0],1.) if len(nz)>=2 else 1.
 r3=(sum(d[-3:])/3)/max(sum(d[-14:-3])/11,.5) if n>=14 else 1.
 yg=1. if float(g.get("days_since_release",99))<=4 else 0.
 fl=math.log(max(min(d[-3:]),.5)) if n>=3 else math.log(bs)
 return[1.,math.log(bs),sl*10,ss*10,s5*10,rq,rq*abs(rq),fv*10,se/10.,mg,math.log1p(jp),sp*3,po,su,yg,dr*40,rt,ss*rt*10,math.log1p(v)/10.,r2,math.log1p(gn),rt*math.log1p(v)/10.,len(nz)/14.,(s5-sl)*10,math.log(max(r3,.05)),yg*s5*10,yg*math.log(bs),math.log1p(nz[0]) if nz else 0.,mg*rt,yg*math.log(bs)*dr*10,fl,fv*se/2.,float(n-1-pk),no*3,(sum(d[-7:])/7)/max(M(d[-3:]),.5) if n>=7 else 1.,yg*fv*10,yg*se/10.]
def solve(sn):
 gs=sn.get("games",[]) if isinstance(sn,dict) else[]
 dr=M([S([float(x) for x in g.get("daily_visits",[])]) for g in gs if float(g.get("visits",0))>=25000])
 sc=[]
 for g in gs:
  try:
   v=float(g.get("visits",0));i=g.get("id")
   if v>=25000 or not isinstance(i,str):continue
   z=max(min(sum(a*b for a,b in zip(W,F(g,dr))),30.),-30.)
   sc.append((1./(1.+math.exp(-z)),i))
  except Exception:continue
 if not sc:return[]
 sc.sort(key=lambda t:(-t[0],t[1]))
 if dr<-.017 and sc[0][0]<.4:return[]
 et=max(sum(p for p,_ in sc),(13. if dr>.013 else 5.5 if dr>-.005 else 3. if dr>-.017 else 0.)*.4)
 dn=min(int(round(et)),10);bn=0;be=-1.;gn=0.
 for n in range(1,11):
  if n>len(sc):break
  p=sc[n-1][0];gn+=p/math.log2(n+1)
  dm=sum(1./math.log2(i+2) for i in range(max(n,dn)));ev=gn/dm if dm else 0.
  if ev>be and p>=.02:be=ev;bn=n
 return[sc[i][1] for i in range(bn)]
def one(a,b):
 pk=[]
 try:
  with open(a,"rb") as f:pk=solve(json.loads(f.read().decode("utf-8-sig")))
 except Exception:pk=[]
 try:
  os.makedirs(os.path.dirname(b) or ".",exist_ok=True)
  with open(b,"w",encoding="utf-8") as f:f.write(json.dumps({"ranked":pk}))
 except Exception:pass
def main():
 if len(sys.argv)>=3:one(sys.argv[1],sys.argv[2]);return
 a=os.environ.get("MAKEFUN_INPUT_DIR") or"/input";b=os.environ.get("MAKEFUN_OUTPUT_DIR") or"/output"
 if os.path.isdir(a):
  for nm in sorted(os.listdir(a)):
   if nm.endswith(".in"):one(os.path.join(a,nm),os.path.join(b,nm[:-3]+".out"))
if __name__=="__main__":main()
