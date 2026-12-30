# Membuat 21 kartu harian: simbolnya dipahat dan dirender di Blender, disapu jadi lukisan, lalu dipasang di jendela kaca patri.
# Pakai: python3 alat/kartu.py semua|nama,nama [sampel]   (butuh: pip install bpy opencv-contrib-python scipy)
import sys, os, math, random, json
_a=sys.argv[:]; sys.argv=['kota','data']; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kota as K, bpy, numpy as np, cv2
from kota import kotak, tabung, bola, cincin, jaring, mat, GS, BR, lin
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.argv=_a; pi=math.pi; sin,cos=math.sin,math.cos; A=K.A; KE=A+'/img/kartu'; os.makedirs(KE,exist_ok=True); SM=int(sys.argv[2]) if len(sys.argv)>2 else 64
W,H=600,960; FN=A+'/font/archivo.woff2'; _H={}
G=lambda c='#F2C04A',r=.28: mat(c,r,m=1,malam=('#E0941C',.22))
def tali(P,r,m,jari=None,n=10):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.resolution_u=n; c.bevel_depth=r; c.bevel_resolution=5; c.use_fill_caps=True; s=c.splines.new('BEZIER'); s.bezier_points.add(len(P)-1)
    for i,q in enumerate(P): b=s.bezier_points[i]; b.co=q; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=jari[i] if jari else 1
    o=bpy.data.objects.new('t',c); K.sc.collection.objects.link(o); bpy.context.view_layer.update(); return K.taruh(K.tambah(o,m))
def pelat(g,m,t=.12,b=.03,y=0,rot=(pi/2,0,0)):
    c=bpy.data.curves.new('p','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=t; c.bevel_depth=b; c.bevel_resolution=3
    for L in (g if hasattr(g[0][0],'__len__') else [g]):
        s=c.splines.new('POLY'); s.points.add(len(L)-1); s.use_cyclic_u=True
        for i,(x,z) in enumerate(L): s.points[i].co=(x,z,0,1)
    o=bpy.data.objects.new('p',c); K.sc.collection.objects.link(o); o.location=(0,y,0); o.rotation_euler=rot; bpy.context.view_layer.update(); return K.taruh(K.tambah(o,m))
def halus(p,k=6,tutup=True):
    n=len(p); o=[]
    for i in range(n if tutup else n-1):
        a,b,c,d=[p[(i+j)%n] if tutup else p[min(max(i+j,0),n-1)] for j in (-1,0,1,2)]
        for t in range(k): t/=k; o.append(tuple(.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t**3) for q in (0,1)))
    return o+([] if tutup else [p[-1]])
def grup(l=(0,0,0),r=(0,0,0),s=1): GS.append(GS[-1]@Matrix.Translation(l)@Matrix.Rotation(r[2],4,'Z')@Matrix.Rotation(r[1],4,'Y')@Matrix.Rotation(r[0],4,'X')@Matrix.Scale(s,4))
def awan(x,y,z,s,c='#FFFFFF',sd=1): r=random.Random(sd); [bola((x+(i-2)*.30*s,y+r.uniform(-.1,.1)*s,z+r.uniform(0,.16)*s*(2-abs(i-2))),s*(.30-.05*abs(i-2)),mat(c,.95),18) for i in range(5)]
SM_={}
def simbol(f): SM_[f.__name__]=f; return f
@simbol
def fajar():
    bola((0,.6,.30),(1.02,.3,1.02),mat('#FFB03A',.5,e=0,malam=('#FF9A2A',.9)),40); [kotak((sin(a)*(1.62 if i%2 else 1.78),.6,.30+cos(a)*(1.62 if i%2 else 1.78)),(.07 if i%2 else .11,.08,.42 if i%2 else .78),mat('#FFD36A',.4,malam=('#FFC04A',.7)),.03,(0,a,0)) for i,a in enumerate([k*pi/12 for k in range(-6,7)])]
    for x,h,w,y,c in ((-1.0,1.05,1.1,.1,'#7A3E6E'),(.95,1.25,1.2,.0,'#8E4A72'),(0,.85,1.3,-.35,'#5A2E5E')): jaring([(x-w,y-.4,-1.5),(x+w,y-.4,-1.5),(x+w*.7,y+.5,-1.5),(x-w*.7,y+.5,-1.5),(x+.05,y,-1.5+h+.65)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],mat(c,.8),.04); jaring([(x-w*.17+.04,y-.09,-1.5+(h+.65)*.80),(x+w*.17+.04,y-.09,-1.5+(h+.65)*.80),(x+.05,y-.01,-1.5+(h+.65)*1.015),(x+.04,y-.16,-1.5+(h+.65)*.70)],[(0,3,2),(3,1,2)],mat('#FFE9D0',.8))
    [awan(x,-.8,z,s,'#FFD9C4',k) for k,(x,z,s) in enumerate(((-1.0,-1.45,1.1),(.7,-1.55,1.3),(-.1,-1.85,1.4)))]
@simbol
def lentera():
    M=mat('#5A3420',.4,m=.7); grup((0,0,0),(0,0,.35)); [kotak((x*.62,y*.62,.0),(.11,.11,1.75),M,.03) for x in (-1,1) for y in (-1,1)]; [kotak((0,0,z),(1.56,1.56,.16),M,.04) for z in (-.92,.92)]; kotak((0,0,-1.10),(1.20,1.20,.20),M,.04); jaring([(-.80,-.80,1.0),(.80,-.80,1.0),(.80,.80,1.0),(-.80,.80,1.0),(-.22,-.22,1.62),(.22,-.22,1.62),(.22,.22,1.62),(-.22,.22,1.62)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],M,.03); kotak((0,0,1.70),(.52,.52,.14),M,.03); cincin((0,0,2.05),.30,.055,M,(pi/2,0,0)); [kotak((s*.62*(a==0),s*.62*(a==1),0),(.03 if a==0 else 1.14,1.14 if a==0 else .03,1.66),mat('#FFE2A0',.1,al=.25,cc=1),0) for a in (0,1) for s in (-1,1)]
    tabung((0,0,-.62),.20,.52,'#FFF3DC',s=20); bola((0,0,-.12),(.17,.17,.34),mat('#FFB03A',.4,malam=('#FF9A2A',5)),20); bola((0,-.05,-.18),(.09,.09,.20),mat('#FFF3C4',.4,malam=('#FFF0B0',7)),16); GS.pop()
    r=random.Random(2); [bola((r.uniform(-1.7,1.7),r.uniform(-1,1),r.uniform(-1.8,2)),r.uniform(.02,.05),mat('#FFD27A',.4,malam=('#FFC04A',5)),10) for _ in range(22)]
@simbol
def jangkar():
    M=mat('#8FA6BE',.32,m=.9); grup((0,0,0),(0,.16,.25)); tabung((0,0,.15),.15,2.5,M,.12,s=20); cincin((0,0,1.68),.30,.085,M,(pi/2,0,0)); kotak((0,0,1.08),(1.35,.20,.18),M,.06); [bola((s*.70,0,1.08),.14,M,16) for s in (-1,1)]; tali([(-1.18,0,-.35),(-.86,0,-.95),(0,0,-1.32),(.86,0,-.95),(1.18,0,-.35)],.145,M,[.55,1,1.25,1,.55]); [pelat([(s*1.18-.02,.10),(s*1.50,-.42),(s*.82,-.34)],M,.09,.03) for s in (-1,1)]; GS.pop()
    tali([(-.35,-.3,1.95),(.55,-.35,1.55),(.35,.35,.95),(-.45,.25,.45),(-.30,-.35,.10),(.55,-.30,-.30),(.40,.35,-.75),(-.55,.15,-1.05),(-1.25,-.35,-1.55)],.085,mat('#E3B98C',.9)); [bola((x,-.4,z),r,mat('#D6F6FF',.05,cc=1,al=.45),18) for x,z,r in ((-1.2,1.0,.14),(-1.4,.4,.08),(1.4,.6,.11),(1.15,1.6,.07),(1.5,-1.0,.13))]; [tali([(x,.4,-2.1),(x+.18,.3,-1.5),(x-.12,.35,-.9),(x+.12,.4,-.3-.3*(k%2))],.08,mat(['#2F8F7A','#3FA98A'][k%2],.7),[1,1,.7,.1]) for k,x in enumerate((-1.5,-1.2,1.15,1.5,.9))]
@simbol
def kompas():
    grup((0,0,0),(-.18,0,-.22)); tabung((0,0,0),1.42,.34,G(),s=64,rot=(pi/2,0,0),b=.06); cincin((0,-.17,0),1.34,.09,G(),(pi/2,0,0)); tabung((0,-.15,0),1.22,.10,'#FFF3DC',s=64,rot=(pi/2,0,0),b=0); cincin((0,-.205,0),.92,.018,'#B9654A',(pi/2,0,0)); [kotak((sin(a)*1.08,-.21,cos(a)*1.08),(.035 if i%4 else .07,.02,.16 if i%4 else .24),'#5A2E24',0,(0,a,0)) for i,a in enumerate([k*pi/12 for k in range(24)])]
    pelat([(sin(k*pi/4)*(.86 if k%2==0 else .18),cos(k*pi/4)*(.86 if k%2==0 else .18)) for k in range(8)],mat('#E9C08A',.6),.01,.012,y=-.225); a=.5; [pelat([(sin(a+d)*1.0,cos(a+d)*1.0),(sin(a+d+pi/2)*.14,cos(a+d+pi/2)*.14),(sin(a+d-pi/2)*.14,cos(a+d-pi/2)*.14)],mat(c,.3,cc=.6),.03,.02,y=-.32) for d,c in ((0,'#D9403A'),(pi,'#3C4F8A'))]; bola((0,-.36,0),.12,G(),20); tabung((0,0,1.60),.14,.26,G(),s=20); cincin((0,0,1.92),.24,.06,G(),(pi/2,0,0)); GS.pop(); tali([(0,0,2.05),(.5,.1,2.2),(1.2,0,1.7),(1.55,-.2,.9),(1.45,-.2,-.6),(1.0,-.4,-1.7),(.1,-.5,-1.95)],.045,G())
@simbol
def benih():
    jaring([(0,0,0)]*3,[],'#FFFFFF') if False else None; r=random.Random(3); [bola((x,-.05+.12*(k%3),-1.62+.34*(1-(x/1.5)**2)+r.uniform(-.05,.05)),(r.uniform(.24,.36),.34,r.uniform(.18,.26)),mat(['#6E4630','#7E5238','#5E3A28'][k%3],.95),18) for k,x in enumerate([-1.4+.14*i for i in range(21)])]; tabung((0,.1,-1.78),1.55,.26,'#4A2E20',1.40,s=48); [bola((r.uniform(-1.2,1.2),-.55,-1.55+r.uniform(-.1,.12)),r.uniform(.04,.09),mat('#A8764E',.95),12) for _ in range(12)]; [tali([(x,-.45,-1.45),(x+d,-.5,-1.1),(x+2.2*d,-.5,-.85)],.035,mat('#6FBE52',.6),[1,.8,.2]) for x,d in ((-1.0,-.08),(-.85,.05),(.95,.07),(1.1,-.05))]; tali([(0,0,-1.2),(.10,-.05,-.5),(-.06,-.08,.2),(.02,-.05,.75)],.095,mat('#8CC860',.5,cc=.3),[1.3,1,.9,.75])
    def daun(x,z,a,s,c): grup((x,-.06,z),(0,a,0),s); g=halus([(0,0),(.34,.22),(.46,.66),(.28,1.12),(0,1.42),(-.28,1.12),(-.46,.66),(-.34,.22)],6); pelat(g,mat(c,.45,cc=.4),.02,.045); tali([(0,-.08,.05),(0,-.09,1.25)],.022,mat('#D6F0A0',.6),[1,.3]); GS.pop()
    daun(.02,.62,.85,1.12,'#6FBE52'); daun(.0,.62,-.95,1.0,'#86CF62'); daun(.02,.72,.05,.72,'#A5DE7A'); [bola((x,-.5,z),(.055,.05,.07),mat('#D6F6FF',.05,cc=1,al=.7),14) for x,z in ((.75,1.15),(-.62,1.0),(.98,.86),(-1.3,-.2),(1.35,.1))]; [kotak((sin(a)*2.0,.8,1.0+cos(a)*2.0),(.05,.03,.5),mat('#FFE9A0',.4,malam=('#FFE08A',1.5)),.02,(0,a,0)) for a in [k*pi/9 for k in range(-4,5)]]
@simbol
def jam_pasir():
    grup((0,0,0),(0,.14,0)); M=mat('#8A5230',.4,cc=.4); [tabung((0,0,z),1.02,.22,M,s=48,b=.05) for z in (-1.72,1.72)]; [tabung((0,0,z),.88,.10,G(),s=48,b=.02) for z in (-1.56,1.56)]; [tabung((cos(a)*.84,sin(a)*.84,0),.065,3.2,M,s=14) for a in (.5,.5+2*pi/3,.5+4*pi/3)]
    P=[(.70,1.48),(.74,1.15),(.62,.72),(.34,.30),(.085,.04),(.085,-.04),(.34,-.30),(.62,-.72),(.74,-1.15),(.70,-1.48)]; P=halus(P,6,False); n=40; v=[(cos(2*pi*i/n)*r,sin(2*pi*i/n)*r,z) for r,z in P for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)]; jaring(v,f,mat('#DDF3FF',.04,cc=1,al=.22),halus=True)
    S=mat('#FFC04A',.7,malam=('#FFA82A',.6)); tabung((0,0,.46),.10,.72,S,.56,s=36,b=0); tabung((0,0,-.55),.030,1.4,S,s=10,b=0); tabung((0,0,-1.26),.68,.44,S,.10,s=36,b=0); GS.pop(); r=random.Random(4); [bola((r.uniform(-1.6,1.6),r.uniform(-.8,.8),r.uniform(-2,2)),r.uniform(.018,.04),S,8) for _ in range(24)]
@simbol
def cermin():
    grup((0,0,.45),(0,-.22,.22)); g=[(sin(t)*1.12,cos(t)*1.36) for t in [i*2*pi/60 for i in range(60)]]; pelat([g,[(x*.84,z*.86) for x,z in g][::-1]],G('#E8B25A'),.12,.09); pelat([(x*.86,z*.88) for x,z in g],mat('#9FD0F0',.04,m=.6,cc=1,malam=('#5FA0E0',.35)),.03,.01,y=.02); [bola((sin(a)*1.03,-.16,cos(a)*1.26),.085,mat('#D8607C',.15,cc=1) if k%2 else G('#FFE3A8'),16) for k,a in enumerate([i*pi/6 for i in range(12)])]
    tali([(0,0,-1.40),(0,0,-1.9),(.0,0,-2.45)],.15,G('#E8B25A'),[1.1,.8,1.2]); bola((0,0,-2.55),.20,mat('#D8607C',.15,cc=1),20); cincin((0,0,-1.55),.20,.05,G('#FFE3A8')); a=[(cos(t)*.52,sin(t)*.52) for t in [pi*.32+i*(2*pi-pi*.64)/24 for i in range(25)]]; b=[(.24+cos(t)*.44,sin(t)*.44) for t in [2*pi-pi*.40-i*(2*pi-pi*.80)/20 for i in range(1,20)]]; pelat(a+b,mat('#FFF6D8',.4,malam=('#FFE9B0',1.4)),.02,.02,y=-.06); [bola((x,-.08,z),.045,mat('#FFFFFF',.3,malam=('#FFFFFF',2)),10) for x,z in ((.45,.62),(-.55,.75),(.60,-.55),(-.62,-.62))]; GS.pop()
@simbol
def gunung():
    for x,y,w,h,c,s in ((-.95,.5,1.25,2.2,'#4A6A9A','#CFE2F6'),(1.05,.4,1.15,1.9,'#567AA8','#DCEBFA'),(.05,-.1,1.45,3.1,'#35527E','#F6FBFF')):
        r=random.Random(int(h*10)); n=9; rg=[(x+cos(2*pi*i/n)*w*(1+.10*(i%2)),y+sin(2*pi*i/n)*w*.6,-1.7) for i in range(n)]; m=[(x+cos(2*pi*(i+.3)/n)*w*.44*(1+r.uniform(-.2,.2)),y+sin(2*pi*(i+.3)/n)*w*.28,-1.7+h*.58+r.uniform(-.16,.16)) for i in range(n)]; v=rg+m+[(x+.04,y,-1.7+h)]; jaring(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat(c,.85)); jaring(v,[(n+i,n+(i+1)%n,2*n) for i in range(n)],mat(s,.8))
    [awan(x,-.9,z,s,'#E8F2FC',k) for k,(x,z,s) in enumerate(((-1.1,-1.35,1.2),(.9,-1.5,1.4),(-.1,-1.85,1.5),(1.35,-.35,.6),(-1.45,.15,.55)))]; tabung((.09,-.1,1.62),.022,.55,'#5A2E24',s=8,b=0); jaring([(.10,-.1,1.88),(.10,-.1,1.60),(.48,-.12,1.74)],[(0,1,2)],mat('#E8503C',.6))
@simbol
def ombak():
    for k,(c,R,y) in enumerate((('#0E5E96',1.62,.35),('#1F86C4',1.36,.1),('#4FB4E4',1.08,-.15),('#9BE0F6',.80,-.38))):
        P=[]; 
        for i in range(30): t=i/29; a=-.35+t*4.3; rr=R*(1-.62*t); P.append((.25-cos(a)*rr*.95,y-.1*t,-.15+sin(a)*rr*1.05+.28*t))
        tali([P[i] for i in range(0,30,3)],.30,mat(c,.18,cc=.8),[1.5,1.4,1.25,1.1,.95,.8,.65,.5,.36,.2])
    [tali([(-2.0,y,z),(-1.0,y-.1,z+.18),(0,y,z-.05),(1.0,y-.1,z+.16),(2.0,y,z)],.26,mat(c,.18,cc=.8)) for y,z,c in ((.3,-1.35,'#0E5E96'),(-.1,-1.65,'#1F86C4'),(-.5,-1.95,'#4FB4E4'))]; r=random.Random(5); [bola((.25+cos(a)*r.uniform(.6,1.7),-.5+r.uniform(-.3,.3),.35+sin(a)*r.uniform(.6,1.45)),r.uniform(.04,.13),mat('#F4FCFF',.4,cc=.6),14) for a in [r.uniform(.3,2.9) for _ in range(34)]]
@simbol
def kunci():
    grup((0,0,0),(0,.42,.2)); M=G('#F0B84A'); tabung((0,0,-.45),.13,2.6,M,s=20); [cincin((0,0,z),.16,.06,M) for z in (.70,.50,-1.55)]; [cincin((x,0,z),.40,.10,M,(pi/2,0,0)) for x,z in ((-.42,1.32),(.42,1.32),(0,1.95))]; bola((0,-.08,1.50),(.20,.14,.20),mat('#7A3AD0',.08,cc=1,malam=('#8A4AF0',.8)),24); kotak((.34,0,-1.30),(.62,.16,.16),M,.03); kotak((.28,0,-1.02),(.50,.16,.14),M,.03); kotak((.58,0,-1.42),(.14,.16,.20),M,.02); kotak((.46,0,-.90),(.13,.16,.16),M,.02); bola((0,0,-1.80),.15,M,18); GS.pop(); r=random.Random(8); [pelat([(x+sin(k*pi/4)*(s if k%2==0 else s*.28),z+cos(k*pi/4)*(s if k%2==0 else s*.28)) for k in range(8)],mat('#FFF0C0',.3,malam=('#FFE08A',2.5)),.01,.01,y=-.5) for x,z,s in ((-1.3,.9,.30),(1.35,-.2,.24),(-1.1,-1.3,.18),(1.2,1.7,.20),(-.6,2.0,.14))]
@simbol
def bulu():
    grup((0,0,0),(0,.52,0)); n=34; S=[(0,0,-2.1+4.1*i/n+0) for i in range(n+1)]; f=lambda t:.22*sin(t*2.6)
    for s in (-1,1):
        for i in range(5,n+1):
            t=i/n; L=.86*sin(min(1,(t-.10)*1.12)*pi)**.75 if t>.12 else .1; z=-2.1+4.1*t; x=f(t); 
            if L<.04: continue
            tali([(x,0,z),(x+s*L*.55,-.05,z+.22),(x+s*L,.02,z+.62*(1-t*.3))],.060,mat(['#F6F0FF','#D9CBF6','#B9A2EA','#8E74D8'][min(3,int((1-t)*4))],.55,cc=.3),[1,1.1,.25])
    tali([(f(t),-.05,-2.35+4.35*t) for t in (0,.25,.5,.75,1)],.05,mat('#FFF6E4',.4),[1.3,1,.8,.5,.15]); GS.pop(); r=random.Random(3); [bola((r.uniform(-1.6,1.6),-.4,r.uniform(-2,2)),r.uniform(.02,.05),mat('#FFFFFF',.4,malam=('#E0D0FF',2.5)),10) for _ in range(18)]
@simbol
def akar():
    B=mat('#8A5A38',.75); tali([(0,0,-.55),(.06,0,-.1),(-.05,0,.45)],.24,B,[1.35,.95,.75]); [tali([(0,0,.25),(s*.35,-.05,.65),(s*x,.0,z)],.11,B,[1.2,.9,.4]) for s,x,z in ((-1,.85,1.05),(1,.80,1.10),(-1,.35,1.35),(1,.30,1.40))]; r=random.Random(6)
    for k in range(34): a=r.uniform(0,2*pi); q=math.sqrt(r.random())*1.25; bola((cos(a)*q,r.uniform(-.4,.4),1.25+sin(a)*q*.62),r.uniform(.24,.36),mat(['#2F8A4E','#4FA85C','#86CC62','#C8E67A'][k%4],.85),16)
    for k in range(9): a=pi*(1.08+.84*k/8); L=r.uniform(.9,1.35); tali([(cos(a)*.12,0,-.45),(cos(a)*.5,-.1*(k%2),-.55+sin(a)*.35),(cos(a+.2)*L*.85,0,-.62+sin(a)*L*.75),(cos(a-.1)*L*1.05,-.05,-.68+sin(a)*L)],.085,B,[1.5,1,.7,.12])
    cincin((0,.0,-.0),1.78,.05,G('#F2C04A'),(pi/2,0,0)); [bola((sin(a)*1.78,0,cos(a)*1.78),.09,G('#FFE3A8'),14) for a in [k*pi/4 for k in range(8)]]; kotak((0,.1,-.50),(2.7,.5,.05),mat('#5E8E4A',.9),.02)
@simbol
def cangkir():
    M=mat('#F6EFE4',.25,cc=.8); P=halus([(.62,-1.05),(.92,-.72),(1.10,-.15),(1.14,.32)],8,False); n=48; v=[(cos(2*pi*i/n)*r,sin(2*pi*i/n)*r,z) for r,z in P for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)]; o=jaring(v,f,M,halus=True); d=o.modifiers.new('s','SOLIDIFY'); d.thickness=.09; grup((0,0,0),(-.28,0,0)); GS.pop(); cincin((0,0,.32),1.10,.055,G('#E8B25A')); tabung((0,0,.12),1.02,.04,mat('#B5642A',.12,cc=1,malam=('#E07A2A',.25)),s=48,b=0); tabung((0,0,-1.08),.56,.10,M,s=40); tabung((0,0,-1.22),1.62,.09,M,1.75,s=56); cincin((0,0,-1.18),1.70,.04,G('#E8B25A')); tali([(1.04,0,.12),(1.58,0,.14),(1.62,0,-.48),(.98,0,-.62)],.10,M); [cincin((0,0,-.35),1.075,.02,mat('#3F8C74',.5))]; [bola((sin(a)*1.06,-cos(a)*1.06,-.42),(.10,.05,.10),mat('#D8607C',.5),12) for a in (-.7,0,.7)]
    [tali([(x,0,.45),(x+.22,-.05,.95),(x-.20,0,1.45),(x+.10,.05,2.0),(x-.06,0,2.4)],.075,mat('#FFF6EC',.8,al=.65,malam=('#FFE9D0',.5)),[.4,1.3,1.1,.7,.05]) for x in (-.40,.05,.48)]
@simbol
def jembatan():
    B=mat('#B5653A',.6); n=17
    for i in range(n): t=i/(n-1)*2-1; z=-.35+.75*(1-t*t); kotak((t*1.75,0,z),(.19,.95,.09),['#C99A6E','#B98A5E'][i%2],.015,(0,math.atan(.75*2*t/1.75),0))
    for s in (-1,1): tali([(t*1.8,s*.50,.02+.80*(1-t*t)+.32) for t in (-1,-.5,0,.5,1)],.055,B); [tabung((t*1.7,s*.50,-.30+.75*(1-t*t)+.32),.045,.72,B,s=12) for t in (-1,-.6,-.2,.2,.6,1)]; [bola((t*1.7,s*.50,.12+.75*(1-t*t)+.36),.075,mat('#FFE3A8',.4,malam=('#FFC46B',4)),12) for t in (-1,-.6,-.2,.2,.6,1)]
    [bola((s*2.0,.1,-1.15),(.75,.7,.95),mat('#5A7E6A',.9),20) for s in (-1,1)]; [bola((s*1.95,.0,-.42),(.62,.55,.22),mat('#7FC267',.9),20) for s in (-1,1)]; [awan(x,-.7,z,s,'#DCEBFA',k) for k,(x,z,s) in enumerate(((-.55,-1.25,.95),(.6,-1.40,1.15),(0,-1.80,1.4)))]; bola((.75,1.2,1.45),(.52,.1,.52),mat('#FFE9B0',.5,malam=('#FFDf98',1.2)),32)
@simbol
def mahkota():
    M=G('#F2C04A'); grup((0,0,-.35),(-.12,.08,.1)); tabung((0,0,-.35),1.18,.42,M,s=56,b=.03); [cincin((0,0,z),1.19,.055,G('#FFE3A8')) for z in (-.56,-.14)]; n=7
    for i in range(n): a=i/n*2*pi+.22; x,y=sin(a)*1.14,-cos(a)*1.14; grup((x,y,.28),(0,0,a)); pelat([(-.42,-.45),(.42,-.45),(.10,.10),(0,.62),(-.10,.10)],M,.05,.03); bola((0,0,.70),.10,G('#FFE3A8'),16); bola((0,-.09,-.62),(.11,.07,.13),mat(['#D9304A','#2F8FE0'][i%2],.06,cc=1),18); GS.pop()
    GS.pop(); tali([(.25,-1.15,-.95),(.12,-1.2,-.72),(.30,-1.2,-.55),(.16,-1.2,-.30)],.018,mat('#5A2E14',.8)); tali([(.10,-.2,-.5),(.02,-.3,.5),(.14,-.3,1.15)],.05,mat('#6FBE52',.6)); [bola((.14+cos(a)*.24,-.34,1.28+sin(a)*.24),(.19,.07,.15),mat('#FF9CC4',.6),16,(0,-a,0)) for a in [k*2*pi/5+.3 for k in range(5)]]; bola((.14,-.42,1.28),.11,mat('#FFD95A',.5),14); [bola((x,-.3,z),(.20,.05,.09),mat('#86CF62',.6),14,(0,r,0)) for x,z,r in ((.26,.45,-.5),(-.16,.72,.6))]
@simbol
def kristal():
    r=random.Random(7)
    def btg(x,y,z,a,b,h,w,c): grup((x,y,z),(b,a,0)); n=6; v=[(cos(2*pi*i/n+.2)*w,sin(2*pi*i/n+.2)*w,0) for i in range(n)]+[(cos(2*pi*i/n+.2)*w*1.08,sin(2*pi*i/n+.2)*w*1.08,h*.72) for i in range(n)]+[(w*.15,-w*.1,h)]; jaring(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(n+i,n+(i+1)%n,2*n) for i in range(n)]+[tuple(range(n))],mat(c,.05,cc=1,malam=(c,.30))); GS.pop()
    for q in ((0,0,-1.5,.03,0,3.3,.46,'#4FD8E8'),(-.62,-.1,-1.5,-.34,.05,2.35,.34,'#7A8CFF'),(.66,-.05,-1.5,.36,0,2.5,.36,'#9A6CF0'),(-.30,-.45,-1.5,-.14,.18,1.6,.27,'#B8F6FF'),(.40,-.5,-1.5,.18,.2,1.45,.25,'#F08AE0'),(-1.05,.1,-1.5,-.62,0,1.55,.24,'#4FD8E8'),(1.10,.1,-1.5,.64,0,1.5,.24,'#6FA8FF')): btg(*q)
    [bola((r.uniform(-1.3,1.3),r.uniform(-.5,.4),-1.6+r.uniform(-.2,.05)),r.uniform(.16,.34),mat(['#4A4468','#5A527A','#3A3654'][k%3],.9),14) for k in range(18)]; [pelat([(x+sin(k*pi/4)*(s if k%2==0 else s*.25),z+cos(k*pi/4)*(s if k%2==0 else s*.25)) for k in range(8)],mat('#FFFFFF',.3,malam=('#DDF8FF',3)),.01,.01,y=-.8) for x,z,s in ((-1.2,1.2,.26),(1.3,1.5,.20),(.35,1.95,.16),(-1.5,-.1,.14))]
@simbol
def layang():
    grup((.12,0,.45),(0,.42,.1)); P=[(0,1.45),(1.05,.35),(0,-1.45),(-1.05,.35)]; C=['#E8503C','#F2B84A','#2FA79A','#5B6CE0']; [pelat([P[i],P[(i+1)%4],(0,.35)],mat(C[i],.6),.02,.01) for i in range(4)]; tali([(0,-.06,1.45),(0,-.06,-1.45)],.035,'#8A5230'); tali([(-1.05,-.06,.35),(0,-.14,.42),(1.05,-.06,.35)],.035,'#8A5230'); GS.pop()
    T=[(-.55,0,-.90),(-.95,-.1,-1.25),(-.35,-.15,-1.6),(.35,-.1,-1.45),(.85,-.05,-1.85),(1.45,0,-2.1)]; tali(T,.03,'#FFF6E4'); [(grup((x,-.12,z),(0,a,0)),[pelat([(0,0),(s*.26,.14),(s*.26,-.14)],mat(C[k%4],.6),.02,.01) for s in (-1,1)],GS.pop()) for k,(x,z,a) in enumerate(((-.90,-1.18,.6),(-.42,-1.58,-.3),(.28,-1.47,.3),(.82,-1.82,.5)))]; [awan(x,.8,z,s,'#EAF4FF',k) for k,(x,z,s) in enumerate(((-1.35,1.55,.8),(1.45,-.5,.9),(-1.5,-.6,.6)))]; tali([(.10,-.1,.3),(.7,-.4,-.7),(1.7,-.8,-1.4)],.012,'#FFF6E4')
@simbol
def lonceng():
    M=G('#E8B25A',.24); grup((0,0,0),(0,.20,0)); P=halus([(.02,1.30),(.42,1.22),(.62,.75),(.70,.05),(.88,-.55),(1.22,-.95),(1.26,-1.08)],8,False); n=56; v=[(cos(2*pi*i/n)*r,sin(2*pi*i/n)*r,z) for r,z in P for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)]; o=jaring(v,f,M,halus=True); d=o.modifiers.new('s','SOLIDIFY'); d.thickness=.10; [cincin((0,0,z),r,.05,G('#FFE3A8')) for r,z in ((1.25,-1.06),(.72,.02),(.69,.20),(.90,-.58))]; [bola((sin(a)*.77,-cos(a)*.77,-.22),(.10,.06,.13),mat('#2F8FA0',.1,cc=1),14) for a in (-1.1,-.55,0,.55,1.1)]; bola((.10,0,-1.35),.23,M,22); cincin((0,0,1.55),.24,.075,M,(pi/2,0,0)); GS.pop(); tali([(.32,0,1.70),(.1,-.1,2.1),(-.5,-.1,2.25),(-1.05,-.15,1.75),(-.85,-.2,1.25)],.10,mat('#D9403A',.7),[1,1.2,1.2,1,.5]); tali([(.32,0,1.70),(.75,-.1,2.05),(1.35,-.1,1.95),(1.45,-.15,1.35)],.10,mat('#D9403A',.7),[1,1.2,1.1,.4]); [tali([(s*(1.45+.26*k)*cos(a)-.2,.1,-1.0+(1.45+.26*k)*sin(a)*.9) for a in (-.35,0,.35,.7)],.035,mat('#FFE9B0',.4,malam=('#FFD98A',1.6)),[.2,1,1,.2]) for s in (-1,1) for k in (0,1)]
@simbol
def kupu():
    def sayap(s):
        for g,c,y in (([(.06,.10),(.35,.75),(.95,1.45),(1.60,1.62),(1.78,1.15),(1.50,.55),(.95,.12),(.35,-.05)],'#F07A2A',0),([(.06,-.05),(.55,-.10),(1.10,-.25),(1.30,-.75),(1.05,-1.25),(.72,-1.62),(.55,-1.15),(.22,-.62)],'#E84F6E',.03)):
            h=halus(g,6); cx=sum(p[0] for p in h)/len(h); cz=sum(p[1] for p in h)/len(h); [pelat([(s*(cx+(x-cx)*k),cz+(z-cz)*k) for x,z in h][::s],mat(q,.4,cc=.4,malam=(q,.12)),.015,.02,y=y-.035*i) for i,(k,q) in enumerate(((1,'#3A1830'),(.90,c),(.62,'#FFC24A'),(.34,'#FFF0C0')))]
        [bola((s*x,-.16,z),.055,mat('#FFF6E4',.4),10) for x,z in ((1.50,1.42),(1.66,1.15),(1.50,.80),(1.18,-.80),(1.02,-1.12))]
    [(grup((0,0,0),(0,0,s*-.32)),sayap(s),GS.pop()) for s in (-1,1)]; tali([(0,-.12,.62),(0,-.18,.1),(0,-.14,-.75)],.12,mat('#3A1830',.5),[.9,1.15,.45]); bola((0,-.16,.75),.14,mat('#3A1830',.5),16); [tali([(s*.04,-.18,.85),(s*.22,-.2,1.25),(s*.52,-.2,1.52)],.022,mat('#3A1830',.5)) for s in (-1,1)]; r=random.Random(1); [bola((r.uniform(-1.8,1.8),-.4,r.uniform(-2.1,2.1)),r.uniform(.02,.05),mat('#FFE0A0',.4,malam=('#FFC46B',3)),10) for _ in range(24)]
@simbol
def bulan():
    M=mat('#FFF0C4',.55,malam=('#FFE2A0',.55)); R,q,d=1.55,1.28,.62; x=(R*R-q*q+d*d)/(2*d); a=math.acos(x/R); b=math.atan2(math.sqrt(R*R-x*x),x-d); g=[(cos(a+(2*pi-2*a)*i/40)*R,sin(a+(2*pi-2*a)*i/40)*R) for i in range(41)]+[(d+cos(t)*q,sin(t)*q) for t in [-b-(2*pi-2*b)*i/40 for i in range(1,40)]]; grup((-.05,0,.15),(0,-.30,0)); pelat(g,M,.10,.10); [bola((x,-.19,z),(s,.03,s),mat('#F0D49A',.7),16) for x,z,s in ((-1.12,.35,.17),(-.98,-.30,.11),(-.72,.92,.10),(-.62,-.95,.14))]; GS.pop()
    [pelat([(x+sin(k*pi/5)*(s if k%2==0 else s*.42),z+cos(k*pi/5)*(s if k%2==0 else s*.42)) for k in range(10)],mat('#FFE9A8',.4,malam=('#FFE08A',2)),.03,.03,y=-.2) for x,z,s in ((.55,.55,.26),(1.05,-.25,.15),(.35,-.35,.12),(1.25,1.15,.13))]; [tabung((x,-.2,z+.6),.008,1.2+q2,'#FFE9A8',s=6,b=0) for x,z,q2 in ((.55,1.2,.6),(1.05,.6,1.0))]; [awan(x,-.5,z,s,'#8E8AD0',k) for k,(x,z,s) in enumerate(((-.7,-1.55,1.1),(.75,-1.65,1.2),(0,-1.95,1.4)))]
@simbol
def api():
    n0=0; g=lambda k,c,e,y,s,dx: (grup((dx,y,-.95),(0,0,0),s),pelat(halus([(0,2.75),(.42,1.95),(.30,1.55),(.92,1.05),(1.02,.35),(.72,-.25),(0,-.48),(-.72,-.25),(-1.02,.35),(-.80,1.0),(-.48,.92),(-.52,1.55)],6),mat(c,.4,malam=(c,e)),.10,.14),GS.pop()); g(0,'#F0441F',.5,.10,1,0); g(1,'#FF8A1A',.8,-.16,.72,.02); g(2,'#FFD23D',1.2,-.38,.44,0); g(3,'#FFF4D6',1.8,-.55,.22,0); [tabung((0,y,-1.45),.15,2.3,mat('#7A4A30',.85),s=16,rot=(0,pi/2+r,z)) for y,r,z in ((-.15,.16,.35),(.05,-.16,-.35),(-.3,0,0))]; [bola((cos(a)*1.25,sin(a)*.6-.1,-1.72),(.26,.2,.17),mat(['#8E8A90','#A5A0A6'][k%2],.9),14) for k,a in enumerate([i*pi/5 for i in range(10)])]; r=random.Random(5); [bola((r.uniform(-1.2,1.2),-.3,r.uniform(.2,2.3)),r.uniform(.02,.06),mat('#FFC04A',.4,malam=('#FFB02A',5)),10) for _ in range(24)]

# nama, warna kaca (gelap, tengah, terang), warna garis
KARTU=[('fajar','Fajar','Harapan',('#3A1030','#D9486A','#FFC27A')),('lentera','Lentera','Tuntunan',('#1A1230','#5A3A8E','#F0A85A')),('jangkar','Jangkar','Tenang',('#062036','#12658E','#6FD0DC')),('kompas','Kompas','Arah',('#1E1410','#8A4A2A','#F0C27A')),('benih','Benih','Sabar',('#0A2418','#2F7A4E','#C8E67A')),('jam_pasir','Jam Pasir','Waktu',('#22102E','#7A3A8A','#F4B45A')),('cermin','Cermin','Jujur',('#101A3A','#3F5FB0','#B8D8FF')),('gunung','Gunung','Teguh',('#0E1A34','#3F6A9E','#CFE2F6')),('ombak','Ombak','Ikhlas',('#04263E','#0F6E9E','#8FE6F0')),('kunci','Kunci','Peluang',('#1C0E34','#5A32A8','#E0A8FF')),('bulu','Bulu','Ringan',('#1A1636','#5F56B0','#D8CCFF')),('akar','Akar','Kuat',('#10200E','#3F6E34','#D6E68A')),('cangkir','Cangkir','Istirahat',('#2A140E','#9A5230','#FFD0A0')),('jembatan','Jembatan','Berani',('#141C3A','#5A5AA0','#FFC9A0')),('mahkota','Mahkota','Harga Diri',('#2E0A1C','#A82A4E','#FFC06A')),('kristal','Kristal','Jernih',('#081A30','#205E9A','#8FF0F0')),('layang','Layang-layang','Bebas',('#0A2A3E','#2F8AB4','#FFE0A0')),('lonceng','Lonceng','Sadar',('#2A1408','#A85A20','#FFE09A')),('kupu','Kupu-kupu','Berubah',('#2A0A24','#A03A7A','#FFB07A')),('bulan','Bulan','Sunyi',('#0C0C2A','#3A3A86','#C0B8F4')),('api','Api Kecil','Semangat',('#2A0A08','#B83A1A','#FFC04A'))]
def ro(n): o=''; [o:=o+s*(n//v) or o for v,s in ()]; r=''; 
def romawi(n):
    o=''
    for v,s in ((10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n>=v: o+=s; n-=v
    return o
def huruf(n):   # potongan tetap dari huruf aplikasi
    if n not in _H:
        from fontTools.ttLib import TTFont; from fontTools.varLib import instancer; w,d={'tebal':(680,112),'sedang':(480,100),'angka':(640,100)}[n]; g=instancer.instantiateVariableFont(TTFont(FN),{'wght':w,'wdth':d}); g.flavor=None; _H[n]=f'/tmp/huruf-{n}.ttf'; g.save(_H[n])
    return _H[n]
rgb=lambda h:tuple(int(h[i:i+2],16) for i in (1,3,5))
def render(nm,C):
    K.GS[:]=[Matrix()]; SM_[nm](); s=K.sc; s.render.resolution_x,s.render.resolution_y=540,720; K.cam.data.type='PERSP'; K.cam.data.lens=72; K.cam.location=(0,-13.2,.75); K.cam.rotation_euler=(pi/2-.05,0,0); s.cycles.samples=SM; K.BG.inputs[0].default_value=(*[.35*a+.65*b for a,b in zip(lin(C[2]),lin(C[1]))],1); K.BG.inputs[1].default_value=.55
    K.sun.data.energy=2.6; K.sun.data.color=(1,.94,.86); K.sun.rotation_euler=(math.radians(52),0,math.radians(-34)); K.isi.data.energy=2.0; K.isi.data.color=lin(C[2]); K.isi.rotation_euler=(math.radians(100),0,math.radians(128))
    for b,e,z in K.NYALA: b.inputs['Emission Strength'].default_value=e
    s.render.filepath=f'/tmp/uji/k-{nm}.png'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; bpy.ops.render.render(write_still=True); K.hapus()
def lengkung(x0,y0,x1,y1,n=60):   # jendela berpuncak lancip
    w=x1-x0; cx=(x0+x1)/2; hs=w*.62; P=[(x0,y1),(x0,y0+hs)]
    for i in range(1,n): t=i/n; P.append((x0+w/2*(1-cos(t*pi/2)) if False else x0+w/2*t**1.0,y0+hs-hs*sin(t*pi/2)**.92-0*(1-t)))
    P.append((cx,y0-14)); Q=[(2*cx-x,y) for x,y in P[::-1]][1:]; return P+Q
def kaca(C,sd):   # kaca patri: bidang voronoi bergaris emas
    r=np.random.RandomState(sd); n=46; px=np.stack([r.uniform(0,W,n),r.uniform(0,H,n)],1); yy,xx=np.mgrid[:H,:W].astype(np.float32); d=np.stack([np.hypot(xx-a,(yy-b)*.82) for a,b in px]); i=np.argsort(d,0)[:2]; d1,d2=np.take_along_axis(d,i[:1],0)[0],np.take_along_axis(d,i[1:2],0)[0]; id_=i[0]
    t=1-np.clip(np.hypot((px[:,0]-W/2)/W*1.35,(px[:,1]-H*.42)/H*1.25)*1.55,0,1); t=np.clip(t+r.uniform(-.16,.16,n),0,1); g,m,l=[np.array(rgb(c),np.float32) for c in C]; kol=np.where(t[:,None]<.55,g+(m-g)*(t[:,None]/.55),m+(l-m)*((t[:,None]-.55)/.45)); im=kol[id_]; bx=np.take(px[:,0],id_); by=np.take(px[:,1],id_); ar=((xx-bx)*.7-(yy-by)*.7)/130; im=im*(1-.22*np.clip(ar,-1,1)[...,None]); return np.clip(im*1.12,0,255).astype(np.uint8),np.clip(1-(d2-d1)/4.6,0,1)
def rakit(i,nm,nama,rasa,C):
    S=Image.open(f'/tmp/uji/k-{nm}.png').convert('RGBA'); a=np.array(S); al=a[...,3:].astype(np.float32)/255; warna=(a[...,:3]*al+np.array(rgb(C[1]))*(1-al)).astype(np.uint8); lk=cv2.xphoto.oilPainting(cv2.cvtColor(warna,cv2.COLOR_RGB2BGR),4,1); lk=cv2.cvtColor(lk,cv2.COLOR_BGR2RGB); lk=(lk*.72+warna*.28).astype(np.float32); lk=np.clip((lk-128)*1.10+134,0,255); aa=cv2.GaussianBlur(a[...,3],(0,0),.7); S=Image.fromarray(np.dstack([lk.astype(np.uint8),aa]),'RGBA')
    k=2; dasar=Image.new('RGB',(W*k,H*k),(10,8,14)); kc,gr=kaca(C,i*7+3); bg=cv2.xphoto.oilPainting(cv2.cvtColor(kc,cv2.COLOR_RGB2BGR),4,1); bg=Image.fromarray(cv2.cvtColor(bg,cv2.COLOR_BGR2RGB)).resize((W*k,H*k),Image.LANCZOS); gr=cv2.resize(gr.astype(np.float32),(W*k,H*k),interpolation=cv2.INTER_CUBIC)[...,None]; P=[(x*k,y*k) for x,y in lengkung(54,58,W-54,H-132)]; m=Image.new('L',(W*k,H*k),0); ImageDraw.Draw(m).polygon(P,fill=255); 
    # cahaya di belakang simbol dan gelap di tepi
    yy,xx=np.mgrid[:H*k,:W*k].astype(np.float32); q=np.hypot((xx/k-W/2)/300,(yy/k-H*.43)/400); bga=np.array(bg).astype(np.float32); bga=bga*(1.12-.62*np.clip(q,0,1.3)[...,None])+np.array(rgb(C[2]))*np.clip(.55-q,0,1)[...,None]*.55; gt=np.array(rgb('#E9C27A'),np.float32)*(1.05-.62*np.clip(q,0,1.2)[...,None]); bga=bga*(1-gr*.72)+gt*gr*.72; bg=Image.fromarray(np.clip(bga,0,255).astype(np.uint8)); luar=np.array(Image.new('RGB',(W*k,H*k),(12,9,16))).astype(np.float32); vg=np.clip(1-np.hypot((xx/k-W/2)/420,(yy/k-H*.45)/640),0,1)[...,None]; luar+=np.array(rgb(C[1]))*vg*.30; dasar=Image.fromarray(np.clip(luar,0,255).astype(np.uint8)); dasar.paste(bg,(0,0),m); d=ImageDraw.Draw(dasar); E1,E2=(240,206,134),(176,126,62)
    d.line(P+[P[0]],fill=E2,width=9*k//2*2,joint='curve'); d.line(P+[P[0]],fill=E1,width=3*k,joint='curve'); P2=[(x*k,y*k) for x,y in lengkung(38,34,W-38,H-116)]; d.line(P2+[P2[0]],fill=E2,width=k,joint='curve'); d.rounded_rectangle((16*k,16*k,(W-16)*k,(H-16)*k),26*k,outline=E1,width=2*k); d.rounded_rectangle((23*k,23*k,(W-23)*k,(H-23)*k),20*k,outline=E2,width=k)
    for sx in (0,1):   # hiasan sudut
        for sy in (0,1):
            X=(40 if sx==0 else W-40)*k; Y=(42 if sy==0 else H-42)*k; u=11*k; d.polygon([(X,Y-u),(X+u*.42,Y),(X,Y+u),(X-u*.42,Y)],fill=E1); d.polygon([(X-u,Y),(X,Y-u*.42),(X+u,Y),(X,Y+u*.42)],fill=E1)
    sw,sh=int(566*k*1.0),int(566*720/540*k*1.0); s2=S.resize((sw,sh),Image.LANCZOS); pos=((W*k-sw)//2,int(H*k*.430-sh/2)); by=Image.new('RGBA',s2.size,(6,3,12,255)); by.putalpha(s2.getchannel('A').filter(ImageFilter.GaussianBlur(16*k)).point(lambda v:int(v*.55))); dasar.paste(by,(pos[0]+8*k,pos[1]+16*k),by); dasar.paste(s2,pos,s2)
    f=lambda u,n: ImageFont.truetype(huruf(n),u*k)
    d=ImageDraw.Draw(dasar); cx=W/2*k; y=46*k; u=31*k; d.polygon([(cx,y-u),(cx+u,y),(cx,y+u),(cx-u,y)],fill=(18,12,20),outline=E1,width=2*k); z=f(19,'angka'); t=romawi(i+1); d.text((cx,y),t,font=z,fill=E1,anchor='mm')
    y0,y1=(H-118)*k,(H-44)*k; x0,x1=70*k,(W-70)*k; d.polygon([(x0,y0),(x1,y0),(x1+22*k,(y0+y1)/2),(x1,y1),(x0,y1),(x0-22*k,(y0+y1)/2)],fill=tuple(int(a*.34+8) for a in rgb(C[1])),outline=E1,width=2*k); 0 and d.text((cx,(y0+y1)/2-11*k),nama,font=f(31,'tebal'),fill=(255,246,226),anchor='mm'); 0 and d.text((cx,(y0+y1)/2+18*k),rasa,font=f(17,'sedang'),fill=tuple(int(a*.75+60) for a in rgb(C[2])) if False else (240,206,134),anchor='mm')
    n=np.random.RandomState(i).normal(0,5,(H,W,1)).astype(np.float32); o=np.array(dasar.resize((W,H),Image.LANCZOS)).astype(np.float32)+n; o=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); mk=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,W*2-1,H*2-1),64,fill=255); o.putalpha(mk.resize((W,H),Image.LANCZOS)); o.save(f'{KE}/{nm}.webp',quality=84,method=6)
if __name__=='__main__':
    import time; apa=sys.argv[1]
    for i,(nm,n,r,C) in enumerate(KARTU):
        if apa!='semua' and nm not in apa.split(','): continue
        t=time.time()
        if not os.environ.get('RAKIT'): render(nm,C)
        rakit(i,nm,n,r,C); print(nm,round(time.time()-t),flush=True)
