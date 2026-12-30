# Membuat 29 kartu tambahan: 16 Common, 6 Epic, 3 Legendary, 2 Mythos, 2 Beyond, dan bingkai baru untuk 9 Super Rare.
# Makin tinggi tingkatnya, makin kaya latar, bingkai, dan lapisannya. Kartu Epic ke atas punya lapisan terpisah (<id>-l latar, <id>-s benda) supaya bisa bergerak.
# Nama kartu tidak ikut digambar: aplikasinya yang menulis, supaya bisa dua bahasa.
# Pakai: python3 alat/kartu2.py semua|nama,nama [sampel]   (RAKIT=1 hanya menyusun ulang tanpa merender)
import sys, os, math, random
_a2=sys.argv[:]; sys.argv=['kartu','x','40']; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kartu as Q; from kartu import *
sys.argv=_a2; Q.SM=int(_a2[2]) if len(_a2)>2 else 56; bk=lambda p,s,m,rot=(0,0,0),n=20: bola(p,s,m,n,rot); T2='/tmp/uji'
KY=lambda c='#A8693C': mat(c,.62); PT='#FFF8EC'
# ================= COMMON: satu benda sehari-hari =================
@simbol
def pensil():
    grup((0,0,.05),(0,.62,-.2)); tabung((0,0,.15),.30,2.6,'#F2B53A',s=6,b=.02,halus=False); tabung((0,0,-1.42),.30,.56,'#F6DDB4',.09,s=24) if False else None; tabung((0,0,-1.44),.09,.58,'#F6DDB4',.30,s=24,b=0); tabung((0,0,-1.72),.012,.18,'#3A3A46',.10,s=16,b=0); tabung((0,0,1.55),.315,.24,mat('#C9CEDC',.25,m=1),s=24); [cincin((0,0,z),.315,.02,mat('#A9B0C4',.25,m=1)) for z in (1.48,1.62)]; tabung((0,0,1.86),.30,.40,'#F08FA8',s=24,b=.10); GS.pop()
    kotak((-.2,.5,-1.75),(2.6,1.4,.10),'#FFFDF6',.02,(0,0,.18)); [kotak((-.2+.1*i-.2,-.22+.28*i,-1.69),(1.6-.2*i,.02,.012),'#8FA6C8',0,(0,0,.18)) for i in range(4)]; tali([(-1.15,-.55,-1.66),(-.95,-.45,-1.66),(-.85,-.62,-1.66),(-.62,-.42,-1.66)],.022,'#3A3A46')
@simbol
def batu():
    for i,(x,z,a,b,c) in enumerate(((0,-1.42,1.15,.42,'#8E97A6'),(.10,-.76,.86,.34,'#A9B1BE'),(-.08,-.20,.64,.27,'#7E8899'),(.05,.26,.46,.21,'#B9C0CC'),(-.02,.62,.30,.16,'#99A2B2'))): bola((x,0,z),(a,a*.72,b),mat(c,.85),32,(0,.05*(-1)**i,.4*i)); bola((x-a*.3,-a*.45,z+b*.35),(a*.30,a*.12,b*.25),mat('#D3D9E2',.9),16)
    tabung((0,.1,-1.84),1.75,.10,mat('#9FD4DC',.08,cc=1),s=60); [cincin((0,.1,-1.775),r,.012,mat('#E6FAFC',.2)) for r in (1.32,1.52)]; tali([(.0,-.05,.76),(.05,-.06,.95),(.02,-.05,1.12)],.018,'#5E9E4E'); [bola((s*.14+.02,-.06,1.15),(.15,.05,.08),mat('#8CCB5E',.6),14,(0,s*.5,0)) for s in (-1,1)]
@simbol
def roti():
    grup((0,0,-.35),(0,-.08,.1)); g=halus([(-1.15,-.75),(1.15,-.75),(1.12,.25),(1.25,.62),(.95,1.0),(0,1.12),(-.95,1.0),(-1.25,.62),(-1.12,.25)],6); pelat(g,mat('#C97F3A',.6),.34,.10); pelat([(x*.88,z*.86+.02) for x,z in g],mat('#FBE3B4',.85),.02,.03,y=-.44); r=random.Random(3); [bola((r.uniform(-.8,.8),-.48,r.uniform(-.5,.75)),(r.uniform(.03,.07),.02,r.uniform(.03,.06)),mat('#E8C788',.9),10) for _ in range(16)]; kotak((.18,-.52,.62),(.62,.16,.42),mat('#FFE27A',.35,cc=.6),.07,(.1,.15,0)); tali([(.45,-.60,.45),(.55,-.62,.1),(.52,-.60,-.12)],.075,mat('#FFE27A',.35,cc=.6),[1,.9,1.2]); GS.pop(); tabung((0,.1,-1.55),1.55,.10,'#8FB4D8',s=60,b=.03); tabung((0,.1,-1.50),1.25,.05,'#FFFDF6',s=60)
    [tali([(x,.3,1.05),(x+.12,.3,1.35),(x-.10,.3,1.65),(x+.08,.3,1.98)],.045,mat('#FFFFFF',.9,al=.55),[.5,1,.8,.1]) for x in (-.55,0,.55)]
@simbol
def payung():
    grup((0,0,-.05),(-.18,.16,0)); n=8
    for i in range(n):
        a0,a1=2*pi*i/n,2*pi*(i+1)/n; m=7; v=[]
        for k in range(m+1):
            t=k/m*pi*.46
            for q in range(5): a=a0+(a1-a0)*q/4; dr=1.62*sin(t)*(1-.05*sin(pi*q/4)); v.append((cos(a)*dr,sin(a)*dr,.45+1.25*cos(t)-(.10*sin(pi*q/4) if k==m else 0)))
        jaring(v,[(5*k+q,5*k+q+1,5*k+q+6,5*k+q+5) for k in range(m) for q in range(4)],mat(['#E8503C','#FFF3E0'][i%2],.6),halus=True)
    tabung((0,0,.25),.045,2.9,'#6A4630',s=12); tabung((0,0,1.78),.035,.22,mat('#F2C04A',.3,m=1),.01,s=12); tali([(0,0,-1.15),(0,-.02,-1.5),(.18,-.02,-1.72),(.40,-.02,-1.60),(.44,-.02,-1.42)],.07,'#8A5236'); GS.pop(); r=random.Random(4); [bola((x,-.9 if i%2 else .8,z),(.035,.035,.11),mat('#D6F2FF',.05,cc=1),10,(0,-.12,0)) for i,(x,z) in enumerate([(r.uniform(-1.9,1.9),r.uniform(-2.0,2.2)) for _ in range(30)])]
@simbol
def sepatu():
    grup((0,0,-.45),(0,0,-.42)); S=mat('#3F7FC0',.6); g=halus([(-1.35,-.55),(-1.38,.55),(-1.05,.98),(-.62,.90),(-.42,.48),(.10,.16),(.72,-.02),(1.30,-.16),(1.52,-.45),(1.42,-.62),(0,-.64)],6); pelat(g,S,.40,.14); pelat(halus([(-1.52,-.58),(1.55,-.58),(1.72,-.72),(1.60,-.92),(0,-.95),(-1.45,-.95),(-1.62,-.76)],5),PT,.46,.10); pelat([(x*.985,z) for x,z in halus([(-1.50,-.72),(1.60,-.74),(1.58,-.80),(-1.50,-.79)],3)],'#E8503C',.56,.02); pelat(halus([(.75,-.05),(1.30,-.18),(1.52,-.46),(1.40,-.60),(.72,-.60)],5),PT,.42,.14)
    [tali([(-.40+.20*i,-.42,.52-.13*i),(-.32+.20*i,-.10,.72-.13*i),(-.40+.20*i,.40,.50-.13*i)],.045,PT) for i in range(5)]; tali([(-.55,-.30,.85),(-.75,-.72,.78),(-.55,-.80,.45),(-.42,-.52,.62)],.035,PT); tali([(-.42,-.35,.80),(-.20,-.80,.78),(-.05,-.72,.45),(-.35,-.52,.66)],.035,PT); pelat(halus([(-1.10,.25),(-.55,-.05),(.12,-.42),(-.30,-.42),(-.95,-.20)],5),PT,.42,.13); bola((-.85,0,.95),(.34,.30,.14),mat('#2A4A78',.9),20); GS.pop(); [bola((x,.2,-1.85),(.5,.3,.06),mat('#D8C49A',1),14) for x in (-1.2,-.3,.6,1.3)]
@simbol
def perahu():
    grup((0,0,.0),(0,-.10,.28)); K1,K2,K3=mat('#FFFDF6',.8),mat('#E3E8F2',.8),mat('#F6F1E6',.8); jaring([(-1.55,0,.05),(1.55,0,.05),(1.02,-.42,-.72),(-1.02,-.42,-.72)],[(0,1,2,3)],K1,.01); jaring([(-1.55,0,.05),(1.55,0,.05),(1.02,.42,-.72),(-1.02,.42,-.72)],[(0,3,2,1)],K2,.01); jaring([(-1.02,-.42,-.72),(1.02,-.42,-.72),(1.02,.42,-.72),(-1.02,.42,-.72)],[(0,1,2,3)],K2); jaring([(-.95,-.05,-.02),(.95,-.05,-.02),(0,-.03,1.45)],[(0,1,2)],K1,.01); jaring([(0,-.055,-.02),(.95,-.055,-.02),(0,-.035,1.45)],[(0,1,2)],K2,.005); tali([(-1.0,-.40,-.42),(0,-.44,-.44),(1.0,-.40,-.42)],.012,'#C9D2E2'); jaring([(-.02,-.03,1.72),(-.02,-.03,1.42),(.42,-.05,1.58)],[(0,1,2)],mat('#E8503C',.7)); tabung((-.02,-.03,1.55),.014,.42,'#8A5236',s=8,b=0); GS.pop()
    for k,(z,c,y) in enumerate(((-.92,'#4FB4E4',.5),(-1.25,'#3496CC',0),(-1.62,'#1F78B0',-.5))): tali([(-2.4,y,z),(-1.6,y,z+.13),(-.8,y,z-.05),(0,y,z+.12),(.8,y,z-.05),(1.6,y,z+.13),(2.4,y,z)],.30,mat(c,.2,cc=.7)); kotak((0,y,z-.6),(5,.4,1.0),mat(c,.3),.02)
@simbol
def lilin():
    tabung((0,0,-1.55),1.05,.12,mat('#D9A84A',.3,m=1),s=48,b=.04); cincin((0,0,-1.49),1.02,.05,mat('#D9A84A',.3,m=1)); tabung((0,0,-1.32),.46,.34,mat('#D9A84A',.3,m=1),s=36,b=.04); cincin((1.20,0,-1.42),.22,.05,mat('#D9A84A',.3,m=1),(pi/2,0,0)); tabung((0,0,-.35),.36,1.75,mat('#FFF1D6',.55,malam=('#FFC27A',.10)),s=36,b=.05); [bola((cos(a)*.35,sin(a)*.35,.48-h/2),(.075,.06,h/2+.06),mat('#FFF1D6',.5),12) for a,h in ((-1.2,.5),(-2.0,.8),(-.5,.35),(-1.6,.28))]; tabung((0,0,.60),.018,.22,'#3A2A24',s=8,b=0)
    pelat(halus([(0,1.62),(.20,1.18),(.28,.86),(.16,.62),(0,.56),(-.16,.62),(-.28,.86),(-.16,1.20)],6),mat('#FF9A2A',.4,malam=('#FF8A1A',2.6)),.05,.06); pelat(halus([(0,1.30),(.10,1.02),(.14,.84),(.06,.68),(0,.65),(-.06,.68),(-.14,.84),(-.08,1.05)],6),mat('#FFF0B0',.4,malam=('#FFE9A0',4)),.05,.04,y=-.12); r=random.Random(6); [bola((r.uniform(-1.7,1.7),.2,r.uniform(-1.4,2.1)),r.uniform(.015,.04),mat('#FFD27A',.4,malam=('#FFC04A',4)),8) for _ in range(16)]
@simbol
def buku():
    grup((0,0,-.35),(-.62,0,0)); 
    for s in (-1,1):
        kotak((s*.82,.03,-.03),(1.62,.09,2.2),'#2F6FA8',.03,(0,0,s*.14)); 
        for k in range(5): P=[(s*t*1.52,-.10-.05*k-.30*sin(t*pi)**.8*(.6+.08*k)+.10*t*.4,0) for t in [i/12 for i in range(13)]]; jaring([(x,y,z) for x,y,_ in P for z in (-1.02,1.02)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(12)],mat(['#EDE3CC','#F6EEDC','#FBF5E8','#FFFBF0','#FFFDF6'][k],.9),halus=True)
        [tali([(s*(.24+.10*i),-.55-.0*i,.72-.24*q) for i in range(11 if (q%4) else 7)],.013,'#9AA8C0') for q in range(7)]
    kotak((.06,-.36,-1.0),(.12,.03,.75),mat('#E8503C',.6),.01); GS.pop(); r=random.Random(9); [pelat([(x+sin(k*pi/4)*(s if k%2==0 else s*.36),z+cos(k*pi/4)*(s if k%2==0 else s*.36)) for k in range(8)],mat('#FFE9A0',.4,malam=('#FFD95A',2)),.02,.02,y=-.4) for x,z,s in ((-.7,1.35,.20),(.15,1.75,.28),(.85,1.25,.16),(-.2,1.05,.12),(1.2,1.8,.12),(-1.3,1.9,.13))]
@simbol
def daun():
    G1=lambda a,c,s,x,z,y=0:(grup((x,y,z),(0,a,0),s),pelat(halus([(0,-1.0),(.42,-.55),(.62,.05),(.42,.70),(0,1.25),(-.42,.70),(-.62,.05),(-.42,-.55)],7),mat(c,.5,cc=.25),.02,.05),tali([(0,-.09,-1.45),(0,-.10,-.6),(0,-.10,1.05)],.030,mat('#FFE9B0',.6),[1.4,1,.3]),[tali([(0,-.09,q),(t*.24,-.10,q+.18),(t*.44,-.08,q+.40)],.014,mat('#FFE9B0',.6),[1,.8,.3]) for q in (-.65,-.25,.15,.5) for t in (-1,1)],GS.pop())
    G1(.42,'#E8803A',1.22,.05,.20); G1(-.9,'#F2B53A',.52,-1.25,-1.25,-.2); G1(1.35,'#C9522E',.46,1.2,-1.45,-.1); G1(-.35,'#F0A040',.34,1.35,1.5,.3); [tali([(x,.4,z),(x+.35,.4,z+.10),(x+.75,.4,z-.02)],.018,mat('#FFFFFF',.9,al=.6),[.2,1,.1]) for x,z in ((-1.7,1.2),(-1.5,.2),(.9,.6),(.5,-1.0),(-1.0,-.7))]
@simbol
def gelas():
    n=48; P=[(.74,-1.45),(.80,-1.0),(.92,.8),(.96,1.25)]; jaring([(cos(2*pi*i/n)*r,sin(2*pi*i/n)*r,z) for r,z in P for i in range(n)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(3) for i in range(n)],mat('#EAF8FF',.03,cc=1,al=.20),halus=True); cincin((0,0,1.25),.96,.030,mat('#FFFFFF',.05,cc=1,al=.75)); tabung((0,0,-1.45),.76,.10,mat('#D6F0FF',.05,cc=1,al=.7),s=48,b=.03); jaring([(cos(2*pi*i/n)*r,sin(2*pi*i/n)*r,z) for r,z in ((.70,-1.38),(.76,-1.0),(.855,.55)) for i in range(n)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(2) for i in range(n)],mat('#6FC8F0',.05,cc=1,al=.55),halus=True); tabung((0,0,.55),.855,.02,mat('#B8E8FF',.05,cc=1,al=.8),s=48,b=0); r=random.Random(5); [bola((r.uniform(-.6,.6),-.35,r.uniform(-1.2,.4)),r.uniform(.02,.06),mat('#FFFFFF',.05,cc=1,al=.7),12) for _ in range(16)]
    grup((.52,-.30,1.30),(0,-.3,.2)); tabung((0,0,0),.42,.10,'#FFD95A',s=40,rot=(pi/2,0,0),b=.03); tabung((0,-.06,0),.35,.03,'#FFF6C8',s=40,rot=(pi/2,0,0),b=0); [kotak((sin(a)*.18,-.085,cos(a)*.18),(.02,.01,.30),'#FFD95A',0,(0,a,0)) for a in [k*pi/4 for k in range(8)]]; GS.pop(); tabung((0,.1,-1.62),1.5,.10,'#C9A27A',s=60,b=.03); [bola((cos(a)*.82,-.52-.1*abs(sin(a)),z),(.035,.03,.06),mat('#DDF5FF',.05,cc=1),10) for a,z in ((1.9,-.2),(1.2,.7),(1.6,-.8),(1.35,.1),(1.8,.9))]
@simbol
def benang():
    grup((-.25,0,-.55),(-.10,.10,0)); [tabung((0,0,z),.92,.20,'#C98F5A',s=48,b=.04) for z in (-1.0,1.0)]; tabung((0,0,0),.74,1.82,mat('#D8405E',.7),s=48,b=0); [cincin((0,0,-.86+.108*i),.745,.058,mat(['#E85070','#D8405E'][i%2],.6),(.05*(-1)**i,0,0)) for i in range(17)]; tabung((0,0,1.12),.20,.05,'#6A4630',s=24,b=0); GS.pop()
    grup((1.0,-.6,.30),(0,.42,0)); tabung((0,0,0),.045,3.3,mat('#D9DEE8',.18,m=1),.012,s=14,b=0,rot=(pi,0,0)); cincin((0,0,1.55),.10,.030,mat('#D9DEE8',.18,m=1),(pi/2,0,0),(.6,1,1.8)); GS.pop(); tali([(.42,-.72,-.30),(1.0,-.85,-.65),(1.55,-.75,.0),(1.15,-.68,.75),(1.35,-.62,1.35),(1.68,-.62,1.70),(1.2,-.62,2.0),(.55,-.6,1.55)],.032,mat('#E85070',.6))
@simbol
def kursi():
    grup((0,0,-.25),(-.02,0,.55)); M=mat('#A8693C',.5,cc=.3); [tabung((x*.72,y*.62,-.85),.085,1.35,M,.065,s=16) for x in (-1,1) for y in (-1,1)]; kotak((0,0,-.12),(1.75,1.55,.18),M,.06); kotak((0,-.02,.08),(1.55,1.35,.26),mat('#E8A33A',.85),.12); [tabung((x*.72,.62,.85),.08,1.9,M,.07,s=16) for x in (-1,1)]; [kotak((0,.62,z),(1.5,.10,.24),M,.05) for z in (.62,1.10,1.58)]; tabung((0,-.62,-.85),.05,1.4,M,s=12,rot=(0,pi/2,0)); kotak((-.18,-.06,.26),(.85,.60,.14),mat('#FFF3E0',.9),.07,(0,.1,.3)); GS.pop(); tabung((0,.1,-1.86),1.7,.06,mat('#7FB0C8',.9),s=60); cincin((0,.1,-1.83),1.45,.03,mat('#FFF3E0',.9))
@simbol
def kancing():
    for x,y,z,s,c,a in ((-.35,.1,.45,1.05,'#E8503C',(.25,-.25,.3)),(.85,-.3,-.55,.72,'#3F8FD0',(.35,.3,0)),(-.75,-.5,-1.15,.62,'#F2B53A',(.45,-.2,.6)),(.95,.2,1.25,.42,'#58B47E',(.2,.4,.2))): grup((x,y,z),a,s); m=mat(c,.28,cc=.8); g=[[(sin(t)*1.0,cos(t)*1.0) for t in [i*2*pi/60 for i in range(60)]]]+[[(px+sin(t)*.13,pz+cos(t)*.13) for t in [-i*2*pi/20 for i in range(20)]] for px in (-.24,.24) for pz in (-.24,.24)]; pelat(g,m,.06,.07); cincin((0,-.13,0),.84,.09,m,(pi/2,0,0)); [tali([(p,-.18,-.24),(-p*.0+p*.3,-.24,0),(-p,-.18,.24)],.05,PT) for p in (-.24,.24)]; GS.pop()
@simbol
def gembor():
    M=mat('#4FA88A',.35,cc=.5); grup((.15,0,-.45),(0,0,.25)); tabung((0,0,-.1),.82,1.45,M,.72,s=48,b=.05); [cincin((0,0,z),r,.045,mat('#F2C04A',.3,m=1)) for z,r in ((-.76,.82),(.58,.73))]; tali([(-.70,0,-.45),(-1.2,0,-.05),(-1.55,0,.75)],.13,M,[1.3,1,.8]); grup((-1.66,0,.92),(0,-.62,0)); tabung((0,0,0),.12,.34,M,.32,s=28); tabung((0,0,.18),.32,.05,mat('#F2C04A',.3,m=1),s=28); GS.pop(); tali([(.70,0,-.45),(1.42,0,-.1),(1.35,0,.75),(.45,0,1.25),(-.42,0,.95),(-.55,0,.55)],.075,M); GS.pop()
    [bola((-1.75-.10*k+.18*(q-1),-.1*q,.75-.42*k-.08*q),(.045,.045,.09),mat('#BFEAFF',.05,cc=1),12) for k in range(4) for q in range(3)]; tabung((-1.55,-.1,-1.70),.50,.50,'#C9744A',.60,s=30); tali([(-1.55,-.1,-1.45),(-1.52,-.12,-1.1),(-1.55,-.12,-.95)],.035,'#5E9E4E') ; [bola((-1.55+s*.20,-.15,-.95),(.22,.07,.11),mat('#8CCB5E',.5),14,(0,s*.5,0)) for s in (-1,1)]
@simbol
def telur():
    grup((0,0,-.75),(0,0,0),1.32); r=random.Random(7)
    for i in range(90): a=r.uniform(0,2*pi); q=r.uniform(.75,1.25); z=r.uniform(-.42,.12); tali([(cos(a)*q,sin(a)*q*.8,z),(cos(a+.35)*(q+.05),sin(a+.35)*(q+.05)*.8,z+r.uniform(-.1,.12)),(cos(a+.75)*q,sin(a+.75)*q*.8,z+r.uniform(-.05,.1))],.030,['#B98A5E','#9A6E44','#D2A878'][i%3],[.6,1,.4],4)
    bola((0,0,-.25),(1.0,.8,.35),mat('#8A6242',.9),24); [bola((x,y,z+.95),(.50*s,.48*s,.66*s),mat(c,.55),36,(a,b,0)) for x,y,z,s,c,a,b in ((-.42,-.10,-.35,1.0,'#CFE6EE',.1,-.18),(.50,-.05,-.42,.95,'#FBEBD0',.1,.22),(.06,-.38,-.55,.92,'#E0F0E0',.25,.02))]
    [bola((x+r.uniform(-.28,.28),y-.42,z+.95+r.uniform(-.3,.4)),(.03,.02,.03),mat('#A88E78',.8),8) for x,y,z in ((-.42,-.02,-.35),(.50,0,-.42),(.06,-.32,-.55)) for _ in range(7)]; tali([(.42,-.52,1.0),(.55,-.55,.85),(.44,-.56,.73),(.60,-.55,.59)],.018,'#6A4630'); GS.pop(); [bola((x,.2,z+.45),(.03,.03,.16),mat('#FFE9A0',.4,malam=('#FFD95A',2)),8,(0,a,0)) for x,z,a in ((.0,1.0,0),(.5,.9,.5),(-.5,.9,-.5))]
@simbol
def kaktus():
    M=mat('#5AA868',.6); 
    def ruas(p,h,r): 
        for k in range(12): a=k*2*pi/12; tali([(p[0]+cos(a)*r*.62,p[1]+sin(a)*r*.62,p[2]),(p[0]+cos(a)*r*.80,p[1]+sin(a)*r*.80,p[2]+h*.5),(p[0]+cos(a)*r*.55,p[1]+sin(a)*r*.55,p[2]+h*.92),(p[0],p[1],p[2]+h)],r*.34,M,[1,1,.9,.5],5); [bola((p[0]+cos(a)*r*1.08,p[1]+sin(a)*r*1.08,p[2]+h*q),.022,'#FFF6DC',6) for q in (.2,.4,.6,.8)]
        tabung((p[0],p[1],p[2]+h*.45),r*.75,h*.9,M,s=20,b=.02)
    ruas((0,0,-1.0),2.1,.50); tali([(.42,0,-.25),(.95,0,-.25),(1.05,0,.10)],.20,M,[1,1.05,1]); ruas((1.05,0,.0),.85,.26); tali([(-.42,0,.05),(-.90,0,.05),(-1.0,0,.35)],.18,M); ruas((-1.0,0,.28),.70,.23); tabung((0,0,-1.45),.62,.85,'#C9744A',.82,s=40,b=.04); cincin((0,0,-1.02),.82,.09,'#D9895E'); tabung((0,0,-1.0),.76,.06,'#6A4630',s=36)
    for x,z,s in ((0,1.15,.30),(1.05,.88,.18),(-1.0,1.0,.15)): [bola((x+cos(a)*s*.55,-.02+sin(a)*s*.55,z+.05),(s*.42,s*.28,s*.22),mat(['#F2617A','#FF8FA8'][k%2],.6),14,(0,-.5,a)) for k,a in enumerate([j*2*pi/7 for j in range(7)])]; bola((x,-.02,z+.10),s*.28,mat('#FFD95A',.6),12)
# ================= EPIC: rumah dan lagu =================
def pulau(c='#7FB35E',c2='#8A6242'):   # pulau melayang di bawah rumah
    r=random.Random(3); tabung((0,0,-.06),1.02,.14,c,s=40,b=.05); [bola((cos(a)*q,sin(a)*q*.9,-.22-r.uniform(0,.12)),(r.uniform(.22,.36),r.uniform(.2,.3),r.uniform(.16,.28)),mat(c2,.95),12) for a,q in [(r.uniform(0,6.28),r.uniform(.3,.82)) for _ in range(26)]]; [bola((cos(a)*q*(1-t*.75),sin(a)*q*(1-t*.75)*.9,-.30-.80*t),(.30-.17*t,.27-.15*t,.24-.09*t),mat(c2,.95),12) for a,q,t in [(r.uniform(0,6.28),r.uniform(.15,.72),k/34) for k in range(35)]]
def epik_rumah(f,c,c2,s=1.72): grup((0,0,-.95),(0,0,.0),s); pulau(); GS.append(GS[-1]@Matrix.Rotation(-.28,4,'Z')); f(c,c2); GS.pop(); GS.pop(); r=random.Random(5); [bola((r.uniform(-1.9,1.9),r.uniform(-1.2,-.4),r.uniform(-1.6,2.3)),r.uniform(.015,.045),mat('#FFE6A0',.4,malam=('#FFD27A',6)),8) for _ in range(34)]; [awan(x,.5 if i else -.9,z,q,'#E9DCFF',i) for i,(x,z,q) in enumerate(((-1.25,-1.95,.8),(1.35,-1.6,.7),(-1.5,.9,.42)))]
SM_['e_jamur']=lambda:epik_rumah(K.r_jamur,'#D9423E','#2F7E7A'); SM_['e_kastil']=lambda:epik_rumah(K.r_kastil,'#D8CFE8','#6A4FC0',1.66); SM_['e_kapal']=lambda:epik_rumah(K.r_kapal,'#3F7FB0','#D9573E',1.72); SM_['e_teko']=lambda:epik_rumah(K.r_teko,'#F7B8C6','#FFF3E0',1.75)
@simbol
def e_kecapi():   # kecapi abad pertengahan
    grup((-.10,0,-.35),(-.08,.52,.10)); g=halus([(0,1.15),(.42,.72),(.95,.10),(1.08,-.55),(.78,-1.12),(0,-1.38),(-.78,-1.12),(-1.08,-.55),(-.95,.10),(-.42,.72)],7); pelat(g,mat('#E0A85A',.4,cc=.5),.06,.05); 
    for k in range(9): a=-pi/2+pi*k/8; tali([(0,.08,1.15),(cos(a+pi/2)*.62*1.1,.08+max(0,sin(a+pi/2))*.55,.15),(cos(a+pi/2)*1.0,.08+max(0,sin(a+pi/2))*.85,-.55),(0,.08,-1.38)],.16,mat(['#7A3E22','#A8623A'][k%2],.4,cc=.5),[.4,1,1.2,.4])
    pelat([(x*1.03,z*1.03) for x,z in g],mat('#6A3A22',.4),.02,.03,y=.03); tabung((0,-.115,-.10),.36,.02,'#2A1610',s=40,rot=(pi/2,0,0),b=0); cincin((0,-.13,-.10),.37,.030,G(),(pi/2,0,0)); [tali([(cos(a)*.34,-.14,-.10+sin(a)*.34),(cos(a+.9)*.16,-.15,-.10+sin(a+.9)*.16),(cos(a+2.1)*.34,-.14,-.10+sin(a+2.1)*.34)],.014,G()) for a in [k*pi/4 for k in range(8)]]; kotak((0,-.14,-.92),(.72,.07,.09),'#5A2E1E',.02); kotak((0,-.02,1.72),(.30,.13,1.35),'#6A3A22',.03); [kotak((0,-.10,1.15+.14*i),(.30,.02,.018),G(),0) for i in range(8)]; grup((0,-.02,2.38),(.85,0,0)); kotak((0,0,.32),(.27,.10,.68),'#7A3E22',.03); [(tabung((s*.24,0,.12+.13*i),.022,.24,'#FFF3DC',s=8,rot=(0,pi/2,0),b=0),bola((s*.36,0,.12+.13*i),(.035,.05,.05),'#FFF3DC',10)) for i in range(4) for s in (-1,1)]; GS.pop(); [tabung((-.10+.04*i,-.155,.72),.0065,3.28,mat('#FFF6D8',.2,m=.6,malam=('#FFE9A0',.8)),s=6,b=0) for i in range(6)]; GS.pop()
    not_(((-1.35,1.35,.9),(1.35,.55,.8),(1.25,-1.45,.62),(-1.5,-.35,.58)))
def not_(L,c='#FFE08A'):
    for i,(x,z,s) in enumerate(L):
        grup((x,-.5,z),(0,.12*(-1)**i,0),s); m=mat(c,.3,m=.4,malam=('#FFC04A',1.5)); bola((0,0,0),(.17,.07,.125),m,18,(0,-.35,0)); tabung((.155,0,.36),.026,.72,m,s=8,b=0)
        if i%2: bola((.50,0,-.0+.10),(.17,.07,.125),m,18,(0,-.35,0)); tabung((.655,0,.46),.026,.72,m,s=8,b=0); kotak((.405,0,.77),(.54,.07,.11),m,.01,(0,-.20,0))
        else: tali([(.155,0,.72),(.30,0,.56),(.42,0,.42),(.36,0,.22)],.045,m,[1.3,1.1,.7,.2])
        GS.pop()
@simbol
def e_obor():   # genderang, suling, dan obor
    for s in (-1,1): grup((s*1.18,.35,-.35),(0,s*.10,0)); tabung((0,0,-.35),.07,2.5,'#6A3E24',.10,s=14); [cincin((0,0,z),.12,.03,G()) for z in (.55,.85)]; tabung((0,0,.78),.10,.40,'#3A2A24',.20,s=16); pelat(halus([(0,1.15),(.17,.70),(.27,.30),(.16,.02),(-.16,.02),(-.27,.32),(-.13,.62)],6),mat('#FF7A1A',.5,malam=('#FF5A0A',.9)),.04,.07,y=-.05); pelat(halus([(0,.72),(.09,.48),(.14,.24),(.08,.08),(-.08,.08),(-.14,.24),(-.07,.48)],6),mat('#FFD95A',.5,malam=('#FFC83A',1.6)),.03,.04,y=-.20); GS.pop()
    grup((0,-.2,-.70),(.30,0,0)); tabung((0,0,0),.92,1.05,mat('#8E2F3E',.5,cc=.3),s=48,b=.02); [cincin((0,0,z),.94,.075,G()) for z in (-.50,.50)]; tabung((0,0,.53),.88,.05,'#FFF3DC',s=48); [tali([(cos(a)*.98,sin(a)*.98,.48),(cos(a+pi/12)*.97,sin(a+pi/12)*.97,-.48),(cos(a+pi/6)*.98,sin(a+pi/6)*.98,.48)],.026,'#FFF3DC') for a in [k*pi/6 for k in range(12)]]; GS.pop()
    [ (grup((s*.30,-.62,.30),(.35,s*.75,0)),tabung((0,0,.35),.035,1.25,'#C99A62',s=10,b=0),bola((0,0,-.28),.10,'#FFF3DC',14),GS.pop()) for s in (-1,1)]; grup((0,.25,1.10),(0,1.25,0)); tabung((0,0,0),.085,2.3,mat('#D9B07E',.5),s=18); [bola((0,-.085,-.75+.24*i),(.035,.02,.035),'#3A2418',10) for i in range(6)]; [cincin((0,0,z),.09,.022,G()) for z in (-1.05,.85,1.05)]; GS.pop(); not_(((-.55,1.75,.62),(.75,1.65,.62)))
# ================= LEGENDARY =================
@simbol
def l_aurora():   # rusa kristal di puncak es
    E=mat('#BFF4FF',.10,m=.2,cc=1,malam=('#5FE0E8',.35)); E2=mat('#FFFFFF',.2,cc=1,malam=('#A8FFF0',.5)); grup((.05,0,-.35),(0,0,-.5),1.05)
    tali([(-.62,0,-.05),(-.2,0,.05),(.35,0,.0),(.72,0,.12)],.36,E,[.85,1.0,.95,.85]); tali([(.62,0,.15),(.86,0,.62),(.95,0,1.05)],.22,E,[1.35,.85,.72]); bola((1.10,0,1.20),(.27,.16,.17),E,20,(0,.35,0)); bola((1.32,0,1.10),(.13,.10,.09),E,16); [bola((.92,s*.14,1.36),(.05,.15,.08),E,12,(s*.5,0,0)) for s in (-1,1)]; bola((1.20,-.145,1.24),.030,'#0C2A4A',10); bola((1.45,0,1.11),.035,'#0C2A4A',10)
    [tali([(x,y,.0),(x+a,y,-.55),(x+b,y,-1.02),(x+c,y,-1.45)],.115,E,[1.5,.75,.6,.5]) for x,y,a,b,c in ((.62,-.16,.02,.10,.08),(.62,.16,.22,.18,.36),(-.55,-.16,-.12,.05,-.06),(-.55,.16,-.02,.18,.12))]; tali([(-.92,0,.10),(-1.12,0,.26),(-1.10,0,.42)],.09,E2,[1,1.1,.3])
    for s in (-1,1): P=[(.95,s*.08,1.36),(.80,s*.26,1.75),(.86,s*.48,2.20),(1.15,s*.62,2.62)]; tali(P,.055,E2,[1.2,1,.8,.3]); [tali([P[k],(P[k][0]+d,P[k][1]+s*.12,P[k][2]+h)],.042,E2,[1,.25]) for k,d,h in ((1,.36,.34),(1,-.28,.30),(2,-.26,.34),(2,.42,.24))]
    GS.pop(); r=random.Random(4); [ (grup((x,y,-2.05),(0,a,0)),tabung((0,0,h/2),w,h,mat(c,.08,cc=1,malam=('#3FC8E8',.15)),w*.10,s=6,b=.01,halus=False),GS.pop()) for x,y,h,w,a,c in ((-1.45,.2,1.5,.36,-.25,'#8FE4F8'),(1.45,.3,1.3,.34,.28,'#A8ECFF'),(-.85,-.6,.8,.26,-.12,'#C8F6FF'),(1.0,-.7,.7,.24,.18,'#BFF0FF'),(.1,-.8,.5,.22,0,'#D8FAFF'),(-1.8,-.4,.8,.22,-.4,'#A8ECFF'))]; tabung((0,.1,-1.98),1.55,.36,mat('#DDF8FF',.3,cc=.6),1.25,s=9,b=.06,halus=False)
@simbol
def l_paus():   # paus bintang di laut dalam
    B1=mat('#2F5FC0',.35,cc=.5,malam=('#1F3FA0',.35)); B2=mat('#BFE4FF',.4,cc=.4,malam=('#6FB4FF',.25)); grup((0,0,.15),(0,-.26,.38),1.02); bola((-.35,0,.05),(1.18,.72,.68),B1,40); tali([(.35,0,.05),(1.0,0,.02),(1.55,0,.30),(1.85,0,.72)],.50,B1,[1.15,.75,.36,.16]); bola((-.45,-.02,-.20),(1.02,.66,.46),B2,36); [tali([(-1.35+.02*k,-.42+.12*k,-.22-.05*k),(-.6,-.60+.12*k,-.42-.05*k),(.25,-.40+.10*k,-.34-.03*k)],.018,mat('#7FB4E8',.4)) for k in range(5)]
    for s in (-1,1): (grup((1.85,0,.75),(s*.95,-.35,0)),pelat(halus([(-.08,0),(.18,.35),(.12,.82),(-.18,1.02),(-.22,.55)],6),B1,.04,.05,rot=(pi/2,0,pi/2)),GS.pop()); (grup((-.62,s*.62,-.32),(s*1.05,.35,0)),pelat(halus([(-.22,0),(.24,0),(.34,-.55),(.18,-1.02),(-.06,-.80),(-.22,-.40)],6),B1,.035,.05,rot=(pi/2,0,0)),GS.pop())
    bola((-1.12,-.50,.10),.062,'#0A1230',14); bola((-1.135,-.555,.12),.018,mat('#FFFFFF',.2,malam=('#FFFFFF',4)),8); r=random.Random(8)
    for i in range(46): a=r.uniform(-.5,1.3); x=r.uniform(-1.25,.9); q=max(0,1-((x+.35)/1.22)**2)**.5; bola((x,-cos(a)*.73*q,.05+sin(a)*.69*q),r.uniform(.012,.035),mat('#FFF6C8',.3,malam=('#FFE9A0',6)),8)
    GS.pop(); [tali([(x,.0,z),(x+.10*s,.0,z+.32),(x+.32*s,.0,z+.48)],.05,mat('#BFF0FF',.2,cc=1,malam=('#8FE4FF',1.2)),[.6,1,.2]) for x,z,s in ((-.62,1.0,-1),(-.55,1.0,1),(-.58,1.05,-.4),(-.58,1.05,.5))]; [bola((r.uniform(-1.8,1.8),r.uniform(-.9,.4),r.uniform(-2.1,2.1)),r.uniform(.03,.10),mat('#D6F6FF',.05,cc=1,al=.45),14) for _ in range(22)]; [tali([(x,.4,-2.3),(x+.12*(-1)**i,.4,-1.8),(x-.10*(-1)**i,.4,-1.35),(x+.08,.4,-.95)],.075,mat(['#2FA898','#E8609A','#8E6BE8'][i%3],.5,malam=(['#2FA898','#E8609A','#8E6BE8'][i%3],.4)),[1.2,1,.8,.2]) for i,x in enumerate((-1.75,-1.45,-1.2,1.15,1.45,1.75))]
@simbol
def l_sakura():   # pohon sakura di atas pulau dengan gerbang bulan
    r=random.Random(12); tali([(-.10,.1,-1.45),(.12,.05,-.85),(-.12,0,-.30),(.05,0,.25)],.26,mat('#5A3A34',.8),[1.5,1.0,.85,.7]); 
    cb=[((.05,0,.2),(.55,-.1,.75),(1.10,-.2,1.05)),((.0,0,.1),(-.55,-.1,.55),(-1.15,-.1,.75)),((.05,0,.25),(.10,.1,.95),(-.15,0,1.45)),((-.05,0,-.1),(.45,-.3,.15),(1.05,-.4,.15)),((-.3,-.05,.35),(-.6,-.3,.95),(-.75,-.2,1.35))]; [tali(list(q),.11,mat('#5A3A34',.8),[1.1,.7,.35]) for q in cb]
    C=['#FF9EC0','#FFB9D0','#FFD3E2','#F77FA8','#FFE6EF']; 
    for q in cb:
        for _ in range(30): t=r.uniform(.45,1.05); p=[q[1][k]+(q[2][k]-q[1][k])*(t*2-1) if t>.5 else q[0][k]+(q[1][k]-q[0][k])*t*2 for k in range(3)]; bola((p[0]+r.gauss(0,.24),p[1]+r.gauss(0,.22),p[2]+r.gauss(.10,.20)),r.uniform(.10,.19),mat(C[r.randrange(5)],.8,malam=('#FF8FB8',.12)),10)
    grup((0,0,-1.55),(0,0,0),1.35); pulau('#8FBF7A','#7A5A6A'); GS.pop(); [bola((r.uniform(-1.9,1.9),r.uniform(-1,.6),r.uniform(-2.2,2.2)),(.055,.02,.036),mat(C[i%5],.7),8,(r.uniform(0,3),r.uniform(0,3),0)) for i in range(56)]; [ (grup((x,-.55,z),(0,0,0),.75),K.lampion_((0,0,0),.20,'#FFC46B'),tabung((0,0,.55),.008,.7,'#5A3A34',s=5,b=0),GS.pop()) for x,z in ((.95,-.35),(-.95,.05),(.35,.05))]
# ================= MYTHOS DAN BEYOND =================
@simbol
def m_naga():
    P=[(1.75,.5,-2.15),(.9,.1,-2.25),(-.35,-.1,-2.05),(-1.35,.1,-1.45),(-1.25,.45,-.65),(-.15,.5,-.35),(1.05,.3,-.10),(1.45,0,.65),(.95,-.25,1.25),(.10,-.35,1.12),(-.35,-.5,1.02)]; J=[.05,.30,.55,.78,.90,.98,1.0,1.0,.92,.80,.74]; M=mat('#D8362A',.32,cc=.5,m=.15,malam=('#8A0F0A',.35)); R0=.40; tali(P,R0,M,J,16)
    from mathutils import geometry as gm; V=[Vector(p) for p in P]; S=[]
    for i in range(len(V)-1):
        a,b,c,d=V[max(i-1,0)],V[i],V[i+1],V[min(i+2,len(V)-1)]
        for k in range(16): t=k/16; S.append((.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3),J[i]+(J[i+1]-J[i])*t))
    SK=[mat(c,.25,m=.55,cc=.4,malam=('#A81A10',.25)) for c in ('#F0523A','#E03E2A','#FF7A4A')]; EM=mat('#FFC84A',.22,m=1,malam=('#E09A1A',.45)); atas=Vector((0,-.25,1))
    for i in range(3,len(S)-2):
        p,q=S[i]; tg=(S[i+1][0]-S[i-1][0]).normalized(); sm=tg.cross(Vector((0,-1,0))); sm=(sm if sm.length>.1 else Vector((1,0,0))).normalized(); dp=sm.cross(tg).normalized(); dp=dp if dp.y<0 else -dp; r1=R0*q
        for k in range(-3,4):
            a=k*.42+(.21 if i%2 else 0); n=(dp*cos(a)+sm*sin(a)).normalized(); o=bola(tuple(p+n*r1*.985),(.075*q+.02,.075*q+.02,.022),SK[(i+k)%3],8); o.rotation_euler=(n.to_track_quat('Z','Y')).to_euler()
        if i%2==0: n=sm if sm.z>0 or abs(sm.z)<.2 and sm.x>0 else -sm; h=.30*q+.08; o=tabung(tuple(p+n*(r1+h*.35)),.085*q+.02,h,EM,.004,s=8,b=0); o.rotation_euler=(n+tg*-.55).to_track_quat('Z','Y').to_euler()
    # kepala
    grup((-.72,-.78,1.02),(.05,.18,-.55),1.12); H=mat('#E0402E',.3,cc=.5,m=.15,malam=('#8A0F0A',.3)); bola((.18,.12,.06),(.50,.44,.40),H,28); tali([(.0,0,.02),(-.36,0,-.06),(-.72,0,-.10)],.29,H,[1.15,.98,.80]); bola((-.86,0,-.06),(.17,.22,.17),H,20); [bola((-.90,s*.13,.05),(.085,.07,.07),mat('#FF7A4A',.3,cc=.5),14) for s in (-1,1)]; tali([(.15,0,-.30),(-.30,0,-.42),(-.66,0,-.40)],.17,mat('#F5B04A',.4),[1.2,1,.7]); [tabung((-.78+.15*k,s*.17,-.245),.028,.13,'#FFF8E8',.002,s=8,rot=(pi,0,0),b=0) for k in range(4) for s in (-1,1)]
    for s in (-1,1):
        bola((-.18,s*.27,.22),(.135,.075,.10),mat('#FFE9A0',.2,malam=('#FFC83A',4)),16); bola((-.215,s*.335,.22),(.035,.02,.085),'#2A0A08',10); tali([(-.40,s*.24,.24),(-.15,s*.33,.36),(.18,s*.36,.40)],.065,EM,[.5,1,.4]); tali([(.20,s*.20,.34),(.50,s*.34,.74),(.62,s*.42,1.18),(1.0,s*.46,1.52)],.085,EM,[1.4,1.05,.75,.15]); tali([(.56,s*.38,.92),(.88,s*.52,1.08),(1.05,s*.58,1.32)],.055,EM,[1,.7,.15]); tali([(-.80,s*.18,-.04),(-1.15,s*.55,.22),(-1.42,s*.70,-.10),(-1.80,s*.85,.12)],.030,EM,[1.6,1.2,.8,.2])
        [tali([(.35,s*.32,.18-.14*k),(.75+.05*k,s*(.50+.03*k),.34-.24*k),(1.22+.08*(k%2),s*(.52+.06*k),.24-.38*k)],.085,mat(['#FFB03A','#FF7A2A','#FFD86A'][k%3],.45,malam=(['#FF8A1A','#FF5A1A','#FFC04A'][k%3],.7)),[1.3,1,.08]) for k in range(6)]
    [tali([(-.45+.12*k,.05*(-1)**k,-.46),(-.55+.12*k,.08*(-1)**k,-.72),(-.48+.16*k,.05,-1.02+.05*k)],.05,mat('#FFD86A',.5,malam=('#FFB03A',.5)),[1.2,.9,.1]) for k in range(4)]; GS.pop()
    for x,y,z,d in ((1.05,-.35,.05,-1),(-1.05,-.05,-1.0,1)):   # cakar
        tali([(x,y,z),(x+.32*d,y-.32,z-.22),(x+.62*d,y-.42,z+.02)],.16,M,[1.2,.9,.7]); [tali([(x+.62*d,y-.42,z+.02),(x+(.80+.03*k)*d,y-.46+.10*(k-1.5),z+.16-.08*k),(x+(.92+.02*k)*d,y-.52+.12*(k-1.5),z-.02-.08*k)],.055,EM,[1,.9,.1]) for k in range(4)]
    bola((1.32,-.95,1.62),.34,mat('#FFF3C4',.1,cc=1,malam=('#FFD25A',2.6)),32); [tali([(1.32+cos(a)*.36,-.9,1.62+sin(a)*.36),(1.32+cos(a+.3)*.55,-.9,1.62+sin(a+.3)*.55+.05),(1.32+cos(a+.4)*.72,-.9,1.62+sin(a+.4)*.72+.14)],.05,mat('#FFA02A',.4,malam=('#FF8A1A',2.2)),[1.2,.9,.05]) for a in [k*2*pi/9 for k in range(9)]]; r=random.Random(6); [bola((r.uniform(-1.9,1.9),-1,r.uniform(-2.3,2.4)),r.uniform(.012,.04),mat('#FFC04A',.4,malam=('#FFA02A',6)),8) for _ in range(40)]
@simbol
def m_phoenix():
    C=['#B8181E','#E8371E','#FF6A1A','#FF9A22','#FFC83A','#FFE98A']; mm=lambda k,e=.5:mat(C[k],.38,cc=.25,malam=(C[k],e))
    def bulu(p,a,L,w,c,tip,y): 
        grup((p[0],y,p[1]),(0,a,0)); g=halus([(0,-.06),(w*.7,L*.25),(w,L*.62),(w*.55,L*.90),(0,L),(-w*.55,L*.90),(-w,L*.62),(-w*.7,L*.25)],5); pelat(g,mm(c),.012,.022); pelat([(x*.60,z*.55+L*.40) for x,z in g],mm(tip,.9),.008,.014,y=-.035); tali([(0,-.05,0),(0,-.055,L*.92)],.012,mm(5,1.2),[1,.3],3); GS.pop()
    for s in (-1,1):
        for q,(n,L0,w,y,a0,a1,c) in enumerate(((11,1.95,.150,.18,.16,1.72,0),(10,1.45,.135,.06,.22,1.62,1),(8,1.00,.120,-.06,.28,1.50,2),(6,.62,.10,-.17,.35,1.35,3))): 
            for i in range(n): t=i/(n-1); a=a0+(a1-a0)*t; L=L0*(1-.42*t)*(.92+.12*sin(t*pi)); bulu((s*(.16+.30*t*.6+.16*(1-t)),.62-.34*t),s*a,L,w,c,min(5,c+2),y-.004*i)
        tali([(s*.16,-.20,.46),(s*.34,-.24,.86),(s*.52,-.24,1.18)],.11,mm(3),[1.3,1.0,.3])
    for i,(x,L,a) in enumerate(((0,2.0,0),(-.16,1.85,.16),(.16,1.85,-.16),(-.30,1.6,.34),(.30,1.6,-.34),(-.42,1.25,.55),(.42,1.25,-.55))):
        P=[(x*.5,.05,-.45),(x*.5-sin(a)*L*.45-.10*(-1)**i*(i>0),.0,-.45-L*.42),(x*.5-sin(a)*L*.85+.08*(-1)**i*(i>0),-.05,-.45-L*.80),(x*.5-sin(a)*L*1.05,-.08,-.45-L*.98)]; tali(P,.085,mm(1+i%3),[1.1,1,.8,.5]); e=P[-1]; bola((e[0],e[1]-.02,e[2]),(.17,.05,.23),mm(4,.9),18,(0,-a,0)); bola((e[0],e[1]-.07,e[2]),(.10,.03,.14),mm(1),16,(0,-a,0)); bola((e[0],e[1]-.10,e[2]),(.05,.02,.07),mat('#FFF6D0',.3,malam=('#FFF0B0',4)),12); [tali([(P[0][0]+(P[2][0]-P[0][0])*t,.0,P[0][2]+(P[2][2]-P[0][2])*t),(P[0][0]+(P[2][0]-P[0][0])*t+q*.20,.0,P[0][2]+(P[2][2]-P[0][2])*t-.16)],.030,mm(3+(i%2),.8),[1,.1],3) for t in (.35,.5,.65,.8,.95) for q in (-1,1)]
    tali([(0,-.18,-.55),(0,-.26,-.10),(0,-.28,.35),(.02,-.30,.75),(.0,-.36,1.08)],.34,mm(2),[.55,1.15,1.10,.60,.52]); [bola((sin(a)*.30*(1-.35*k/7),-.42-.06*cos(a)-.02*(k%2),-.30+.13*k),(.085,.05,.10),mm(3+(k+j)%3,.6),12) for k in range(8) for j,a in enumerate((-.9,-.45,0,.45,.9))]; bola((0,-.40,1.22),(.23,.26,.23),mm(2),24); [bola((s*.13,-.60,1.27),(.050,.035,.055),mat('#2A0806',.15,cc=1),12) for s in (-1,1)]; [bola((s*.145,-.635,1.29),.016,mat('#FFFFFF',.2,malam=('#FFFFFF',5)),8) for s in (-1,1)]; tabung((0,-.72,1.16),.075,.30,mat('#FFC83A',.25,m=.8,malam=('#FFB03A',.4)),.004,s=14,rot=(pi/2+.45,0,0),b=0); [tali([(x*.3,-.38,1.42),(x*.7,-.34,1.72),(x*1.25,-.36,1.98-abs(x)*.4)],.045,mm(4,1.0),[1.2,.9,.25]) for x in (-.36,-.18,0,.18,.36)]; [bola((x*1.25,-.37,2.0-abs(x)*.4),.055,mat('#FFF0B0',.3,malam=('#FFE08A',4)),10) for x in (-.36,-.18,0,.18,.36)]
    r=random.Random(3); [bola((r.uniform(-1.9,1.9),r.uniform(-1,.5),r.uniform(-2.3,2.3)),r.uniform(.012,.045),mat('#FFC04A',.4,malam=('#FFA02A',6)),8) for _ in range(46)]
@simbol
def b_gerbang():   # gerbang waktu: cincin jam raksasa di atas tangga melayang
    E=mat('#F6D58A',.20,m=1,malam=('#E0A83A',.35)); E2=mat('#DCE4FF',.16,m=1,malam=('#9AB4FF',.45)); grup((0,.1,.35),(0,0,.0)); cincin((0,0,0),1.52,.10,E,(pi/2,0,0)); cincin((0,.02,0),1.24,.045,E2,(pi/2,0,0)); cincin((0,-.02,0),1.70,.030,E,(pi/2,0,0)); [kotak((sin(a)*1.38,-.03,cos(a)*1.38),(.045 if k%5 else .075,.05,.10 if k%5 else .20),E if k%5 else E2,.01,(0,a,0)) for k,a in enumerate([i*2*pi/60 for i in range(60)])]; [ (grup((sin(a)*1.61,-.05,cos(a)*1.61),(0,a,0)),bola((0,0,0),(.095,.06,.095),mat(c,.05,cc=1,malam=(c,1.4)),16),cincin((0,-.02,0),.11,.022,E,(pi/2,0,0)),GS.pop()) for a,c in zip([i*pi/6 for i in range(12)],['#FF8FB4','#FFB46A','#FFE27A','#9BF0B4','#6FE8E8','#6FB4FF','#8F8FFF','#C98AFF','#FF8FE0','#FF8FB4','#FFB46A','#9BF0E4'])]
    for R,m,n,x,z,sp in ((.46,E,14,-.98,-.98,.2),(.34,E2,11,1.12,-.86,0),(.30,E,10,1.05,1.05,.1)): grup((x,-.12,z),(0,sp,0)); cincin((0,0,0),R*.78,R*.13,m,(pi/2,0,0)); [kotak((sin(a)*R,0,cos(a)*R),(R*.26,.12,R*.24),m,.012,(0,a,0)) for a in [i*2*pi/n for i in range(n)]]; [kotak((0,0,0),(R*.12,.06,R*1.5),m,.01,(0,a,0)) for a in (0,pi/3,2*pi/3)]; bola((0,-.05,0),R*.18,mat('#FF8FB4',.05,cc=1,malam=('#FF6AA0',1.2)),14); GS.pop()
    a=.62; [pelat([(sin(a+d)*L,cos(a+d)*L),(sin(a+d+pi/2)*.055,cos(a+d+pi/2)*.055),(-sin(a+d)*.22,-cos(a+d)*.22),(sin(a+d-pi/2)*.055,cos(a+d-pi/2)*.055)],E2,.02,.012,y=-.22) for d,L in ((0,1.10),(-1.9,.78))]; bola((0,-.26,0),.11,E,18); GS.pop()
    for k in range(6): w=1.9-.20*k; kotak((0,-.95+.20*k,-2.12+.155*k),(w,.36,.13),mat('#E8E2FF',.35,cc=.5,malam=('#8F8FFF',.12)),.03); [bola((s*w*.47,-1.08+.20*k,-2.03+.155*k),.035,mat('#FFF3D0',.3,malam=('#FFD27A',7)),10) for s in (-1,1)]
    for s in (-1,1): tabung((s*1.12,.1,-1.05),.13,.75,mat('#E8E2FF',.35,cc=.5),s=18); [cincin((s*1.12,.1,z),.15,.035,E) for z in (-1.40,-.70)]
    r=random.Random(2); [bola((r.uniform(-1.95,1.95),r.uniform(-1,1),r.uniform(-2.3,2.4)),r.uniform(.010,.035),mat('#FFFFFF',.4,malam=(['#BFD4FF','#FFD6F0','#FFF0B0'][_%3],7)),8) for _ in range(70)]

# ================= BINGKAI DAN LATAR =================
import cv2
def romawi(n):
    o=''
    for v,q in ((50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n>=v: o+=q; n-=v
    return o
S2=2; WW,HH=W*S2,H*S2
yy,xx=np.mgrid[:H,:W].astype(np.float32); besar=lambda a:cv2.resize(a.astype(np.float32),(WW,HH),interpolation=cv2.INTER_CUBIC); C3=lambda h:np.array(rgb(h),np.float32)
def kabut(sd,sk=5,okt=5,ax=1):   # derau awan
    r=np.random.RandomState(sd); o=np.zeros((H,W),np.float32); a=1; t=0
    for k in range(okt): n=sk*2**k; o+=a*cv2.resize(r.rand(int(n*1.6)+2,max(2,int(n*ax)+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); t+=a; a*=.55
    return np.clip(o/t,0,1)
def campur3(t,*K):   # warna bertingkat
    t=np.clip(t,0,1)[...,None]*(len(K)-1); o=np.zeros((*t.shape[:2],3),np.float32); K=[C3(k) for k in K]
    for i in range(len(K)-1): u=np.clip(t-i,0,1); o=np.where((t>=i)&(t<=i+1),K[i]*(1-u)+K[i+1]*u,o)
    return o
hs=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def bintang(im,n,sd,c=(255,250,235),bt=560):
    r=np.random.RandomState(sd); g=np.zeros((H,W),np.float32)
    for _ in range(n): x,y,q=r.randint(8,W-8),r.randint(8,bt),r.rand(); cv2.circle(g,(x,y),1 if q<.86 else 2,float(.35+.65*q),-1,cv2.LINE_AA)
    g=g+cv2.GaussianBlur(g,(0,0),3)*1.6; return im+(np.array(c,np.float32)-im)*np.clip(g,0,1)[...,None]
def sinar(n,cx,cy,sd=0,lebar=.5): a=np.arctan2(yy-cy,xx-cx); return (np.sin(a*n+sd)*.5+.5)**(1/lebar)*np.exp(-np.hypot(xx-cx,yy-cy)/420)
def logam(m,P,tebal=5,sd=0):   # topeng 2x menjadi logam berkilau
    m8=(m>127).astype(np.uint8); d=cv2.distanceTransform(m8,cv2.DIST_L2,5); h=np.sqrt(np.clip(1-(1-np.clip(d/tebal,0,1))**2,0,1))*tebal; h=cv2.GaussianBlur(h,(0,0),1.1); gx,gy=cv2.Sobel(h,cv2.CV_32F,1,0),cv2.Sobel(h,cv2.CV_32F,0,1); n=np.sqrt(gx*gx+gy*gy+9); l=np.clip(.50+(-gx*.55-gy*.75)/n*.62,0,1); Y,X=np.mgrid[:m.shape[0],:m.shape[1]].astype(np.float32); l=np.clip(l+.13*np.sin((X*.9+Y*.6)/95+sd)+.06*np.sin((X-Y)/37+sd),0,1); return campur3h(l,P),cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)/255
def campur3h(t,K): t=t[...,None]*(len(K)-1); o=np.zeros((*t.shape[:2],3),np.float32); K=[C3(k) for k in K]; [o.__iadd__(np.where((t>=i)&((t<i+1)|(i==len(K)-2)),K[i]*(1-np.clip(t-i,0,1))+K[i+1]*np.clip(t-i,0,1),0)) for i in range(len(K)-1)]; return o
EMAS=['#4A2408','#A8641C','#E8B24A','#FFE9A8','#FFFBE6']; PERAK=['#2C3648','#6E7E98','#B4C2D6','#EEF4FB','#FFFFFF']; UNGU=['#2A1450','#6A3AB8','#B88CF0','#F0DCFF','#FFFFFF']; HITAM=['#120608','#3A1418','#8A3A20','#FFB84A','#FFF2C0']; PELANGI=None
def garis(m,P,w,tutup=False): cv2.polylines(m,[np.round(np.array(P)*16).astype(np.int32)],tutup,255,int(round(w)),cv2.LINE_AA,4)
def ulir(m,x,y,r,a0,put,w0,w1,n=60,k=.86,sx=1,sy=1):   # sulur melingkar yang menebal lalu mengecil
    P=[]
    for i in range(n+1): t=i/n; q=r*(1-k*t); a=a0+put*t*2*pi; P.append((x+sx*cos(a)*q,y+sy*sin(a)*q,w0+(w1-w0)*t))
    for a,b in zip(P,P[1:]): cv2.line(m,(int(a[0]*8),int(a[1]*8)),(int(b[0]*8),int(b[1]*8)),255,max(1,int(round(a[2]))),cv2.LINE_AA,3)
    cv2.circle(m,(int(P[-1][0]*8),int(P[-1][1]*8)),int(w1*1.6*8),255,-1,cv2.LINE_AA,3)
def helai(m,x,y,a,L,w): P=[(x+cos(a)*L*t-sin(a)*s*w*sin(pi*t**.8),y+sin(a)*L*t+cos(a)*s*w*sin(pi*t**.8)) for s in (1,-1) for t in ([i/12 for i in range(13)] if s>0 else [1-i/12 for i in range(13)])]; cv2.fillPoly(m,[np.round(np.array(P)*16).astype(np.int32)],255,cv2.LINE_AA,4)
def sudut(tk,uk=300):   # hiasan sudut kiri atas, dicerminkan ke tiga sudut lain
    m=np.zeros((uk,uk),np.uint8); o=34
    if tk>=3:
        for f in (0,1): q=np.zeros_like(m); ulir(q,o+92,o+30,34,pi*1.0,-.9 if tk<6 else -1.2,9,4); garis(q,[(o,o+4),(o+30,o),(o+60,o+2),(o+92,o-4)],8); helai(q,o+118,o+34,-.35,58,9); helai(q,o+112,o+48,.5,34,8); m=np.maximum(m,q if f==0 else q.T)
        helai(m,o+18,o+18,pi/4,74,15)
    if tk>=5:
        for f in (0,1): q=np.zeros_like(m); ulir(q,o+176,o+14,24,pi*.9,.95,7,3); garis(q,[(o+92,o-2),(o+130,o-8),(o+165,o-10)],7); helai(q,o+198,o+18,.10,52,7); helai(q,o+150,o+4,.9,30,6); m=np.maximum(m,q if f==0 else q.T)
    if tk>=6:
        for f in (0,1): q=np.zeros_like(m); helai(q,o+64,o+60,.28,70,8); helai(q,o+64,o+66,.52,60,7); ulir(q,o+66,o+66,22,-.6,.8,6,3); m=np.maximum(m,q if f==0 else q.T)
    return m
def bingkai_(tk):   # topeng logam seluruh bingkai
    m=np.zeros((HH,WW),np.uint8); kr=lambda i,w,r:cv2_rr(m,i,w,r); kr(12,10 if tk>=5 else 6,30)
    if tk>=4: kr(30,5,22)
    if tk>=3:
        P=[(x*S2,y*S2) for x,y in lengkung(52,60,W-52,H-134)] if tk<5 else [(x*S2,y*S2) for x,y in halus_jendela(tk)]; garis(m,P,12 if tk>=5 else 9,True)
        if tk>=4: P2=[(x*S2,y*S2) for x,y in (lengkung(40,40,W-40,H-122) if tk<5 else halus_jendela(tk,-11))]; garis(m,P2,4,True)
    c=sudut(tk); u=c.shape[0]; 
    for fx in (0,1):
        for fy in (0,1): q=c[:,::-1] if fx else c; q=q[::-1] if fy else q; X=WW-u if fx else 0; Y=HH-u if fy else 0; m[Y:Y+u,X:X+u]=np.maximum(m[Y:Y+u,X:X+u],q)
    return m
def cv2_rr(m,i,w,r): im=Image.fromarray(m); ImageDraw.Draw(im).rounded_rectangle((i,i,WW-1-i,HH-1-i),r*S2*.8,outline=255,width=w); m[:]=np.array(im)
def halus_jendela(tk,d=0):   # jendela besar berlekuk untuk tingkat tinggi
    x0,x1,y0,y1=46+d,W-46-d,58+d,H-132-d; P=[]; 
    for t in np.linspace(0,1,40): P.append((x0+(x1-x0)*t,y0+26*cos(2*pi*t)*(.5 if tk==5 else 1)-(18 if tk>5 else 0)*exp_(-((t-.5)/.12)**2)))
    for t in np.linspace(0,1,40): P.append((x1-9*sin(pi*t)**2*0,y0+13*(1 if tk==5 else 2)+(y1-y0-26)*t))
    for t in np.linspace(1,0,40): P.append((x0+(x1-x0)*t,y1-13*cos(2*pi*t)))
    for t in np.linspace(1,0,40): P.append((x0,y0+13*(1 if tk==5 else 2)+(y1-y0-26)*t))
    return P
exp_=math.exp
def latar(nm,tk,C,sd):
    q=np.hypot((xx-W/2)/300,(yy-H*.43)/400)
    if tk==1: t=yy/H; im=campur3(t*.85+.12*kabut(sd,3),C[2],C[1]); l=hs(1.0,.985,np.hypot(xx-W/2,yy-400)/232); im=im+(255-im)*l[...,None]*.34; l2=hs(1.0,.985,np.hypot(xx-W/2,yy-400)/262)*(1-l); im=im+(255-im)*l2[...,None]*.13; g=((xx.astype(int)%30==0)|(yy.astype(int)%30==0))*.05; return im*(1-g[...,None])
    if tk==3: kc,gr=Q.kaca(C,sd*7+3); im=cv2.cvtColor(cv2.xphoto.oilPainting(cv2.cvtColor(kc,cv2.COLOR_RGB2BGR),4,1),cv2.COLOR_BGR2RGB).astype(np.float32); im=im*(1.08-.6*np.clip(q,0,1.3)[...,None])+C3(C[2])*np.clip(.62-q,0,1)[...,None]*.7+C3('#FFF6DC')*sinar(16,W/2,H*.43,sd)[...,None]*.42; return im*(1-gr[...,None]*.6)+C3('#F6D58A')*gr[...,None]*.6*(1.1-.6*np.clip(q,0,1.2)[...,None])
    if tk==4: # malam ungu dengan bulan besar dan tirai cahaya
        t=yy/H; im=campur3(t+.10*(kabut(sd,3)-.5),C[0],C[1],C[2]); n=kabut(sd+9,4,5,2.2); tr=np.exp(-((yy-250-90*np.sin(xx/110+sd)-140*(n-.5))/95)**2); im=im+(C3(C[2])-im)*tr[...,None]*.40; im=bintang(im,150,sd); d=np.hypot(xx-W/2,yy-372); im=im+(C3('#FFE9BC')*(.86+.20*kabut(sd+3,6))[...,None]-im)*(hs(214,208,d)*.95)[...,None]; return im+C3('#FFE2B0')*np.exp(-np.clip(d-208,0,999)/90)[...,None]*.38*(d>=208)[...,None]
    if nm=='l_aurora': 
        im=campur3(yy/H,'#04142E','#0A3358','#1C6A86','#8FDCE0'); im=bintang(im,260,sd)
        for k,(c,y0,a) in enumerate((('#3CF0B4',250,.85),('#5FB4FF',330,.6),('#C47AFF',190,.65),('#8CFFE0',430,.45))): n=kabut(sd+k,3,4,3); y=y0+70*np.sin(xx/85+k*1.7)+110*(n-.5); r=np.where(yy<y,np.exp(-(y-yy)/170),np.exp(-(yy-y)/20)); g=.55+.45*np.sin(xx/7+14*n+k); im=im+(C3(c)-im)*(r*g*a)[...,None]
        for k,(c,y0,A) in enumerate((('#1E5A80',620,60),('#2E7E9C',690,44),('#BDEFF4',770,24))): r=np.random.RandomState(sd+k); y=y0-A*np.abs(np.sin(xx/(70-14*k)+k*2))-A*.6*np.abs(np.sin(xx/(27-4*k)+k)); im=np.where((yy>y)[...,None],C3(c)*(1-.35*((yy-y)/300).clip(0,1))[...,None]+30*np.clip(1-(yy-y)/26,0,1)[...,None],im)
        return im
    if nm=='l_paus':
        im=campur3(yy/H,'#0E7FB8','#0A4C94','#0A2768','#060F3A'); a=np.arctan2(yy+160,xx-W*.42); n=kabut(sd,4); 
        for k in range(5): im=im+C3('#A8F0FF')*(np.exp(-((a-1.05-.26*k-.05*np.sin(k*3))/.055)**2)*np.exp(-yy/520)*.50)[...,None]
        im=im+C3('#6A5AFF')*(hs(.45,.8,kabut(sd+4,3))*.35*(yy/H))[...,None]; im=im+C3('#5FE0F0')*(hs(.62,.9,kabut(sd+7,9))*.22)[...,None]; im=bintang(im,130,sd,(190,240,255),900)
        for k,(c,y0,A) in enumerate((('#0A2A6A',740,46),('#081C50',800,34))): y=y0-A*np.abs(np.sin(xx/62+k*2))-A*.5*np.abs(np.sin(xx/23+k)); im=np.where((yy>y)[...,None],C3(c),im)
        return im
    if nm=='l_sakura':
        im=campur3(yy/H,'#3A1A5E','#A8427E','#F28A9A','#FFD6B8'); im=bintang(im,90,sd,bt=300); d=np.hypot(xx-W*.5,yy-330); im=im+(C3('#FFEBC8')*(.88+.18*kabut(sd,6))[...,None]-im)*(hs(190,184,d)*.96)[...,None]; im=im+C3('#FFC8B0')*(np.exp(-np.clip(d-184,0,999)/120)*.42*(d>=184))[...,None]
        for k,(c,y0,A) in enumerate((('#B8608E',610,90),('#8E4A80',690,70),('#6A3A70',770,44))): y=y0-A*np.exp(-((xx-150-160*k)/120)**2)-A*.7*np.exp(-((xx-470+70*k)/100)**2)-8*np.sin(xx/19+k); im=np.where((yy>y)[...,None],C3(c)*(1-.25*((yy-y)/220).clip(0,1))[...,None]+C3('#FFB8C0')*np.clip(1-(yy-y)/60,0,1)[...,None]*.22,im)
        b=hs(.56,.74,kabut(sd+5,4,5,.5))*np.exp(-((yy-560)/90)**2); return im+(C3('#FFE6E0')-im)*b[...,None]*.6
    if nm=='m_naga': n=kabut(sd,3,6); w=kabut(sd+2,5,5); t=np.clip(1-np.hypot((xx-430)/330,(yy-215)/460),0,1); im=campur3(t*.9+.42*(n-.42),'#160308','#4A0A14','#A81E1A','#F2701E','#FFD36A'); im=im*(1-.55*hs(.50,.72,w)*(1-t))[...,None]+C3('#FFE6A0')*(sinar(22,430,215,1,.35)*.9)[...,None]; return bintang(im,70,sd,(255,214,140),900)
    if nm=='m_phoenix': n=kabut(sd,3,6,.8); d=np.hypot((xx-W/2)/250,(yy-380)/360); im=campur3(np.clip(1.02-d,0,1)*.95+.38*(n-.45),'#12041E','#46104A','#B0264E','#FF6A2A','#FFC65A'); im=im+C3('#FFE9B0')*(sinar(26,W/2,390,.4,.3)*.75)[...,None]; return bintang(im,90,sd,(255,220,160),900)
    # beyond: galaksi
    n=kabut(sd,3,6); n2=kabut(sd+3,4,6); a=np.arctan2(yy-400,(xx-W/2)*1.0); r=np.hypot(xx-W/2,(yy-400)*1.0); ln=np.cos(2*a-np.log(r+12)*3.4+2*n); im=campur3(np.clip(.10+.62*np.exp(-r/210)+.30*(ln*.5+.5)*np.exp(-r/300)+.42*(n-.5),0,1),*(('#050312','#1A1050','#5A2AA8','#E05AC0','#FFE2C8') if nm=='b_semesta' else ('#040816','#0C1E5A','#1E5AB8','#5FD0E8','#FFF3D0'))); im=im+C3('#4FE0FF' if nm=='b_semesta' else '#B07AFF')*(hs(.55,.85,n2)*.42)[...,None]; return bintang(bintang(im,520,sd,bt=940),60,sd+1,(255,230,250),940)
TK={1:'C',2:'R',3:'SR',4:'E',5:'L',6:'M',7:'B'}
PIP={1:'#DCE4EC',2:'#8FC4FF',3:'#6FF0D0',4:'#D0A0FF',5:'#FFD25A',6:'#FF7A5A',7:'#FFB8F4'}
def pelangi(l): h=(xx2*.0011+yy2*.0008+l*.35)%1; c=np.stack([.5+.5*np.cos(2*pi*(h+k)) for k in (0,.33,.67)],-1).astype(np.float32); return np.clip((c*.42+.58)*(.45+.75*l[...,None])*255,0,255)
yy2,xx2=np.mgrid[:HH,:WW].astype(np.float32)
def rakit2(i,nm,nama,rasa,C,tk):
    S=Image.open(f'{T2}/k-{nm}.png').convert('RGBA'); a=np.array(S); al=a[...,3:].astype(np.float32)/255; warna=(a[...,:3]*al+C3(C[1])*(1-al)).astype(np.uint8); lk=cv2.cvtColor(cv2.xphoto.oilPainting(cv2.cvtColor(warna,cv2.COLOR_RGB2BGR),3 if tk>=4 else 4,1),cv2.COLOR_BGR2RGB); k0=.45 if tk>=4 else .68; lk=np.clip((lk*k0+warna*(1-k0)-128)*1.10+134,0,255); S=Image.fromarray(np.dstack([lk.astype(np.uint8),cv2.GaussianBlur(a[...,3],(0,0),.6)]),'RGBA')
    bg=latar(nm,tk,C,i+3); q=np.hypot((xx-W/2)/330,(yy-H*.45)/520); bg=bg*(1.04-.34*np.clip(q-.35,0,1)[...,None]) if tk>1 else bg; bg=np.clip(bg,0,255); BG=besar(bg)
    luar=np.zeros((HH,WW,3),np.float32)+(C3('#0C0910') if tk<6 else C3('#14060A') if tk==6 else C3('#080618')); luar+=C3(C[1])*np.clip(1-np.hypot((xx2/S2-W/2)/430,(yy2/S2-H*.45)/660),0,1)[...,None]*.34
    m=np.zeros((HH,WW),np.uint8); P=[(x*S2,y*S2) for x,y in (lengkung(52,60,W-52,H-134) if tk in(3,4) else halus_jendela(tk) if tk>=5 else [(34,34),(W-34,34),(W-34,H-134),(34,H-134)])]; cv2.fillPoly(m,[np.round(np.array(P)*16).astype(np.int32)],255,cv2.LINE_AA,4); mf=m.astype(np.float32)[...,None]/255
    if tk==1: luar[:]=C3(C[1])*.55+C3('#FFFFFF')*.34
    if tk>=4: # lis berwarna dengan pola halus di antara dua garis logam
        pola=(np.sin((xx2+yy2)/9)*np.sin((xx2-yy2)/9)); luar=luar*.55+C3(C[1])*(.42+.13*pola)[...,None]
    o=luar*(1-mf)+BG*mf; dalam=cv2.GaussianBlur(255-m,(0,0),14).astype(np.float32)/255; o*=1-(dalam*(m/255))[...,None]*.75*(tk>1)
    d=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); f=lambda u,n:ImageFont.truetype(Q.huruf(n),u*S2)
    g=bingkai_(tk) if tk>1 else np.zeros((HH,WW),np.uint8)
    if tk==1: cv2_rr(g,14,7,28); cv2.rectangle(g,(34*S2,34*S2),((W-34)*S2,(H-134)*S2),255,6,cv2.LINE_AA)
    # papan nama dan wajik angka ikut menjadi logam
    y0,y1=(H-116)*S2,(H-42)*S2; x0,x1=70*S2,(W-70)*S2; pn=[(x0,y0),(x1,y0),(x1+24*S2,(y0+y1)//2),(x1,y1),(x0,y1),(x0-24*S2,(y0+y1)//2)] if tk>1 else [(x0-24*S2,y0),(x1+24*S2,y0),(x1+24*S2,y1),(x0-24*S2,y1)]; u=(31 if tk<5 else 35)*S2; cx,cy=WW//2,46*S2; wj=[(cx,cy-u),(cx+u,cy),(cx,cy+u),(cx-u,cy)]; isi=np.array(d).astype(np.float32); pm=np.zeros((HH,WW),np.uint8); [cv2.fillPoly(pm,[np.array(p,np.int32)],255,cv2.LINE_AA) for p in (pn,wj)]
    dk=(C3(C[0])*.9+10) if tk>1 else C3('#FFFDF6'); isi=isi*(1-pm[...,None]/255)+(dk*(1.15-.35*((yy2-y0)/(y1-y0)).clip(0,1))[...,None] if tk>1 else dk)*(pm[...,None]/255); g[pm>0]=0; [garis(g,p,(8 if tk>=5 else 6) if tk>1 else 5,True) for p in (pn,wj)]
    if tk>=5: [cv2.fillPoly(g,[np.array([(X,(y0+y1)//2-20),(X+14,(y0+y1)//2),(X,(y0+y1)//2+20),(X-14,(y0+y1)//2)],np.int32)],255,cv2.LINE_AA) for X in (x0+16,x1-16)]
    bay=cv2.GaussianBlur(np.roll(g,(6,5),(0,1)),(0,0),5).astype(np.float32)/255; isi*=1-bay[...,None]*.55*(tk>1)
    PL={1:PERAK,2:EMAS,3:PERAK if False else EMAS,4:EMAS,5:EMAS,6:HITAM}.get(tk); lg,ga=logam(g,PL or PERAK,5 if tk<5 else 7,i)
    if tk==3: lg2,_=logam(g,PERAK,5,i); w3=hs(.35,.65,(np.sin((xx2+yy2)/210)*.5+.5)); lg=lg*(1-w3[...,None]*.85)+lg2*w3[...,None]*.85
    if tk==7: lum=lg.mean(-1)/255; lg=pelangi(lum)
    if tk==6: lum=lg.mean(-1); lg=lg*.55+campur3h(np.clip(lum/255,0,1),EMAS)*.60
    isi=isi*(1-ga[...,None])+lg*ga[...,None]; d=Image.fromarray(np.clip(isi,0,255).astype(np.uint8)); D=ImageDraw.Draw(d); wt=(255,246,226) if tk>1 else (38,48,62); w2={1:(96,112,130),2:(240,206,134),3:(178,240,226),4:(222,192,255),5:(255,220,130),6:(255,186,120),7:(255,206,244)}[tk]
    D.text((cx,cy),romawi(i+1),font=f({1:20,2:19,3:18,4:16}.get(len(romawi(i+1)),14 if len(romawi(i+1))<6 else 12),'angka'),fill=w2,anchor='mm'); u=46 if len(nama)<=17 else 26; 0 and D.text((cx,(y0+y1)//2-11*S2),nama,font=f(31 if len(nama)<=17 else 26,'tebal'),fill=wt,anchor='mm'); 0 and D.text((cx,(y0+y1)//2+18*S2),rasa,font=f(17,'sedang'),fill=w2,anchor='mm')
    for k in range(tk): X=cx+(k-(tk-1)/2)*17*S2; Y=y0; r=7.5*S2; D.polygon([(X,Y-r),(X+r*.72,Y),(X,Y+r),(X-r*.72,Y)],fill=rgb(PIP[tk]),outline=(30,18,24)); D.polygon([(X,Y-r),(X-r*.72,Y),(X,Y)],fill=tuple(min(255,int(v*.5+128)) for v in rgb(PIP[tk])))
    # benda: tingkat tinggi keluar dari bingkainya
    sk={1:.86,2:1.0,3:1.0,4:1.04,5:1.06,6:1.10,7:1.06}[tk]; sw,sh=int(566*S2*sk),int(566*720/540*S2*sk); s2=S.resize((sw,sh),Image.LANCZOS); lp=Image.new('RGBA',(WW,HH),(0,0,0,0)); pos=((WW-sw)//2,int(HH*(.418 if tk==1 else .432)-sh/2)); by=Image.new('RGBA',(WW,HH),(6,3,12,0)); t=Image.new('L',(WW,HH),0); t.paste(s2.getchannel('A'),(pos[0]+8*S2,pos[1]+15*S2)); t=t.filter(ImageFilter.GaussianBlur(15*S2)).point(lambda v:int(v*(.30 if tk==1 else .52))); by.putalpha(t); lp.alpha_composite(by); q=Image.new('RGBA',(WW,HH),(0,0,0,0)); q.paste(s2,pos); lp.alpha_composite(q)
    A=np.array(lp); bt=np.ones((HH,WW),np.float32)
    if tk<=3: bt=mf[...,0] if tk==1 else np.ones_like(bt)
    bt=bt*np.clip((y0-10*S2-yy2)/(16*S2),0,1); A[...,3]=(A[...,3]*bt).astype(np.uint8); lp=Image.fromarray(A,'RGBA')
    mk=Image.new('L',(WW,HH),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,WW-1,HH-1),64,fill=255); mk=mk.resize((W,H),Image.LANCZOS)
    def simpan(im,n,ql): im=im.resize((W,H),Image.LANCZOS).convert('RGBA'); x=np.array(im); x[...,3]=np.minimum(x[...,3],np.array(mk)); Image.fromarray(x).save(f'{KE}/{n}.webp',quality=ql,method=6,alpha_quality=92)
    if tk>=4: simpan(d,nm+'-l',84); simpan(lp,nm+'-s',86)
    p=d.convert('RGBA'); p.alpha_composite(lp); simpan(p,nm,84)
C2=[  # id, nama, rasa, warna, tingkat. Urutannya melanjutkan 21 kartu pertama dan tidak boleh diubah, karena yang tersimpan adalah nomornya.
 ('pensil','Pensil','Mulai',('#3A4A6A','#A8C0E0','#EAF2FC'),1),('batu','Batu Susun','Seimbang',('#34504A','#A8C8BC','#EEF6F0'),1),('roti','Roti Hangat','Cukup',('#6A4420','#E8C48E','#FFF4DE'),1),('payung','Payung','Siap',('#2E4A66','#94B8D6','#E4F0FA'),1),('sepatu','Sepatu','Melangkah',('#5A4A20','#E6D08A','#FFF8DC'),1),('perahu','Perahu Kertas','Percaya',('#1E5A78','#9AD4EA','#E8F8FE'),1),('lilin','Lilin','Fokus',('#4A2E50','#C4A0CC','#F8EAF6'),1),('buku','Buku','Belajar',('#4A3A2A','#D8BE9A','#FBF2E2'),1),('daun','Daun Gugur','Lepas',('#4A5A2A','#C6D09A','#F6F8E4'),1),('gelas','Segelas Air','Segar',('#1E5A6A','#A0DCE4','#EAFBFC'),1),('benang','Benang','Tekun',('#6A2E44','#EEB4C4','#FFF0F4'),1),('kursi','Kursi','Jeda',('#3A5A5A','#AED0C8','#F0FAF6'),1),('kancing','Kancing','Rapi',('#54447A','#C4B8E4','#F4F0FE'),1),('gembor','Gembor','Rawat',('#5A5A2A','#DCD49A','#FCFAE4'),1),('telur','Telur','Proses',('#3E4E70','#B4C4E4','#F0F4FE'),1),('kaktus','Kaktus','Tahan',('#6A4A2A','#EEC49A','#FFF4E6'),1),
 ('e_jamur','Rumah Jamur','Nyaman',('#120A30','#4A2A9A','#D88AD8'),4),('e_kastil','Kastil Batu','Kokoh',('#0C1038','#3A3AA8','#B09AF0'),4),('e_kapal','Rumah Kapal','Petualang',('#081C3E','#2A5AA8','#8FC8F0'),4),('e_teko','Rumah Teko','Hangat',('#2A0C36','#7A2E8E','#F0A8C8'),4),('e_kecapi','Kidung Kecapi','Lagu',('#1C0A2E','#6A2A8A','#F0B890'),4),('e_obor','Tarian Obor','Lagu',('#200A20','#7A244E','#F4A06A'),4),
 ('l_aurora','Rusa Aurora','Tema',('#04142E','#1C5A7A','#8CF0D8'),5),('l_paus','Paus Bintang','Tema',('#060F3A','#1A4A9E','#8FE0FF'),5),('l_sakura','Taman Sakura','Tema',('#2E1240','#A8427E','#FFC8D0'),5),
 ('m_naga','Naga Fajar','Mythos',('#1C0408','#8A1A1A','#FFB04A'),6),('m_phoenix','Phoenix','Mythos',('#18061E','#8A1E4A','#FFA04A'),6),('b_semesta','Gifargo Semesta','Beyond',('#0A0624','#4A2AA8','#FFB8F0'),7),('b_gerbang','Gerbang Waktu','Beyond',('#040A20','#2A4AB0','#B8E8FF'),7)]
SR=['jangkar','benih','ombak','mahkota','kristal','layang','kupu','bulan','api']
if __name__=='__main__':
    import time; apa=_a2[1]
    for i,(nm,n,r,C) in enumerate(KARTU):
        if apa not in('semua','lama') and nm not in apa.split(','): continue
        if nm in SR: rakit2(i,nm,n,r,C,3)
        else:
            rakit(i,nm,n,r,C); im=Image.open(f'{KE}/{nm}.webp').convert('RGBA'); D=ImageDraw.Draw(im)
            for k in range(2): X=W/2+(k-.5)*17; Y=H-118; q=7.5; D.polygon([(X,Y-q),(X+q*.72,Y),(X,Y+q),(X-q*.72,Y)],fill=rgb(PIP[2]),outline=(30,18,24))
            im.save(f'{KE}/{nm}.webp',quality=86,method=6)
        print(nm,flush=True)
    for i,(nm,n,r,C,tk) in enumerate(C2):
        if apa not in('semua','baru') and nm not in apa.split(','): continue
        t=time.time()
        if nm=='b_semesta' and apa=='baru': continue
        if not os.environ.get('RAKIT') and nm!='b_semesta': render(nm,C)
        rakit2(i+21,nm,n,r,C,tk); print(nm,round(time.time()-t),flush=True)
    # lembar kecil 10 x 5 untuk koleksi, supaya 50 kartu cukup satu gambar
    N=[k[0] for k in KARTU]+[k[0] for k in C2]; q=Image.new('RGBA',(2000,1600))
    if all(os.path.exists(f'{KE}/{n}.webp') for n in N): [q.paste(Image.open(f'{KE}/{n}.webp').convert('RGBA').resize((194,310),Image.LANCZOS),(i%10*200+3,i//10*320+5)) for i,n in enumerate(N)]; q.save(f'{KE}/kecil.webp',quality=82,method=6,alpha_quality=88); print('lembar kecil',os.path.getsize(f'{KE}/kecil.webp')//1024)
