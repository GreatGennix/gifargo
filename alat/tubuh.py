# Membuat tubuh hologram untuk tab Badan: kulit manusia, rangka, dan organ, lalu dibungkus ke model/tubuh.js.
# Kulit, sendi, dan bobot tulangnya dari MakeHuman (CC0, https://github.com/makehumancommunity/makehuman). Rangka dan organ dipahat di sini.
# Pakai: MH=<folder makehuman/data> python3 alat/tubuh.py
import os, json, math, base64, sys
import numpy as np
from skimage.measure import marching_cubes
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MH=os.environ['MH']; pi=math.pi
# ---------- kulit ----------
V=[]; F=[]; J={}; grup=''
for b in open(f'{MH}/3dobjs/base.obj'):
    if b.startswith('v '): V.append([float(x) for x in b.split()[1:4]])
    elif b.startswith('g '): grup=b.split()[1]
    elif b.startswith('f '):
        q=[int(x.split('/')[0])-1 for x in b.split()[1:]]
        if grup=='body': F.append(q)
        elif grup.startswith('joint-'): J.setdefault(grup[6:],set()).update(q)
V=np.array(V)
def sasaran(n,w):
    for b in open(f'{MH}/targets/macrodetails/{n}.target'):
        p=b.split()
        if len(p)==4 and p[0].isdigit(): V[int(p[0])]+=w*np.array([float(x) for x in p[1:]])
sasaran('caucasian-male-young',.5); sasaran('asian-male-young',.5); sasaran('universal-male-young-averagemuscle-averageweight',.42); sasaran('universal-male-young-maxmuscle-averageweight',.58)
JP={k:V[list(v)].mean(0) for k,v in J.items()}; pakai=sorted({i for f in F for i in f}); dasar=V[pakai][:,1].min(); tinggi=V[pakai][:,1].max()-dasar; S=1.76/tinggi; pus=np.array([0,dasar,JP['pelvis'][2] if 'pelvis' in JP else 0]); V=(V-pus)*S; JP={k:(v-pus)*S for k,v in JP.items()}
print('titik',len(pakai),'sendi',sorted(JP)[:80])
ID={v:i for i,v in enumerate(pakai)}; P=V[pakai]; T=[]
for f in F: f=[ID[i] for i in f]; T.append(f[:3]); (T.append([f[0],f[2],f[3]]) if len(f)==4 else None)
T=np.array(T); N=np.zeros_like(P); n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); [np.add.at(N,T[:,k],n) for k in range(3)]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
# ---------- tulang gerak: 18 sendi, bobotnya diringkas dari 163 tulang ----------
TL=['panggul','perut','dada','leher','kepala','bahuL','lenganL','bawahL','tanganL','bahuR','lenganR','bawahR','tanganR','pahaL','betisL','kakiL','pahaR','betisR','kakiR']; IND=[-1,0,1,2,3,2,5,6,7,2,9,10,11,0,13,14,0,16,17]
def ke(b):
    s='L' if b.endswith('.L') else 'R' if b.endswith('.R') else ''; n=b.split('.')[0]
    if n.startswith(('finger','metacarpal','wrist')): return 'tangan'+s
    if n.startswith('lowerarm'): return 'bawah'+s
    if n.startswith('upperarm'): return 'lengan'+s
    if n.startswith(('clavicle','shoulder')): return 'bahu'+s
    if n.startswith('upperleg'): return 'paha'+s
    if n.startswith('lowerleg'): return 'betis'+s
    if n.startswith(('foot','toe')): return 'kaki'+s
    if n in('root','pelvis','spine05'): return 'panggul'
    if n in('spine04','spine03'): return 'perut'
    if n in('spine02','spine01','breast'): return 'dada'
    if n.startswith('neck'): return 'leher'
    return 'kepala'
B=np.zeros((len(V),len(TL)))
for b,L in json.load(open(f'{MH}/rigs/default_weights.mhw'))['weights'].items():
    k=TL.index(ke(b)); [B.__setitem__((i,k),B[i,k]+w) for i,w in L]
B=B[pakai]; B/=B.sum(1,keepdims=True)+1e-9
sk=json.load(open(f'{MH}/rigs/default.mhskel')); sj=lambda n:np.mean([V0 for V0 in [V[i] for i in sk['joints'][n]]],0)
def kepala_t(b): return sj(sk['bones'][b]['head'])
AW={'panggul':kepala_t('spine05'),'perut':kepala_t('spine04'),'dada':kepala_t('spine02'),'leher':kepala_t('neck01'),'kepala':kepala_t('head')}
for s in 'LR': AW.update({'bahu'+s:kepala_t('clavicle.'+s),'lengan'+s:kepala_t('upperarm01.'+s),'bawah'+s:kepala_t('lowerarm01.'+s),'tangan'+s:kepala_t('wrist.'+s),'paha'+s:kepala_t('upperleg01.'+s),'betis'+s:kepala_t('lowerleg01.'+s),'kaki'+s:kepala_t('foot.'+s)})
G=np.array([AW[n] for n in TL]); [print(n,np.round(AW[n],3)) for n in TL]
# ---------- daerah otot ----------
hl=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); w=lambda n:B[:,TL.index(n)]; X,Y,Z=np.abs(P[:,0]),P[:,1],P[:,2]; dy,dz,dx=N[:,1],N[:,2],N[:,0]*np.sign(P[:,0]+1e-9); yb=AW['lenganL'][1]; yp=AW['pahaL'][1]; yl=AW['betisL'][1]; yk=AW['kakiL'][1]; xb=abs(AW['lenganL'][0])
badan=np.clip(w('dada')+w('perut')+w('panggul')+w('bahuL')+w('bahuR')+w('leher')*.6,0,1); lg=w('lenganL')+w('lenganR'); bw=w('bawahL')+w('bawahR'); ph=w('pahaL')+w('pahaR')+.6*w('panggul'); bt=w('betisL')+w('betisR')
def arah(n,b): a=AW[b+n]-AW['lengan'+n if b=='bawah' else 'paha'+n]; return a/np.linalg.norm(a)
R={}
R['dada']=badan*hl(dz,.10,.45)*hl(Y,yb-.215,yb-.165)*(1-hl(Y,yb+.01,yb+.055))*(1-hl(X,xb*.92,xb*1.10))*hl(X,.004,.022)
R['bahu']=np.clip((lg+w('bahuL')+w('bahuR')),0,1)*np.exp(-(((X-xb*1.06)/.075)**2+((Y-yb-.005)/.085)**2))**1.2*hl(dx+.5*dy,-.10,.35)*1.25
R['punggung']=badan*hl(-dz,.05,.40)*hl(Y,yp+.21,yp+.30)*(1-hl(Y,yb+.07,yb+.13))
R['bisep']=lg*hl(dz-.25*dx,.0,.45)*(1-R['bahu'].clip(0,1))*hl(X,xb*1.02,xb*1.2)
R['trisep']=lg*hl(-dz+.15*dx,-.05,.40)*(1-R['bahu'].clip(0,1))*hl(X,xb*1.02,xb*1.2)
R['bawah']=bw*(1-hl(X,0,1)*0)
R['perut']=badan*hl(dz,.12,.5)*(1-hl(Y,yb-.215,yb-.17))*hl(Y,yp+.02,yp+.08)*(1-hl(X,.105,.15))
R['bokong']=(w('panggul')+w('pahaL')+w('pahaR'))*hl(-dz,.02,.4)*hl(Y,yp-.105,yp-.045)*(1-hl(Y,yp+.10,yp+.16))
R['paha']=ph*hl(dz+.35*dx,.0,.45)*hl(Y,yl+.035,yl+.10)*(1-hl(Y,yp-.03,yp+.05))
R['hamstring']=ph*hl(-dz,.0,.42)*hl(Y,yl+.02,yl+.08)*(1-hl(Y,yp-.115,yp-.05))
R['betis']=bt*hl(-dz+.2*dx,-.05,.4)*hl(Y,yk+.13,yk+.19)*(1-hl(Y,yl-.03,yl+.02))
NR=['dada','bahu','punggung','bisep','trisep','bawah','perut','bokong','paha','hamstring','betis']; Rm=np.stack([np.clip(R[n],0,1) for n in NR],1); idr=Rm.argmax(1); kr=Rm.max(1); kr[kr<.04]=0; print({n:int((idr[kr>.4]==i).sum()) for i,n in enumerate(NR)})
# ---------- rangka dan organ ----------
def pahat(f,a,b,h): # bidang nol dari f, negatif di dalam
    g=[np.arange(a[i],b[i]+h,h) for i in range(3)]; M=np.stack(np.meshgrid(*g,indexing='ij'),-1).astype(np.float32); d=f(M); v,t,_,_=marching_cubes(d,0,spacing=(h,h,h)); v+=np.array(a); return v,t[:,::-1]
def gab(*D,k=.01):
    o=D[0]
    for d in D[1:]: q=np.clip(.5+.5*(d-o)/k,0,1); o=d*(1-q)+o*q-k*q*(1-q)
    return o
el=lambda M,c,r:(lambda k0,k1:k0*(k0-1)/np.maximum(k1,1e-6))(np.linalg.norm((M-np.array(c))/np.array(r),axis=-1),np.linalg.norm((M-np.array(c))/np.array(r)**2,axis=-1))
def kap(M,a,b,ra,rb=None):
    a,b=np.array(a),np.array(b); rb=ra if rb is None else rb; ab=b-a; t=np.clip(((M-a)@ab)/(ab@ab),0,1); return np.linalg.norm(M-a-t[...,None]*ab,axis=-1)-(ra+(rb-ra)*t)
O=[] # nama, titik, segitiga, sendi
import fast_simplification as FS
SEDERHANA={'otak':11000,'jantung':5200,'paruL':3600,'paruR':3600,'tenggorok':1100,'lambung':2600,'hati':2000,'ginjalL':1300,'ginjalR':1300,'kandung':1500,'tulangP':6500,'rusuk':9000,'panggulT':5600,'tengkorak':8000}
def taruh(n,f,a,b,h,s): v,t=pahat(f,np.array(a,float),np.array(b,float),h); m=SEDERHANA.get(n,1300); v,t=FS.simplify(v.astype(np.float32),t.astype(np.int32),target_count=m) if len(t)>m else (v,t); O.append((n,v,t.astype(np.int64),TL.index(s)))
kp=AW['kepala']; ub=V[pakai][:,1].max(); ym=(kp[1]+ub)/2+.028; zk=kp[2]+.022
def otak(M):
    x=np.abs(M[...,0]); q=np.stack([x,M[...,1],M[...,2]],-1); d=el(q,(.030,ym,zk),(.041,.050,.070)); al=np.sin(M[...,1]*150+3*np.sin(M[...,2]*70+x*60))*np.sin(M[...,2]*120+2.4*np.sin(M[...,1]*85)); return np.maximum(gab(d+.0024*al,el(q,(.018,ym-.042,zk-.048),(.026,.020,.026)),kap(q,(0,ym-.03,zk-.02),(0,ym-.085,zk-.028),.012),k=.008),-(x-.0016))
taruh('otak',otak,(-.08,ym-.09,zk-.085),(.08,ym+.06,zk+.08),.0026,'kepala')
yd=AW['dada'][1]; zd=AW['dada'][2]; yj=yb-.105; zt=.5*(P[(np.abs(P[:,0])<.03)&(np.abs(Y-yj)<.02)][:,2].max()+P[(np.abs(P[:,0])<.03)&(np.abs(Y-yj)<.02)][:,2].min()); print('tengah dada z',zt,'y',yj)
def jantung(M):
    q=M-np.array([.012,yj,zt+.030]); c,s=math.cos(.55),math.sin(.55); q=np.stack([q[...,0]*c+q[...,1]*s,-q[...,0]*s+q[...,1]*c,q[...,2]],-1); d=gab(el(q,(0,-.006,0),(.036,.050,.033)),el(q,(-.018,.028,-.004),(.024,.022,.024)),el(q,(.018,.030,-.004),(.021,.020,.022)),k=.016); return gab(d,kap(q,(.004,.03,0),(.0,.070,-.004),.0125,.011),kap(q,(.0,.070,-.004),(.026,.080,-.016),.011),kap(q,(-.018,.035,-.006),(-.022,.078,-.008),.0095),kap(q,(.006,.040,.012),(.026,.062,.004),.0098),k=.006)
taruh('jantung',jantung,(-.075,yj-.075,zt-.035),(.095,yj+.105,zt+.085),.0026,'dada')
for s,n in ((1,'paruL'),(-1,'paruR')):
    def paru(M,s=s):
        q=np.stack([M[...,0]*s,M[...,1],M[...,2]],-1); d=el(q,(.074,yj+.005,zt-.008),(.050,.122,.070)); d=np.maximum(d,-(q[...,1]-(yj-.092)+.5*(q[...,0]-.07)*-.6)); d=gab(d,el(q,(.052,yj+.075,zt-.010),(.036,.060,.048)),k=.03); 
        if s>0: d=np.maximum(d,-el(q,(.018,yj-.02,zt+.042),(.047,.052,.045)))
        return np.maximum(d,-(q[...,0]-.026))
    x0,x1=(.02,.135) if s>0 else (-.135,-.02); taruh(n,paru,(x0,yj-.13,zt-.09),(x1,yj+.15,zt+.075),.0042,'dada')
taruh('tenggorok',lambda M:gab(kap(M,(0,yj+.19,zt-.018),(0,yj+.062,zt-.010),.0095),kap(M,(0,yj+.062,zt-.010),(.045,yj+.025,zt-.012),.0075,.005),kap(M,(0,yj+.062,zt-.010),(-.045,yj+.025,zt-.012),.0075,.005),k=.006),(-.065,yj,zt-.04),(.065,yj+.21,zt+.02),.0030,'dada')
yu=yj-.150
def lambung(M): return gab(el(M,(.050,yu+.022,zt+.018),(.036,.040,.034)),el(M,(.030,yu-.022,zt+.026),(.030,.030,.027)),kap(M,(.010,yu-.034,zt+.026),(-.024,yu-.024,zt+.016),.0145,.010),kap(M,(.026,yu+.055,zt+.006),(.0,yj+.09,zt-.030),.0085),kap(M,(.0,yj+.09,zt-.030),(0,yj+.235,zt-.022),.0085),k=.014)
taruh('lambung',lambung,(-.045,yu-.075,zt-.055),(.10,yj+.245,zt+.075),.0034,'perut')
taruh('hati',lambda M:np.maximum(gab(el(M,(-.058,yu+.030,zt+.008),(.062,.046,.058)),el(M,(.006,yu+.038,zt+.028),(.048,.026,.034)),k=.02),(M[...,1]-(yu+.078))),(-.13,yu-.03,zt-.07),(.07,yu+.09,zt+.08),.0040,'perut')
yg=yu-.055; zg=zt-.035
for s,n in ((1,'ginjalL'),(-1,'ginjalR')):
    def ginjal(M,s=s): q=np.stack([M[...,0]*s,M[...,1]-(0 if s>0 else -.012),M[...,2]],-1); return np.maximum(el(q,(.058,yg,zg),(.0265,.050,.0225)),-el(q,(.032,yg,zg),(.017,.017,.03)))
    x0,x1=(.02,.10) if s>0 else (-.10,-.02); taruh(n,ginjal,(x0,yg-.075,zg-.035),(x1,yg+.065,zg+.035),.0028,'perut')
taruh('kandung',lambda M:gab(el(M,(0,yp-.012,zt+.034),(.030,.027,.026)),kap(M,(.040,yg-.01,zg+.004),(.034,yp+.04,zt-.01),.0040),kap(M,(.034,yp+.04,zt-.01),(.012,yp-.004,zt+.022),.0040),kap(M,(-.040,yg-.02,zg+.004),(-.034,yp+.04,zt-.01),.0040),kap(M,(-.034,yp+.04,zt-.01),(-.012,yp-.004,zt+.022),.0040),k=.006),(-.06,yp-.05,zg-.02),(.06,yg+.01,zt+.075),.0030,'panggul')
# rangka sederhana
zv=zt-.062; ruas=[]; yy=yp+.035; i=0
while yy<yb+.02: r=.0185-.0055*(yy-yp)/(yb-yp); zz=zv+.018*math.sin((yy-yp)/(yb-yp)*pi*1.15-.2)*(-1)+.014; ruas.append((yy,zz,r)); yy+=r*1.62; i+=1
def tl(M):
    d=None
    for y,z,r in ruas: e=np.maximum(np.hypot(M[...,0],M[...,2]-z)-r,np.abs(M[...,1]-y)-r*.55)-.002; e=np.minimum(e,kap(M,(0,y,z-r),(0,y-.008,z-r-.020),.0042)); e=np.minimum(e,kap(M,(-.024,y,z-r*.8),(.024,y,z-r*.8),.0042)); d=e if d is None else np.minimum(d,e)
    return d
taruh('tulangP',tl,(-.035,yp+.01,zv-.07),(.035,yb+.045,zt+.0),.0034,'perut')
def rusuk(M):
    q=np.stack([np.abs(M[...,0]),M[...,1],M[...,2]],-1); d=np.maximum(np.abs(q[...,0])-.013,np.abs(q[...,1]-(yb-.085))-.075); d=np.maximum(d,np.abs(q[...,2]-(zt+.078-.10*(q[...,1]-(yb-.085))))-.0045)
    for k in range(9):
        y0=yb+.012-.0255*k; w0=.070+.052*math.sin(min(1,(k+1.2)/7)*pi/2); c=[]; 
        for t in np.linspace(0,1,9): a=t*pi*.93; c.append((max(.006,math.sin(a)*w0),y0+.012*math.sin(t*pi*.5)-.050*t-(.004*k*t),zt-.012-math.cos(a)*(.066+.004*min(k,5))+.004))
        for a,b in zip(c,c[1:]): d=np.minimum(d,kap(q,a,b,.0046))
    return d
taruh('rusuk',rusuk,(-.14,yb-.31,zt-.10),(.14,yb+.045,zt+.10),.0040,'dada')
def pang(M):
    q=np.stack([np.abs(M[...,0]),M[...,1],M[...,2]],-1); d=np.abs(el(q,(.055,yp+.045,zt-.022),(.080,.066,.056)))-.004; d=np.maximum(d,-(q[...,1]-(yp-.03)-.35*(q[...,2]-zt))); d=np.maximum(d,q[...,2]-(zt+.030)); return np.minimum(d,gab(kap(q,(.075,yp,zt),(.012,yp-.022,zt+.036),.0085),kap(q,(.075,yp-.01,zt-.012),(.042,yp-.055,zt-.012),.009),k=.008))
taruh('panggulT',pang,(-.145,yp-.075,zt-.09),(.145,yp+.12,zt+.06),.0042,'panggul')
for s in 'LR':
    a,b,c=AW['paha'+s],AW['betis'+s],AW['kaki'+s]; g=1 if a[0]>0 else -1; q=lambda u,v,r1,r2,u2=.021:(lambda M:gab(kap(M,u,v,r1,r2),el(M,u,(u2,)*3),el(M,v,(u2,u2*.8,u2)),k=.014))
    lo=lambda *p:np.min(p,0)-.045; hi=lambda *p:np.max(p,0)+.045; a2=a+np.array([g*.036,-.012,0]); f1=lambda M,a=a,a2=a2,b=b:gab(kap(M,a2,b,.0135,.0125),el(M,a,(.021,)*3),kap(M,a,a2,.0125),el(M,b+np.array([0,.006,0]),(.031,.020,.024)),k=.014); taruh('femur'+s,f1,lo(a,a2,b),hi(a,a2,b),.0042,'paha'+s)
    f2=lambda M,b=b,c=c,g=g:np.minimum(gab(kap(M,b-np.array([0,.028,0]),c,.0125,.0095),el(M,b-np.array([0,.026,0]),(.030,.015,.022)),k=.014),kap(M,b+np.array([g*.024,-.05,-.008]),c+np.array([g*.020,.0,-.004]),.0052)); taruh('tibia'+s,f2,lo(b,c),hi(b,c),.0042,'betis'+s)
    a,b,c=AW['lengan'+s],AW['bawah'+s],AW['tangan'+s]; taruh('humerus'+s,q(a,b,.0095,.0085,.0165),lo(a,b),hi(a,b),.0040,'lengan'+s); f3=lambda M,b=b,c=c:np.minimum(gab(kap(M,b,c,.0062,.0050),el(M,b,(.0125,)*3),k=.008),kap(M,b+np.array([0,0,.014]),c+np.array([0,0,.010]),.0050)); taruh('ulna'+s,f3,lo(b,c),hi(b,c),.0040,'bawah'+s)
    k0=AW['bahu'+s]; taruh('selangka'+s,lambda M,k0=k0,a=a:kap(M,k0,a+np.array([0,.02,0]),.0062),lo(k0,a),hi(k0,a),.0040,'bahu'+s)
def tengkorak(M):
    x=np.abs(M[...,0]); q=np.stack([x,M[...,1],M[...,2]],-1); d=np.abs(el(q,(0,ym,zk),(.071,.079,.092)))-.003; d=np.maximum(d,-(q[...,1]-(ym-.055)-.25*(q[...,2]-zk))); r=gab(kap(q,(.030,ym-.070,zk+.062),(.050,ym-.050,zk+.01),.008),kap(q,(0,ym-.082,zk+.078),(.030,ym-.070,zk+.062),.010),k=.01); m=el(q,(.028,ym-.012,zk+.086),(.018,.015,.03)); return np.maximum(np.minimum(np.minimum(d,r),kap(q,(.012,ym-.046,zk+.080),(.045,ym-.030,zk+.058),.010)),-m)
taruh('tengkorak',tengkorak,(-.09,ym-.105,zk-.11),(.09,ym+.095,zk+.11),.0042,'kepala')
# ---------- bungkus ----------
def normal(v,t): n=np.zeros_like(v); c=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); [np.add.at(n,t[:,k],c) for k in range(3)]; return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9)
import io; D=io.BytesIO(); M={'tulang':TL,'induk':IND,'awal':np.round(G,4).tolist(),'daerah':NR,'skala':1/16000,'kulit':{},'organ':[]}
def tulis(a): p=D.tell(); D.write(a.tobytes()); D.write(b'\0'*((-D.tell())%4)); return [p,int(a.size)]
o=np.argsort(-B,1)[:,:4]; wt=np.take_along_axis(B,o,1); wt/=wt.sum(1,keepdims=True)
M['kulit']={'p':tulis(np.round(P*16000).astype(np.int16)),'n':tulis(np.round(N*127).astype(np.int8)),'t':tulis(T.astype(np.uint16)),'j':tulis(o.astype(np.uint8)),'w':tulis(np.round(wt*255).astype(np.uint8)),'d':tulis(idr.astype(np.uint8)),'k':tulis(np.round(kr*255).astype(np.uint8))}
for n,v,t,s in O:
    print(n,len(v),len(t)); assert len(v)<65536; nv=normal(v,t); tengah=v.mean(0); luar=np.sign(((v-tengah)*nv).sum()); 
    if luar<0 and n not in('rusuk','tulangP','tengkorak','panggulT'): t=t[:,::-1]; nv=-nv
    M['organ'].append({'n':n,'s':s,'p':tulis(np.round(v*16000).astype(np.int16)),'m':tulis(np.round(nv*127).astype(np.int8)),'t':tulis(t.astype(np.uint16))})
open(A+'/model/tubuh.js','w').write('// Dibuat oleh alat/tubuh.py. Kulit dan bobotnya dari MakeHuman (CC0).\nwindow.TUBUH_DATA='+json.dumps(M,separators=(',',':'))+';\nwindow.TUBUH_ISI="'+base64.b64encode(D.getvalue()).decode()+'";\n'); print('ukuran',os.path.getsize(A+'/model/tubuh.js')/1e6)
