# Dua lagu abad pertengahan asli GIFARGO, hadiah kartu Epic: Kidung Kecapi dan Tarian Obor. Semua nada dibuat di sini, tanpa rekaman orang lain.
# Pakai: python3 alat/kidung.py   (butuh numpy, scipy, ffmpeg)
import numpy as np, os, subprocess
from scipy.signal import fftconvolve, lfilter, butter
from scipy.io import wavfile
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR=44100; RNG=np.random.RandomState(7); NT={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def hz(n): return 440*2**((NT[n[0]]+(1 if '#' in n else -1 if 'b' in n else 0)+12*(int(n[-1])+1)-69)/12)
def petik(f,L,kuat=1,terang=.5,redam=.9965):   # senar Karplus-Strong
    N=int(SR/f-.5); d=SR/f-.5-N; b=RNG.uniform(-1,1,N); b=lfilter([1-terang*.0+0,terang],[1],b); k=max(1,int(N*.13)); b=b-np.roll(b,k); n=int(L*SR); x=np.zeros(n); x[:min(N,n)]=b[:min(N,n)]
    a=np.zeros(N+3); a[0]=1; g=redam; a[N]+=-g*(.5)*(1-d)*1.0; a[N+1]+=-g*(.5)*1.0; a[N+2]+=-g*.5*d; y=lfilter([1],a,x); e=np.ones(n); r=int(.03*SR); e[-r:]=np.linspace(1,0,r); y=y*e; y=lfilter(*butter(2,[70/(SR/2),6200/(SR/2)],'band'),y); return kuat*y/(np.abs(y).max()+1e-9)
def suling(f,L,kuat=1,getar=.006):   # suling kayu: dasar yang bulat, sedikit napas
    n=int((L+.12)*SR); t=np.arange(n)/SR; v=1+getar*np.clip((t-.18)/.3,0,1)*np.sin(2*np.pi*5.1*t+RNG.rand()*6); ph=2*np.pi*np.cumsum(f*v*(1-.02*np.exp(-t/.02)))/SR; y=np.sin(ph)+.22*np.sin(2*ph+.4)+.16*np.sin(3*ph)+.04*np.sin(4*ph+1)+.03*np.sin(5*ph); s=RNG.normal(0,1,n); s=lfilter(*butter(2,[max(200,f*.9)/(SR/2),min(.95,f*3.2/(SR/2))],'band'),s); e=np.clip(t/.045,0,1)**.8*np.clip((L+.10-t)/.10,0,1)*(1-.12*np.exp(-t/.08)); return kuat*(y*.72+s*(.10+.35*np.exp(-t/.03)))*e
def gendang(j,kuat=1):   # gendang bingkai: dum, tak, ka
    n=int(.7*SR); t=np.arange(n)/SR; s=RNG.normal(0,1,n)
    if j=='D': return kuat*(np.sin(2*np.pi*np.cumsum(74+62*np.exp(-t/.030))/SR)*np.exp(-t/.20)+.10*lfilter(*butter(2,900/(SR/2)),s)*np.exp(-t/.02))
    f=(1500,5200) if j=='T' else (2600,8200); return kuat*(.55*lfilter(*butter(2,[f[0]/(SR/2),f[1]/(SR/2)],'band'),s)*np.exp(-t/(.035 if j=='T' else .02))+.25*np.sin(2*np.pi*(340 if j=='T' else 480)*t)*np.exp(-t/.03))
def giring(kuat=1): n=int(.35*SR); t=np.arange(n)/SR; return kuat*sum(np.sin(2*np.pi*f*t+RNG.rand()*6) for f in (5230,6480,7310,8870))*np.exp(-t/.07)*.2
class Pita:
    def __init__(s,L): s.n=int(L*SR); s.x=np.zeros((s.n,2)); s.g=np.zeros((s.n,2))
    def taruh(s,t,y,p=0,ruang=.3):   # ujungnya melingkar ke awal supaya menyambung
        i=(int(t*SR)+np.arange(len(y)))%s.n; l,r=np.cos((p+1)*np.pi/4),np.sin((p+1)*np.pi/4)
        for k,q in ((0,l),(1,r)): np.add.at(s.x[:,k],i,y*q); np.add.at(s.g[:,k],i,y*q*ruang)
    def jadi(s,nama,keras=.86):
        n=int(2.4*SR); t=np.arange(n)/SR; o=s.x.copy()
        for k in (0,1): ir=RNG.normal(0,1,n)*np.exp(-t/.55); ir=lfilter(*butter(2,[180/(SR/2),4800/(SR/2)],'band'),ir); ir/=np.sqrt((ir**2).sum()); w=fftconvolve(np.concatenate([s.g[-n:,k],s.g[:,k]]),ir)[n:n+s.n]; o[:,k]+=w*.95
        o=np.tanh(o/np.percentile(np.abs(o),99.7)*.9); o*=keras/np.abs(o).max(); a=int(.4*SR); o=np.concatenate([o[-a:],o,o[:int(.7*SR)]]); wavfile.write('/tmp/uji/k.wav',SR,(o*32767).astype(np.int16)); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/uji/k.wav','-b:a','112k',f'{A}/musik/{nama}.mp3'],check=True); print(nama,round(s.n/SR,4),os.path.getsize(f'{A}/musik/{nama}.mp3')//1024,'KB')
def urai(s): return [[(q.split(':')[0],int(q.split(':')[1])) for q in b.split()] for b in s.split('|')]
AK={'Dm':['D3','A3','D4','F4'],'C':['C3','G3','C4','E4'],'Am':['A2','E3','A3','C4'],'F':['F2','C3','A3','C4'],'G':['G2','D3','G3','B3'],'Gd':['G2','D3','G3','D4'],'D':['D3','A3','D4','A4'],'Em':['E3','B3','E4','G4']}
def kidung():
    e=60/198; A1=urai('D5:2 E5:1 F5:2 E5:1|D5:2 C5:1 G4:3|A4:2 C5:1 D5:2 E5:1|C5:3 A4:3|F5:2 E5:1 D5:2 C5:1|E5:2 C5:1 G4:3|B4:2 C5:1 D5:2 B4:1|D5:6'); B1=urai('A5:2 G5:1 F5:3|E5:2 F5:1 G5:3|F5:2 E5:1 D5:2 E5:1|C5:3 A4:3|D5:2 C5:1 A4:2 C5:1|G4:2 A4:1 C5:3|B4:2 D5:1 G5:2 F5:1|D5:6'); ca=['Dm','C','Dm','Am','F','C','G','Dm']; cb=['F','C','Dm','Am','Dm','C','G','Dm']; P=Pita(40*6*e); b0=0
    for no,(mel,ch,alat) in enumerate(((None,ca,''),(A1,ca,'s'),(B1,cb,'s'),(A1,ca,'k'),(A1,ca,'sk'))):
        for b in range(8):
            t=(b0+b)*6*e; c=AK[ch[b]]
            for i,k in enumerate((0,1,2,3,2,1)): P.taruh(t+i*e+RNG.uniform(0,.012),petik(hz(c[k]),2.6,.34 if i else .46,.35),-.25,.35)
            if mel:
                q=t
                for n,d in mel[b]:
                    if 's' in alat: P.taruh(q+.01,suling(hz(n),d*e*.96,.30),.22,.75)
                    if 'k' in alat: P.taruh(q,petik(hz(n) if 's' not in alat else hz(n[:-1]+str(int(n[-1])-1)),2.2,.42,.55),.05,.45)
                    q+=d*e
            if no in(2,4) and b%2==0: P.taruh(t,gendang('D',.16),0,.4); P.taruh(t+3*e,gendang('T',.05),.1,.4)
        b0+=8
    P.jadi("kidung",.42)
def obor():
    e=.168; A1=urai('G4:2 A4:1 B4:2 C5:1|D5:2 D5:1 E5:2 D5:1|C5:2 B4:1 A4:2 G4:1|A4:3 D4:3|G4:2 A4:1 B4:2 C5:1|D5:2 G5:1 F5:2 E5:1|D5:2 C5:1 B4:2 A4:1|G4:6'); B1=urai('G5:2 G5:1 F5:2 E5:1|D5:2 E5:1 F5:3|E5:2 D5:1 C5:2 B4:1|C5:2 D5:1 A4:3|G5:2 F5:1 E5:2 D5:1|E5:2 F5:1 D5:2 B4:1|C5:2 A4:1 B4:2 A4:1|G4:6'); ca=['Gd','Gd','C','D','Gd','Gd','D','Gd']; cb=['Gd','D','C','Am','Gd','C','D','Gd']; P=Pita(72*6*e); b0=0
    for no,(mel,ch,alat) in enumerate(((A1,ca,'k'),(A1,ca,'s'),(B1,cb,'s'),(B1,cb,'sk'),(A1,ca,'k'),(A1,ca,'sk'),(B1,cb,'k'),(B1,cb,'s2'),(A1,ca,'sk'))):
        for b in range(8):
            t=(b0+b)*6*e; c=AK[ch[b]]
            for i,v in ((0,.42),(2,.20),(3,.32),(5,.20)):
                for j,k in enumerate(c if i in(0,3) else c[1:]): P.taruh(t+i*e+j*.011,petik(hz(k),1.0,v*.6,.45,.992),-.32,.25)
            q=t
            for n,d in mel[b]:
                if 's' in alat: P.taruh(q+.006,suling(hz(n)*2 if alat=='s2' else hz(n)*(2 if 'k' in alat else 1),d*e*.86,.24,.004),.26,.6)
                if 'k' in alat: P.taruh(q,petik(hz(n),1.3,.50,.7,.994),.08,.35)
                q+=d*e
            for i,(j,v) in enumerate((('D',.55),('',0),('K',.16),('T',.30),('',0),('T',.20)) if b%4!=3 else (('D',.55),('K',.14),('T',.22),('D',.40),('T',.24),('T',.28))):
                if j and (no>0 or b>3): P.taruh(t+i*e,gendang(j,v),0,.28)
            if no in(2,3,6,7,8): P.taruh(t,giring(.10),.4,.3); P.taruh(t+3*e,giring(.07),.4,.3)
        b0+=8
    P.jadi("obor",.42)
kidung(); obor()
