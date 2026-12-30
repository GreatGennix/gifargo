# Merender barang yang dibagikan ke warga kota saat satu tugas selesai: makanan, uang, buku, mainan, kado, dan lainnya. Hasil: img/kota/beri.webp, kisi 5 kolom, ubin 112 piksel.
# Urutannya harus sama dengan BERI di warga.js. Pakai: python3 alat/beri.py [sampel] [nama yang mau dirender ulang]
import sys, os, math, random
SM=int(sys.argv[1]) if len(sys.argv)>1 else 64; ARG=sys.argv[2:]; sys.argv=['x']; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kota as K
from kota import *
from PIL import Image
U=112; R3=3; EMAS=lambda:mat('#FFC53D',.20,m=.85,cc=1,malam=('#FFB020',1,.22)); g=lambda c,r=.42,cc=.7:mat(c,r,cc=cc); pt='#FFF9F0'
def daun(p,r,c='#5FB04E'): bola(p,(r,r*.42,r*.16),g(c,.5,.3),20,(0,.3,0))
def pita(z,w,c,R=.10):   # simpul pita: dua telinga dan satu ikatan
    for s in (-1,1): cincin((s*R*.95,-.01,z+R*.62),R*.62,R*.20,g(c,.3),(pi/2,0,s*.5),(1.25,1,.9))
    bola((0,-.02,z+R*.34),R*.30,g(c,.3),16)
D={}
def b(f): D[f.__name__]=f; return f
@b
def mangkuk():
    for z,r1,r2,h in ((.13,.20,.40,.26),): tabung((0,0,z),r1,h,g('#E8443A',.25,1),r2,s=48,b=.02)
    tabung((0,0,.02),.19,.05,g('#C9322B',.3),s=40); cincin((0,0,.262),.395,.026,g(pt,.3)); tabung((0,0,.25),.375,.03,g('#F4C27A',.5),s=40,b=0); r=random.Random(4)
    [cincin((r.uniform(-.14,.14),r.uniform(-.12,.12),.275+r.uniform(0,.03)),r.uniform(.09,.17),.020,g('#FFE3A0',.4),(r.uniform(-.25,.25),r.uniform(-.25,.25),0)) for _ in range(9)]
    bola((-.15,-.12,.31),(.115,.10,.075),g(pt,.3),24); bola((-.15,-.17,.345),(.055,.05,.035),g('#FFB01F',.25),20); [bola((.10+i*.075,-.17+i*.04,.32),(.05,.05,.034),g('#F2606A',.4),16) for i in range(3)]; [bola((.06+r.uniform(-.1,.15),.08+r.uniform(-.08,.1),.32),(.05,.022,.02),g('#6FB84E',.4),10,(0,0,r.uniform(0,3))) for _ in range(7)]
    [tabung((.17+s*.035,.10,.50),.013,.62,g('#9A5A34',.4),.018,s=12,rot=(-.35,.52,0),b=0) for s in (-1,1)]
@b
def tumpeng():
    tabung((0,0,.03),.46,.05,g('#C98B4A',.5),s=48); cincin((0,0,.055),.44,.028,g('#A96A34',.5)); [bola((math.cos(a)*.33,math.sin(a)*.33,.07),(.17,.075,.018),g('#5FB04E' if i%2 else '#4C9A44',.45),16,(0,0,a)) for i,a in enumerate(k*pi/5 for k in range(10))]
    tabung((0,.03,.36),.255,.60,g('#FFC92E',.55,.3),.025,s=48,b=.02); r=random.Random(2); [bola((math.cos(a)*(.255-.23*t),.03+math.sin(a)*(.255-.23*t),.08+.56*t),.017,g('#FFE07A',.5),8) for a,t in [(r.uniform(0,6.28),r.uniform(0,.92)) for _ in range(90)]]
    tabung((0,.03,.675),.05,.10,g('#5FB04E',.4),.012,s=16,b=0); bola((0,.03,.73),.032,g('#E8443A',.25),16)
    [bola((math.cos(a)*.31,math.sin(a)*.31,.13),s,g(c,.35),20) for a,s,c in ((-2.4,.075,'#E8443A'),(-1.95,(.085,.07,.06),pt),(-1.45,.07,'#8A4B2E'),(-1.0,.075,'#E8443A'),(-.55,(.085,.07,.06),pt),(-2.9,.07,'#8A4B2E'),(-.1,.07,'#8A4B2E'))]
@b
def apel():
    bola((0,0,.30),(.31,.31,.285),g('#F0383C',.16,1),48); bola((-.10,.0,.40),(.19,.22,.17),g('#F0383C',.16,1),32); bola((.10,0,.40),(.19,.22,.17),g('#F0383C',.16,1),32); tabung((.01,0,.62),.020,.18,g('#7A4A2C',.5),s=12,rot=(0,.22,0),b=0); bola((.13,-.02,.66),(.13,.06,.025),g('#6CC24A',.3),20,(0,-.45,.2))
@b
def roti():
    for x,z,a in ((-.13,.14,.12),(.12,.17,-.10),(0,.33,.03)): bola((x,0,z),(.36,.16,.125),g('#E59A45',.45,.5),32,(0,a,.35)); [bola((x+k*.15*math.cos(.35),-.10+k*.15*math.sin(.35)-.03,z+.085-k*k*.012),(.055,.075,.022),g('#FFE1AE',.5),12,(0,a,.9)) for k in (-1,0,1)]
@b
def susu():
    kotak((0,0,.27),(.40,.34,.54),g(pt,.3),.02,(0,0,.3)); kotak((0,0,.17),(.405,.345,.16),g('#3FA6F2',.3),.02,(0,0,.3)); GS.append(GS[-1]@Matrix.Rotation(.3,4,'Z')); jaring([(-.2,-.17,.54),(.2,-.17,.54),(.2,.17,.54),(-.2,.17,.54),(-.2,0,.71),(.2,0,.71)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],g(pt,.3),.01); kotak((0,0,.75),(.40,.035,.10),g('#3FA6F2',.3),.01); bola((0,-.176,.38),(.085,.012,.085),g('#F0383C',.3),20); GS.pop()
@b
def peti():
    kotak((0,0,.15),(.70,.44,.05),'#B07A46',.01); [kotak((0,s*.22,.13+z),(.74,.03,.085),g('#D39A5C',.6,.1),.012) for s in (-1,1) for z in (0,.11,.22)]; [kotak((s*.36,0,.24),(.03,.44,.30),g('#C48848',.6,.1),.01) for s in (-1,1)]; [kotak((s*.32,-.245,.24),(.06,.02,.33),g('#A96A34',.6,.1),.008) for s in (-1,1)]
    bola((-.20,0,.44),(.13,.13,.12),g('#F0383C',.2,1),24); bola((.02,-.03,.45),(.12,.12,.12),g('#FF9E2C',.35),24); bola((.02,.12,.50),(.15,.13,.13),g('#7CC552',.5),20); [bola((.20+i*.05,-.05+i*.03,.47+i*.02),(.035,.035,.15),g('#FF8A2A',.4),14,(.2,.35+.12*i,0)) for i in range(3)]; [bola((.27+i*.05,-.03,.64+.01*i),(.05,.02,.07),g('#5FB04E',.5),10) for i in range(3)]; bola((-.10,.13,.53),(.10,.09,.09),g('#8E5BD0',.25,1),20)
@b
def koin():
    for m,(x,z,a) in enumerate(((0,.34,.42),)): 
        tabung((x,0,z),.33,.085,EMAS(),s=64,rot=(pi/2-.12,0,a),b=.02); GS.append(GS[-1]@Matrix.Translation((x,0,z))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(-.12,4,'X')); cincin((0,-.045,0),.27,.022,EMAS(),(pi/2,0,0)); P=[(math.cos(pi/2+i*pi/5)*(.18 if i%2==0 else .078),-.055,math.sin(pi/2+i*pi/5)*(.18 if i%2==0 else .078)) for i in range(10)]; jaring(P+[(0,-.095,0)],[(i,(i+1)%10,10) for i in range(10)],mat('#FFE07A',.18,m=.6,cc=1,malam=('#FFD060',1,.35))); GS.pop()
@b
def kantong():
    bola((0,0,.27),(.35,.30,.28),g('#8E4FD8',.5,.3),40); bola((0,0,.42),(.22,.19,.18),g('#8E4FD8',.5,.3),32); cincin((0,0,.545),.115,.035,g('#FFC53D',.25)); [bola((math.cos(a)*.13,math.sin(a)*.11,.63),(.065,.06,.075),g('#A56BEA',.5,.3),14) for a in [k*2*pi/8 for k in range(8)]]; [tabung((x,y,z),.10,.03,EMAS(),s=32,rot=(rx,ry,0),b=.008) for x,y,z,rx,ry in ((-.06,-.02,.70,.9,.2),(.08,.0,.72,1.2,-.4),(.38,-.18,.04,.1,0),(.30,-.28,.03,0,.1),(-.36,-.20,.04,.15,.1))]; bola((0,-.285,.27),(.10,.03,.10),EMAS(),24)
def buku_(x,y,z,c,rot,k=1): GS.append(GS[-1]@Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z')); kotak((0,0,.055),(.50*k,.36*k,.085),g('#FFF6E2',.6,0),.006); [kotak((0,0,.055+s*.052),(.54*k,.40*k,.022),g(c,.35),.010) for s in (-1,1)]; kotak((-.262*k,0,.055),(.030,.40*k,.125),g(c,.35),.012); kotak((.03,0,.122),(.26*k,.16*k,.004),EMAS(),0); GS.pop()
@b
def buku_a(): buku_(0,.02,0,'#2E86E0',.18); buku_(.02,0,.13,'#F0484C',-.20,.95); buku_(-.02,.01,.26,'#2FB58A',.42,.88)
@b
def buku_b():
    GS.append(GS[-1]@Matrix.Translation((0,0,.20))@Matrix.Rotation(.72,4,'X')@Matrix.Translation((0,-.06,0)))
    for s in (-1,1): GS.append(GS[-1]@Matrix.Rotation(-s*.24,4,'Y')); kotak((s*.23,.10,-.015),(.46,.54,.030),g('#7A45D6',.35),.012); kotak((s*.215,.10,.030),(.42,.49,.055),g('#FFF8E8',.6,0),.012); [kotak((s*.215,.26-.075*i,.061),(.29 if i%3 else .20,.018,.004),'#B9A9C8',0) for i in range(5)]; GS.pop()
    GS.pop(); r=random.Random(3); [bola((r.uniform(-.28,.28),-.05+r.uniform(-.1,.1),.52+r.uniform(-.06,.18)),r.uniform(.016,.034),mat('#FFE07A',.3,malam=('#FFC94A',1,1.4)),12) for _ in range(9)]
@b
def layangan():
    GS.append(GS[-1]@Matrix.Translation((.05,0,.42))@Matrix.Rotation(.38,4,'Y')); A2=[(0,0,.36),(.27,0,.06),(0,0,-.32),(-.27,0,.06),(0,-.06,.06)]; [jaring([A2[i],A2[j],A2[4]],[(0,1,2)],g(c,.35)) for i,j,c in ((0,1,'#F0484C'),(1,2,'#FFC53D'),(2,3,'#2E9BF0'),(3,0,'#35C08A'))]; GS.pop()
    alur([(-.07-.05*math.sin(i*.9),0,.13-.022*i) for i in range(9)],[.012]*9,g(pt,.5),2); [bola((-.07-.05*math.sin(i*.9)+s*.04,-.01,.13-.022*i),(.045,.016,.026),g('#FF7FA8',.4),10,(0,s*.5,0)) for i in (2,5,8) for s in (-1,1)]
@b
def boneka():
    C='#C98348'; bola((0,0,.23),(.22,.19,.21),g(C,.75,0),32); bola((0,-.03,.50),(.205,.185,.185),g(C,.75,0),32); [bola((s*.155,0,.655),(.078,.05,.078),g(C,.75,0),20) for s in (-1,1)]; [bola((s*.155,-.035,.655),(.045,.03,.045),g('#F2C9A0',.75,0),16) for s in (-1,1)]; bola((0,-.185,.455),(.10,.06,.075),g('#F2C9A0',.75,0),20); bola((0,-.245,.485),(.032,.02,.024),g('#3A2020',.2),14); [bola((s*.078,-.195,.555),.024,g('#2A1818',.12,1),14) for s in (-1,1)]; [bola((s*.215,-.07,.27),(.075,.075,.12),g(C,.75,0),20,(0,s*-.6,0)) for s in (-1,1)]; [bola((s*.13,-.15,.075),(.088,.12,.08),g(C,.75,0),20) for s in (-1,1)]; bola((0,-.13,.24),(.13,.08,.14),g('#F2C9A0',.75,0),24)
    GS.append(GS[-1]@Matrix.Translation((0,-.20,.33))@Matrix.Scale(.8,4)); pita(0,0,'#F0484C',.10); GS.pop()
@b
def bola_(): 
    bola((0,0,.32),.32,g(pt,.25,1),48); [bola((0,0,.32),(.325*math.cos(0),.325,.325),g(c,.25,1),48) for c in ()]
    for i,c in enumerate(('#F0484C','#FFC53D','#2E9BF0')):
        a0=i*2*pi/3+.35; v=[]; f=[]; n=10
        for a in range(n+1):
            for t in range(n+1): th=t/n*pi; ph=a0+a/n*pi/3; q=.327; v.append((q*math.sin(th)*math.cos(ph),q*math.sin(th)*math.sin(ph),.32+q*math.cos(th)))
        for a in range(n):
            for t in range(n): p=a*(n+1)+t; f.append((p,p+1,p+n+2,p+n+1))
        GS.append(GS[-1]@Matrix.Translation((0,0,.32))@Matrix.Rotation(.5,4,'Y')@Matrix.Rotation(-.35,4,'X')@Matrix.Translation((0,0,-.32))); jaring(v,f,g(c,.25,1),0,True); GS.pop()
def kado_(c,c2): kotak((0,0,.22),(.52,.44,.40),g(c,.28),.02,(0,0,.28)); kotak((0,0,.45),(.58,.50,.11),g(c,.25),.02,(0,0,.28)); GS.append(GS[-1]@Matrix.Rotation(.28,4,'Z')); kotak((0,0,.255),(.10,.505,.515),g(c2,.25),.004); kotak((0,0,.255),(.585,.10,.515),g(c2,.25),.004); pita(.50,0,c2,.15); GS.pop()
@b
def kado_a(): kado_('#F0405A','#FFD45A')
@b
def kado_b(): kado_('#2FB5C4','#FFF1F4')
@b
def buket():
    tabung((0,0,.24),.05,.46,g('#FFD9E4',.5),.27,s=40,b=.01); tabung((0,-.0,.22),.055,.40,g('#FF9DB8',.45),.235,s=40,b=.01); r=random.Random(8); L=[(0,-.05,.60,.115,'#F0405A'),(-.17,-.05,.55,.105,'#FFC53D'),(.17,-.05,.55,.105,'#FF7FA8'),(-.09,.03,.69,.10,'#FFFFFF'),(.10,.04,.69,.10,'#A56BEA'),(0,-.16,.50,.09,'#FFFFFF')]
    for x,y,z,s,c in L: [bola((x+math.cos(a)*s*.55,y-.02,z+math.sin(a)*s*.55),(s*.50,s*.30,s*.50),g(c,.45),16) for a in [k*2*pi/6 for k in range(6)]]; bola((x,y-.05,z),s*.32,g('#FFB01F' if c!='#FFC53D' else '#A2562A',.4),14)
    [bola((x,.03,z),(.10,.03,.05),g('#5FB04E',.45),14,(0,a,0)) for x,z,a in ((-.29,.53,-.5),(.29,.53,.5),(-.22,.71,-1),(.22,.71,1))]; GS.append(GS[-1]@Matrix.Translation((0,-.10,.13))); pita(0,0,'#F0405A',.11); GS.pop()
@b
def cokelat():
    tabung((0,0,.23),.21,.42,g('#FFF1E2',.25,1),.25,s=48,b=.025); cincin((.27,0,.24),.115,.036,g('#FFF1E2',.25,1),(pi/2,0,0)); cincin((0,0,.44),.235,.020,g('#FFFFFF',.25,1)); tabung((0,0,.425),.225,.02,g('#7A3E22',.25,1),s=40,b=0); [kotak((x,y,.47),(.10,.10,.075),g('#FFFFFF',.6,0),.025,(.1,.15,a)) for x,y,a in ((-.08,-.05,.3),(.07,-.08,.9),(.01,.08,.1))]; bola((0,-.235,.24),(.075,.02,.07),g('#F0405A',.3),20)
    [alur([(x+.035*math.sin(i*.9+x*9),0,.56+.035*i) for i in range(8)],[.006+.013*math.sin(pi*(i+.5)/8) for i in range(8)],mat('#FFFFFF',.9,al=.55),3) for x in (-.08,.05)]
@b
def selimut():
    [kotak((0,0,.07+.125*i),(.68-.02*i,.46,.12),g(c,.85,0),.05,(0,0,.22+.03*i),4) for i,c in enumerate(('#FF8A5C','#FFC98A','#FF8A5C'))]; GS.append(GS[-1]@Matrix.Rotation(.25,4,'Z')); kotak((0,0,.21),(.10,.49,.40),g('#FFF4E4',.6,0),.02); pita(.41,0,'#FFF4E4',.14); GS.pop()
@b
def lentera():
    E=mat('#FFE6A8',.5,malam=('#FFB84A',1,2.6)); tabung((0,0,.33),.17,.38,E,.17,s=32,b=.06); tabung((0,0,.10),.23,.07,g('#9A4A2A',.35),s=32,b=.02); tabung((0,0,.055),.19,.06,g('#7A3A22',.35),s=32); tabung((0,0,.56),.235,.08,g('#9A4A2A',.35),.17,s=32,b=.02); tabung((0,0,.64),.13,.10,g('#7A3A22',.35),.05,s=32); [tabung((math.cos(a)*.195,math.sin(a)*.195,.33),.016,.44,g('#9A4A2A',.35),s=10,b=0) for a in [k*2*pi/6+.26 for k in range(6)]]; cincin((0,0,.75),.075,.016,g('#FFC53D',.25),(pi/2,0,0))
@b
def hati():
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=1); o=bpy.context.object
    for q in o.data.vertices: x,y,z=q.co; a=abs(x); q.co=(x*.295,y*.17*(1-.18*(1-z)*.5),.30+.235*(z*1.12+a*(1.18-.46*a)))
    o.rotation_euler=(-.10,0,.16); bpy.context.view_layer.update(); taruh(tambah(o,g('#FF4F78',.14,1),True))
@b
def payung():
    v=[];f=[];n=16;m=6; C=('#F0484C','#FFF6EA')
    for i in range(8):
        a0,a1=i*pi/4,(i+1)*pi/4; V=[];F=[]
        for a in range(5):
            for t in range(7): ph=a0+(a1-a0)*a/4; th=t/6*pi*.5; V.append((.44*math.sin(th)*math.cos(ph),.44*math.sin(th)*math.sin(ph),.40+.34*math.cos(th)))
        for a in range(4):
            for t in range(6): p=a*7+t; F.append((p,p+1,p+8,p+7))
        jaring(V,F,g(C[i%2],.5,.2),0,True)
    [alur([(math.cos(a)*.43,math.sin(a)*.43,.40),(math.cos(a)*.03,math.sin(a)*.03,.02)],[.006,.006],g('#F2E6CC',.6,0),1) for a in [k*pi/4 for k in range(8)]]; bola((0,0,.745),.03,g('#FFC53D',.25),12)
URUT=['mangkuk','tumpeng','apel','roti','susu','peti','koin','kantong','buku_a','buku_b','layangan','boneka','bola_','kado_a','kado_b','buket','cokelat','selimut','lentera','hati','payung']
def jepret(n):
    GS[:]=[Matrix()]; D[n](); bpy.context.view_layer.update(); w=U*R3; sc.render.resolution_x=sc.render.resolution_y=w; cam.data.ortho_scale=1.04; cv=.385*CE; nn=Vector((0,-CE,SE)); u=Vector((0,SE,CE)); cam.rotation_euler=(pi/2-EL,0,0); cam.location=u*cv+nn*30; cam.data.clip_end=90; sc.cycles.samples=SM; cahaya(0); BG.inputs[1].default_value=.72; sun.data.energy=2.9; f=f'/tmp/beri-{n}.png'; sc.render.filepath=f; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; bpy.ops.render.render(write_still=True); hapus(); return Image.open(f).convert('RGBA').resize((U,U),Image.LANCZOS)
HANYA=ARG; F=A+'/img/kota/beri.webp'; O=Image.open(F).convert('RGBA') if HANYA else Image.new('RGBA',(U*5,U*math.ceil(len(URUT)/5)))
for i,n in enumerate(URUT):
  if not HANYA or n in HANYA: O.paste(jepret(n),(i%5*U,i//5*U)); print(n,flush=True)
O.save(A+'/img/kota/beri.webp',quality=88,method=6,alpha_quality=92); print(O.size)
