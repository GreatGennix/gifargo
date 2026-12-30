# Merender kota Tujuan Hidup: tanah kosong, 24 bangunan mimpi, dan perabot kecilnya. Tiap benda dirender sendiri, siang dan malam, dengan kamera sejajar,
# jadi di layar tinggal ditumpuk. Letaknya ditulis ke kota-data.js.
# Pakai: python3 alat/kota.py semua|dasar|nama,nama [sampel]   (butuh: pip install bpy)
import bpy, bmesh, sys, math, random, json, os
from mathutils import Vector, Matrix, noise
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); KE=os.environ.get('KE',A+'/alat/mentah/kota'); os.makedirs(KE,exist_ok=True); pi=math.pi
PX=84; LB,TG=2016,924; EL=math.radians(22); SE,CE=math.sin(EL),math.cos(EL); CY=3.35  # piksel per satuan, ukuran gambar, sudut kamera, titik tengah layar
SAMPEL=int(sys.argv[2]) if len(sys.argv)>2 else 72
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.max_bounces=5; sc.cycles.diffuse_bounces=3; sc.cycles.transparent_max_bounces=6; sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'; sc.render.use_persistent_data=False
cam=bpy.data.objects.new('kam',bpy.data.cameras.new('kam')); cam.data.type='ORTHO'; sc.collection.objects.link(cam); sc.camera=cam
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; BG=W.node_tree.nodes['Background']
sun=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); sc.collection.objects.link(sun); sun.rotation_euler=(math.radians(37),math.radians(-10),math.radians(-40)); isi=bpy.data.objects.new('i',bpy.data.lights.new('i','SUN')); sc.collection.objects.link(isi); isi.rotation_euler=(math.radians(62),0,math.radians(42))
lin=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in (1,3,5))
MT={}; NYALA=[]
def mat(c,r=.72,e=0,m=0,malam=None,cc=0,al=1):
    k=(c,r,e,m,malam,cc,al)
    if k in MT: return MT[k]
    x=bpy.data.materials.new('m'); x.use_nodes=True; b=x.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(c),1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m; b.inputs['Coat Weight'].default_value=cc; b.inputs['Alpha'].default_value=al
    if malam: b.inputs['Emission Color'].default_value=(*lin(malam[0]),1); NYALA.append((b,malam[1],malam[2] if len(malam)>2 else 0)); b.inputs['Emission Strength'].default_value=malam[2] if len(malam)>2 else 0
    MT[k]=x; return x
BR=[]
def tambah(o,m,halus=False):
    o.data.materials.clear(); o.data.materials.append(m if not isinstance(m,str) else mat(m)); BR.append(o)
    if halus and o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
    return o
GS=[Matrix()]   # tumpukan letak, supaya bangunan bisa diputar utuh
def taruh(o): o.matrix_world=GS[-1]@o.matrix_world; return o
def kotak(p,s,m,b=.03,rot=(0,0,0),sg=2):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(scale=True); o.location=p; o.rotation_euler=rot; bpy.context.view_layer.update()
    if b: q=o.modifiers.new('b','BEVEL'); q.width=min(b,min(s)*.45); q.segments=sg
    return taruh(tambah(o,m))
def tabung(p,r,h,m,r2=None,s=24,rot=(0,0,0),b=.015,halus=True):
    bpy.ops.mesh.primitive_cone_add(vertices=s,radius1=r,radius2=r if r2 is None else r2,depth=h); o=bpy.context.object; o.location=p; o.rotation_euler=rot; bpy.context.view_layer.update()
    if b: q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=2; q.limit_method='ANGLE'
    tambah(o,m); 
    if halus and s>10:
        for f in o.data.polygons: f.use_smooth=len(f.vertices)==4 or (r2 is not None and r2<.02 and len(f.vertices)<6)
    return taruh(o)
def bola(p,s,m,sg=24,rot=(0,0,0)):
    s=(s,)*3 if not hasattr(s,'__len__') else s; bpy.ops.mesh.primitive_uv_sphere_add(segments=sg,ring_count=sg*2//3,radius=1); o=bpy.context.object; o.scale=s; o.location=p; o.rotation_euler=rot; bpy.context.view_layer.update(); return taruh(tambah(o,m,True))
def cincin(p,R,r,m,rot=(0,0,0),s=(1,1,1)): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=48,minor_segments=10); o=bpy.context.object; o.location=p; o.rotation_euler=rot; o.scale=s; bpy.context.view_layer.update(); return taruh(tambah(o,m,True))
def jaring(v,f,m,b=0,halus=False):
    me=bpy.data.meshes.new('j'); me.from_pydata(v,[],f); q=bmesh.new(); q.from_mesh(me); bmesh.ops.recalc_face_normals(q,faces=q.faces); q.to_mesh(me); q.free(); o=bpy.data.objects.new('j',me); sc.collection.objects.link(o)
    if b: d=o.modifiers.new('b','BEVEL'); d.width=b; d.segments=2
    return taruh(tambah(o,m,halus))
def atap(p,w,d,h,m,lb=.10,tb=.07):   # pelana: bubungan sepanjang sumbu x
    x,y,z=p; a=w/2+lb; b=d/2+lb; t=math.atan2(h,d/2); L=math.hypot(h,d/2)+lb*1.15
    for s in (-1,1): kotak((x,y+s*(math.cos(t)*L/2-.0),z+h-math.sin(t)*L/2+tb*.4),(2*a,L,tb),m,.02,(-s*t,0,0))
    jaring([(x-w/2,y-d/2,z),(x-w/2,y+d/2,z),(x-w/2,y,z+h),(x+w/2,y-d/2,z),(x+w/2,y+d/2,z),(x+w/2,y,z+h)],[(0,1,2),(3,5,4),(0,3,4,1),(0,2,5,3),(1,4,5,2)],atap.dd); tabung((x,y,z+h+tb*.75),.045,2*a,m,rot=(0,pi/2,0),s=12)
def limas(p,w,d,h,m,lb=.10):
    x,y,z=p; a,b=w/2+lb,d/2+lb; jaring([(x-a,y-b,z-.05),(x+a,y-b,z-.05),(x+a,y+b,z-.05),(x-a,y+b,z-.05),(x-a*.22 if w>d*1.15 else x,y,z+h),(x+a*.22 if w>d*1.15 else x+.001,y,z+h)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(3,2,1,0)],m,.025)
KC=lambda:mat('#7FA9BE',.18,malam=('#FFC46B',5.5),cc=.5)
def jendela(p,w=.20,h=.26,rot=0,lk='#FFF8EA',palang=1):
    M=Matrix.Translation(p)@Matrix.Rotation(rot,4,'Z'); GS.append(GS[-1]@M); kotak((0,-.012,0),(w+.07,.045,h+.07),lk,.012); kotak((0,-.030,0),(w,.03,h),KC(),.004)
    if palang: kotak((0,-.048,0),(.018,.012,h),lk,0); kotak((0,-.048,0),(w,.012,.018),lk,0)
    GS.pop()
def pintu(p,w=.24,h=.44,c='#8A4B2E',rot=0,lk='#FFF8EA'):
    M=Matrix.Translation(p)@Matrix.Rotation(rot,4,'Z'); GS.append(GS[-1]@M); kotak((0,-.015,h/2),(w+.08,.05,h+.05),lk,.012); kotak((0,-.036,h/2),(w,.03,h-.01),c,.01); bola((w*.30,-.062,h*.46),.018,mat('#F2C04A',.3,m=1),10); kotak((0,-.12,.02),(w+.14,.20,.05),'#CFC3B2',.015); GS.pop()
def cerobong(p,h=.42,c='#B9654A'): kotak((p[0],p[1],p[2]+h/2),(.16,.16,h),c,.015); kotak((p[0],p[1],p[2]+h),(.21,.21,.05),'#E8DCCB',.01)
def semak(p,s=.16,c='#5E9E4E',n=4,sd=1):
    r=random.Random(sd); [bola((p[0]+r.uniform(-1,1)*s,p[1]+r.uniform(-.7,.7)*s,p[2]+s*.45*r.uniform(.6,1.2)),s*r.uniform(.6,.95),mat(c,.85),14) for _ in range(n)]
def bunga(p,sb,n,C,sd,t=.10):
    r=random.Random(sd)
    for i in range(n): a=r.uniform(0,2*pi); q=math.sqrt(r.random())*sb; x,y=p[0]+math.cos(a)*q,p[1]+math.sin(a)*q*.8; h=t*r.uniform(.7,1.3); tabung((x,y,p[2]+h/2),.008,h,'#4E8E46',s=6,b=0); c=C[i%len(C)]; bola((x,y,p[2]+h),(.036,.036,.026),mat(c,.7),10); bola((x,y,p[2]+h+.018),.014,mat('#FFD95A',.6),8)
def tanah(r,c='#A9CF7A',s=(1,.86)): o=tabung((0,0,.012),r,.05,c,s=48,b=.02); o.scale=(s[0],s[1],1); return o
def lampu(p,h=.62): tabung((p[0],p[1],p[2]+h/2),.018,h,'#3E3A4A',s=10,b=0); bola((p[0],p[1],p[2]+h+.03),.055,mat('#FFF3D0',.4,malam=('#FFD27A',16,.4)),14); tabung((p[0],p[1],p[2]+h+.09),.062,.05,'#3E3A4A',.01,s=12,b=0)
def pohon(p,s=1,j='bulat',sd=1):
    r=random.Random(sd); x,y,z=p
    if j=='cemara':
        tabung((x,y,z+.12*s),.045*s,.26*s,'#7A5236',s=10,b=0)
        for i in range(4): tabung((x,y,z+(.34+.25*i)*s),(.33-.065*i)*s,.36*s,['#3E7D5C','#468864','#4E936C','#5BA077'][i],.03*s,s=16,b=.02)
        return
    tabung((x,y,z+.22*s),.055*s,.48*s,'#7F5A3C',.038*s,s=10,b=0); C={'bulat':['#5FA452','#6FB45C','#7FC267'],'sakura':['#F3A6BE','#F8BDCF','#FFD3DF'],'gugur':['#E58A3C','#F0A548','#F6BE5C']}[j]
    for i in range(9): a=r.uniform(0,2*pi); q=r.uniform(.05,.23)*s; bola((x+math.cos(a)*q,y+math.sin(a)*q*.8,z+(.58+r.uniform(-.10,.24))*s),r.uniform(.15,.22)*s,mat(C[i%3],.88),16)
def putar(d): GS.append(GS[-1]@Matrix.Rotation(math.radians(d),4,'Z'))
CR,PC,MN,LV,BL,PT='#FBF1DF','#F7CDAE','#CFE6D2','#DCD0EC','#CDE3F0','#FFF9F0'
atap.dd=mat(CR)
def rumah(w,d,h,ta,dd,at,lantai=1,sisi=1,pt='#8A4B2E',cb=1,jd=2):
    atap.dd=mat(dd); kotak((0,0,h/2),(w,d,h),dd,.025); kotak((0,0,.05),(w+.06,d+.06,.10),'#C9B8A4',.02); atap((0,0,h),w,d,ta,at); lt=h/lantai
    for k in range(lantai):
        z=lt*(k+.56); X=[-w*.30,w*.30] if jd==2 else [-w*.34,0,w*.34]
        for i,x in enumerate(X): 
            if k==0 and jd==3 and i==1: continue
            jendela((x,-d/2,z),.18,.24)
        for s in (-1,1): jendela((s*w/2,0,z),.18,.24,s*pi/2)
    pintu((0,-d/2,0),c=pt); jendela((-w/2,0,h+ta*.36),.13,.13,-pi/2,palang=0); jendela((w/2,0,h+ta*.36),.13,.13,pi/2,palang=0)
    if cb: cerobong((w*.27,d*.20,h+ta*.42))

B={}
def benda(kotak4,putaran=0):   # luas gambar dalam satuan: kiri, kanan, bawah, atas dari titik pijaknya
    def d(f): B[f.__name__]=(f,kotak4,putaran); return f
    return d
# ================= 24 BANGUNAN MIMPI =================
@benda((-1.1,1.1,-.55,2.5),-14)
def kincir():
    tanah(.85); tabung((0,0,.78),.44,1.56,CR,.28,s=8,b=.02,halus=False); tabung((0,0,.10),.50,.20,'#C9B8A4',.47,s=8,halus=False); tabung((0,0,1.72),.36,.36,'#C9573E',.05,s=8,b=.02,halus=False); pintu((0,-.40,0),.22,.42,'#2F7E7A'); jendela((0,-.355,.88),.16,.22); jendela((.33,-.10,.62),.14,.20,pi/2.6); tabung((0,-.40,1.46),.05,.26,'#6E4A32',rot=(pi/2,0,0),s=12); semak((-.55,-.25,0),.15); semak((.58,-.10,0),.13,sd=3); bunga((.1,-.62,0),.3,12,['#F2617A','#FFFFFF'],2)
@benda((-.95,.95,-.95,.95))
def kincir_baling():
    GS.append(Matrix.Translation((0,0,0)))
    for i in range(4):
        GS.append(GS[-1]@Matrix.Rotation(i*pi/2+.35,4,'Y')); kotak((0,0,.45),(.035,.03,.90),'#7A5236',.006); kotak((.10,.0,.52),(.19,.012,.66),mat('#FFF6E6',.8),.004); [kotak((.10,-.01,.24+.14*k),(.19,.014,.014),'#B98A62',0) for k in range(5)]; GS.pop()
    bola((0,-.05,0),.065,'#C9573E',14); GS.pop()
@benda((-1.15,1.15,-.55,2.5),12)
def rumah_pohon():
    tanah(.95); tabung((0,0,.62),.17,1.24,'#80583A',.13,s=12); [tabung((s*.24,0,1.0),.05,.62,'#80583A',rot=(0,s*.7,0),s=8,b=0) for s in (-1,1)]; kotak((0,-.02,1.12),(1.12,.86,.07),'#B98A5E',.015)
    for x in [-.52,-.26,0,.26,.52]: tabung((x,-.43,1.25),.014,.22,'#8A6242',s=6,b=0)
    kotak((0,-.43,1.36),(1.10,.025,.025),'#8A6242',0); GS.append(GS[-1]@Matrix.Translation((0,.05,1.15))); atap.dd=mat('#E9C08A'); kotak((0,0,.26),(.66,.54,.52),'#E9C08A',.02); atap((0,0,.52),.66,.54,.32,'#3F8C74'); jendela((-.16,-.27,.30),.14,.18); pintu((.14,-.27,0),.17,.36,'#8A4B2E'); GS.pop()
    r=random.Random(4); [bola((r.uniform(-.75,.75),r.uniform(.0,.5),r.uniform(1.75,2.25) if abs(k-4)<3 else r.uniform(1.35,1.75)),r.uniform(.20,.30),mat(['#5FA452','#6FB45C','#7FC267'][k%3],.88),16) for k in range(11)]
    for k in range(6): kotak((-.42,-.50,.14+.17*k),(.18,.03,.03),'#B98A5E',.005)
    [tabung((-.42+s*.09,-.50,.58),.012,1.14,'#8A6242',s=6,b=0) for s in (-1,1)]; semak((.6,-.3,0),.15); lampu((.72,.1,0))
@benda((-1.45,1.45,-.95,1.45),10)
def kolam():
    tanah(1.25,'#F0E2C6'); kotak((-.12,-.12,.05),(1.62,.98,.10),PT,.05); kotak((-.12,-.12,.092),(1.44,.80,.05),mat('#4FC4DD',.08,cc=1,malam=('#3FD0F0',.9)),.03); [kotak((-.12,-.12+y,.119),(1.30,.012,.004),'#D9F7FF',0) for y in (-.2,0,.2)]
    kotak((.10,.62,.36),(1.30,.36,.06),'#2F8F8B',.02); limas((.10,.62,.70),1.36,.50,.30,'#D9694A'); [tabung((x,y,.36),.028,.70,PT,s=10,b=0) for x in (-.48,.10,.68) for y in (.42,.82)]; 
    for i,x in enumerate((.92,)): tabung((x,-.30,.30),.014,.60,PT,s=8,b=0); tabung((x,-.30,.62),.30,.14,'#F2617A',.02,s=10,b=0); kotak((x,-.34,.09),(.18,.42,.05),'#FFD36A',.02,(0,0,.2))
    cincin((-.45,-.15,.13),.09,.032,'#FF7A6B'); semak((-1.05,.35,0),.15); pohon((-.98,.62,0),.9,'bulat',3); lampu((1.02,.36,0))
@benda((-1.25,1.25,-.62,1.95),-22)
def bengkel():
    tanah(1.1,'#D9C7A6'); rumah(1.30,.92,.72,.44,PC,'#3C4F8A',pt='#3F7A56',cb=0); cerobong((.42,.2,.92),.62); kotak((.92,-.05,.30),(.52,.74,.60),'#E9B08A',.02); kotak((.92,-.05,.63),(.60,.82,.06),'#3C4F8A',.015); kotak((.92,-.425,.26),(.36,.03,.44),'#8A6242',.01); [kotak((.92,-.445,.12+.10*k),(.34,.012,.012),'#6E4A32',0) for k in range(4)]
    cincin((-.02,-.50,.93),.13,.035,mat('#F2C04A',.35,m=1),(pi/2,0,0)); [kotak((math.sin(a)*.17-.02,-.50,.93+math.cos(a)*.17),(.05,.04,.06),mat('#F2C04A',.35,m=1),.008,(0,a,0)) for a in [i*pi/4 for i in range(8)]]
    kotak((-.86,-.42,.12),(.30,.24,.24),'#C99A62',.02,(0,0,.3)); kotak((-.84,-.40,.30),(.20,.18,.16),'#B98552',.02,(0,0,-.2)); [tabung((.62+.13*i,-.62,.06),.05,.42,'#A8784E',rot=(pi/2,0,.1),s=10) for i in range(3)]; lampu((-1.0,.1,0))
@benda((-1.0,1.0,-.55,3.35),-24)
def menara_jam():
    tanah(.88,'#E6D6B8'); kotak((0,0,.12),(.98,.98,.24),'#C9B8A4',.03); kotak((0,0,1.05),(.68,.68,1.70),CR,.03); [kotak((x,y,1.05),(.10,.10,1.72),'#E3C9A4',.015) for x in (-.33,.33) for y in (-.33,.33)]; kotak((0,0,1.93),(.84,.84,.10),'#E3C9A4',.02); kotak((0,0,2.22),(.72,.72,.52),PC,.02); kotak((0,0,2.50),(.86,.86,.07),'#E3C9A4',.02); limas((0,0,2.56),.76,.76,.62,'#7A4A86',.06); tabung((0,0,3.24),.02,.22,mat('#F2C04A',.3,m=1),s=8,b=0); bola((0,0,3.14),.05,mat('#F2C04A',.3,m=1),12)
    for r in (0,pi/2): GS.append(GS[-1]@Matrix.Rotation(r,4,'Z')); tabung((0,-.37,2.22),.215,.05,mat('#F2C04A',.35,m=1),rot=(pi/2,0,0),s=36); tabung((0,-.395,2.22),.18,.03,mat('#FFFBEF',.5,malam=('#FFE6A8',3.2)),rot=(pi/2,0,0),s=36); kotak((.03,-.415,2.26),(.02,.012,.11),'#3A2A3A',0,(0,.5,0)); kotak((-.03,-.415,2.25),(.015,.012,.15),'#3A2A3A',0,(0,-.45,0)); jendela((0,-.34,1.42),.16,.30); jendela((0,-.34,.94),.16,.30); GS.pop()
    pintu((0,-.34,.12),.26,.46,'#7A4A86'); semak((-.66,-.36,0),.14); semak((.68,-.32,0),.14,sd=5); lampu((.72,.3,0))
@benda((-1.05,1.05,-.55,3.35),-18)
def menara_taman():
    tanah(.95,'#E6D6B8'); 
    for i,(w,z,h) in enumerate(((1.12,.52,1.04),(.92,1.48,.88),(.70,2.28,.72))):
        kotak((0,0,z),(w,w*.86,h),mat('#9CC7D8',.16,cc=.6,malam=('#FFD79A',1.5)),.03); [kotak((x*w/2*.96,-w*.43,z),(.035,.03,h),PT,.005) for x in (-1,-.5,0,.5,1)]; [kotak((w/2,y*w*.40,z),(.03,.035,h),PT,.005) for y in (-1,-.33,.33,1)]; [kotak((0,0,z-h/2+h*k/3),(w+.03,w*.86+.03,.03),PT,.005) for k in (1,2)]; kotak((0,0,z+h/2),(w+.10,w*.86+.10,.07),PT,.02); r=random.Random(i); [bola((r.uniform(-.5,.5)*w,-w*.42+r.uniform(-.03,.05),z+h/2+.06),r.uniform(.07,.12),mat(['#5FA452','#7FC267'][q%2],.88),12) for q in range(8)]; [bola((w*.49,r.uniform(-.35,.35)*w,z+h/2+.06),r.uniform(.07,.11),mat('#6FB45C',.88),12) for q in range(5)]
    pohon((.05,.05,2.66),.62,'bulat',7); pintu((0,-.49,0),.34,.46,'#2F7E7A'); semak((-.75,-.3,0),.14); lampu((.80,-.2,0))
@benda((-1.2,1.2,-.6,1.95),18)
def studio():
    tanah(1.05); rumah(1.24,.90,.74,.50,LV,'#E2A63B',pt='#D8607C',cb=0,jd=2); GS.append(GS[-1]@Matrix.Translation((.0,-.30,.98))); kotak((0,0,0),(.46,.05,.34),PT,.015,(-.73,0,0)); kotak((0,-.03,.02),(.38,.04,.27),KC(),.005,(-.73,0,0)); GS.pop()
    GS.append(GS[-1]@Matrix.Translation((-.82,-.42,0))@Matrix.Rotation(.45,4,'Z')); [tabung((s*.13,.02 if s else .14,.26),.014,.56,'#8A6242',rot=(0 if s else -.35,s*.22,0),s=6,b=0) for s in (-1,0,1)]; kotak((0,-.03,.36),(.34,.025,.28),PT,.005); [bola((x,-.05,z),(.055,.01,.045),c,10) for x,z,c in ((-.07,.40,'#F2617A'),(.05,.36,'#4FC4DD'),(-.02,.30,'#FFC23E'),(.10,.43,'#6FB45C'))]; GS.pop()
    tabung((.62,-.62,.10),.07,.20,'#D8607C',s=14); [tabung((.62+.03*i,-.62,.28),.01,.22,'#B98A5E',rot=(0,.15*i,0),s=6,b=0) for i in (-1,0,1)]; semak((.80,.1,0),.16); bunga((-.2,-.72,0),.28,10,['#B98AE8','#FFD36A','#F2617A'],5)
@benda((-1.4,1.4,-.75,1.75),8)
def panggung():
    tanah(1.25,'#E6D6B8'); tabung((0,.10,.10),.86,.20,'#B9754E',s=40); tabung((0,.10,.205),.80,.02,'#E0A873',s=40,b=0); n=18
    for i in range(n+1): a=pi*i/n; x,z=math.cos(a)*.84,math.sin(a)*1.05; kotak((x,.42,.22+z),(.18,.50,.09),['#D8607C','#FFF3E0'][i%2],.015,(0,pi/2-a,0))
    v=[(math.cos(pi*i/24)*.80,.60,.2+math.sin(pi*i/24)*1.0) for i in range(25)]; jaring(v,[tuple(range(25))],'#7A2A4E'); [tabung((x,.52,.70),.05,.98,mat('#A83A5E',.8),s=10,b=0) for x in (-.66,-.55,.55,.66)]
    for i in range(9): a=pi*(i+1)/10; bola((math.cos(a)*.86,.15,.22+math.sin(a)*1.07),.035,mat('#FFF3D0',.4,malam=('#FFD27A',14,.5)),10)
    tabung((.0,.0,.46),.012,.50,'#3E3A4A',s=8,b=0); bola((0,-.02,.72),.035,'#3E3A4A',10); [kotak((x,-.72,.07),(.30,.10,.05),'#B98A5E',.015) for x in (-.62,-.18,.26,.70)]; [kotak((s*.98,-.1,.24),(.22,.20,.46),'#3E3A4A',.03) for s in (-1,1)]; [tabung((s*.98,-.21,z),r,.02,'#6A6478',rot=(pi/2,0,0),s=20,b=0) for s in (-1,1) for z,r in ((.15,.075),(.33,.05))]
@benda((-1.3,1.3,-.65,2.05),-16)
def galeri():
    tanah(1.15,'#EFE4CC'); kotak((0,.05,.10),(1.70,1.10,.20),'#E3D8C6',.03); kotak((0,.10,.52),(1.50,.88,.68),PT,.02); kotak((0,.10,.90),(1.64,1.0,.09),'#E3C9A4',.02); bola((0,.12,.98),(.46,.44,.46),mat('#5FA8A0',.35,cc=.4)); tabung((0,.12,.98),.50,.12,PT,s=36); tabung((0,.12,1.50),.055,.16,mat('#F2C04A',.3,m=1),.02,s=12); [tabung((x,-.42,.52),.052,.66,'#FFFDF6',s=14) for x in (-.62,-.36,.36,.62)]; jaring([(-.80,-.52,.90),(.80,-.52,.90),(0,-.52,1.16),(-.80,-.30,.90),(.80,-.30,.90),(0,-.30,1.16)],[(0,1,2),(3,5,4),(0,3,4,1),(0,2,5,3),(1,4,5,2)],'#F3E7D2',.015); pintu((0,-.34,.18),.30,.50,'#2F7E7A'); [kotak((x,-.36,.54),(.012,.02,.44),KC(),0) for x in ()]; [jendela((x,-.34,.56),.13,.34) for x in (-.49,.49)]; [jendela((s*.75,.10,.56),.20,.34,s*pi/2) for s in (-1,1)]; [kotak((0,-.62-.09*k,.13-.05*k),(.62,.12,.06),'#EDE3D2',.01) for k in range(3)]; [semak((s*1.0,-.25,0),.15,sd=k) for k,s in enumerate((-1,1))]
@benda((-1.35,1.35,-.65,2.15),20)
def perpustakaan():
    tanah(1.2,'#DCD9A8'); rumah(1.56,1.0,1.10,.52,'#EBC9A8','#3F7A56',lantai=2,pt='#7A4A86',cb=1,jd=3); GS.append(GS[-1]@Matrix.Translation((0,-.50,.62))); kotak((0,-.10,0),(.62,.24,.05),'#3F7A56',.01); GS.pop()
    GS.append(GS[-1]@Matrix.Translation((-.92,-.48,0))@Matrix.Rotation(-.35,4,'Z')); [kotak((.02*(i%2),0,.05+.075*i),(.36-.03*i,.25,.07),c,.012,(0,0,.18*(i-1))) for i,c in enumerate(('#D8607C','#3C4F8A','#E2A63B','#2F8F8B'))]; GS.pop()
    kotak((.0,-.56,.94),(.34,.04,.18),'#FFF3D0',.01); [kotak((s*.075,-.585,.94),(.14,.012,.12),'#7A4A86',.004,(0,s*.12,0)) for s in (-1,1)]; semak((.98,-.2,0),.16); pohon((.98,.42,0),1.1,'gugur',5); lampu((-.55,-.80,0)); bunga((.55,-.74,0),.25,9,['#FFD36A','#FFFFFF'],8)
@benda((-1.2,1.2,-.6,2.3),-10)
def observatorium():
    tanah(1.05); tabung((0,0,.12),.86,.24,'#C9B8A4',s=40); tabung((0,0,.62),.66,.86,BL,s=40); tabung((0,0,1.07),.72,.08,PT,s=40); 
    o=bola((0,0,1.10),(.62,.62,.62),mat('#E9EEF5',.35,cc=.4),36); [cincin((0,0,1.10),.62,.012,'#B7C3D2',(pi/2,0,a)) for a in (.0,.75,1.5,2.25)]; GS.append(GS[-1]@Matrix.Translation((0,-.05,1.24))@Matrix.Rotation(-.62,4,'X')); kotak((0,-.40,.10),(.26,.52,.40),'#3C4F8A',.03); tabung((0,-.72,.12),.105,.62,'#F6F2EA',rot=(pi/2,0,0),s=20); tabung((0,-1.02,.12),.135,.10,mat('#F2C04A',.35,m=1),rot=(pi/2,0,0),s=20); tabung((0,-1.075,.12),.10,.02,mat('#9BE3FF',.1,cc=1,malam=('#8FE0FF',4)),rot=(pi/2,0,0),s=20,b=0); GS.pop()
    pintu((0,-.665,.10),.26,.46,'#3C4F8A'); [jendela((math.sin(a)*.655,-math.cos(a)*.655,.66),.15,.24,a) for a in (-.75,.75,1.45,-1.45)]; semak((-.86,-.2,0),.15); semak((.88,-.1,0),.14,sd=7); bunga((.45,-.75,0),.22,8,['#FFFFFF','#B98AE8'],3)
@benda((-1.1,1.1,-.62,3.45),0)
def mercusuar():
    r=random.Random(2); [bola((r.uniform(-.75,.75),r.uniform(-.45,.35),.02),(r.uniform(.16,.30),r.uniform(.14,.24),r.uniform(.10,.20)),mat(['#A79C94','#BDB2A8','#94908C'][k%3],.9),12) for k in range(12)]; tabung((0,0,.16),.52,.28,'#C9B8A4',s=36); n=6
    for i in range(n): a=.40-.026*i; tabung((0,0,.48+.36*i),a,.36,['#F6F2EA','#D9573E'][i%2],a-.026,s=36,b=0)
    tabung((0,0,2.50),.34,.08,'#3E3A4A',s=36); [tabung((math.cos(t)*.31,math.sin(t)*.31,2.62),.01,.18,'#3E3A4A',s=6,b=0) for t in [k*pi/8 for k in range(16)]]; cincin((0,0,2.71),.31,.012,'#3E3A4A'); tabung((0,0,2.70),.17,.34,mat('#FFF3D0',.2,malam=('#FFDf8E',12,1.2)),s=24,b=0); tabung((0,0,2.98),.27,.26,'#D9573E',.02,s=36); bola((0,0,3.13),.04,mat('#F2C04A',.3,m=1),10); pintu((0,-.405,.26),.22,.42,'#2F7E7A'); jendela((0,-.355,1.18),.13,.20); jendela((0,-.305,1.92),.12,.18)
@benda((-1.35,1.35,-.75,1.75),-16)
def kafe():
    tanah(1.2,'#E6D6B8'); rumah(1.34,.90,.80,.42,PC,'#2F8F8B',pt='#D9573E',cb=1); n=9
    for i in range(n): x=-.60+1.20*(i+.5)/n; kotak((x,-.60,.60),(1.20/n+.002,.36,.03),['#D9573E','#FFF8EA'][i%2],.004,(.42,0,0))
    for x,y in ((-.72,-.78),(.62,-.80)):
        tabung((x,y,.24),.16,.025,PT,s=20); tabung((x,y,.12),.015,.24,'#3E3A4A',s=8,b=0); tabung((x,y,.48),.012,.50,'#8A6242',s=8,b=0); tabung((x,y,.72),.30,.12,'#F2B84A',.02,s=10,b=0); [tabung((x+s*.23,y+.02,.10),.075,.04,'#D9573E',s=14) for s in (-1,1)]; tabung((x+.05,y-.04,.27),.025,.04,PT,s=10,b=0)
    kotak((0,-.47,.98),(.36,.03,.16),'#5A2E24',.02); tabung((0,-.50,.98),.05,.02,PT,rot=(pi/2,0,0),s=16,b=0); semak((1.0,.1,0),.15); lampu((-1.05,.05,0))
@benda((-1.3,1.3,-.75,1.65),0)
def air_mancur():
    tanah(1.2,'#EBDCC0'); [cincin((0,0,.035),r,.012,'#D6C3A2',s=(1,.86,1)) for r in (1.02,1.08)]; tabung((0,0,.13),.72,.24,'#E9E1D4',s=48,b=.03); tabung((0,0,.225),.62,.08,mat('#5CC9DE',.08,cc=1,malam=('#46C8E8',1.0)),s=48,b=0); cincin((0,0,.25),.67,.05,PT); tabung((0,0,.44),.09,.50,'#E9E1D4',.07,s=20); tabung((0,0,.70),.16,.10,'#E9E1D4',.36,s=36); tabung((0,0,.752),.31,.02,mat('#7FDDEC',.08,cc=1,malam=('#46C8E8',1.0)),s=36,b=0); tabung((0,0,.90),.05,.30,'#E9E1D4',.04,s=16); tabung((0,0,1.05),.07,.06,'#E9E1D4',.17,s=28); bola((0,0,1.14),.07,mat('#F2C04A',.3,m=1),14)
    AIR=mat('#D6F6FF',.05,cc=1,al=.62,malam=('#9BE8FF',.6))
    for i in range(10):
        a=i*pi/5
        for k in range(7): t=k/6; q=.30+.26*t; bola((math.cos(a)*q,math.sin(a)*q,.74-.50*t*t),.016+.008*(k%2),AIR,8)
    for i in range(7):
        a=i*2*pi/7
        for k in range(5): t=k/4; q=.15+.13*t; bola((math.cos(a)*q,math.sin(a)*q,1.08-.32*t*t),.013,AIR,8)
    for a in (.6,2.5,3.8,5.6): GS.append(GS[-1]@Matrix.Translation((math.cos(a)*1.0,math.sin(a)*.82,0))@Matrix.Rotation(a+pi/2,4,'Z')); kotak((0,0,.13),(.34,.12,.035),'#B98A5E',.01); [kotak((s*.13,0,.06),(.03,.10,.12),'#3E3A4A',.005) for s in (-1,1)]; GS.pop()
    lampu((-1.0,-.38,0)); lampu((1.0,-.38,0))
@benda((-1.5,1.5,-.7,3.05),0)
def bianglala():
    tanah(1.3,'#EBDCC0'); [tabung((s*.34,y,.82),.045,1.78,PT,rot=(0,-s*.40,0),s=12) for s in (-1,1) for y in (-.20,.20)]; tabung((0,0,1.62),.09,.52,'#D8607C',rot=(pi/2,0,0),s=20); kotak((0,-.05,.09),(1.30,.72,.14),'#D8607C',.03); kotak((0,-.44,.20),(.56,.05,.20),'#FFF3D0',.02); kotak((1.02,-.30,.26),(.32,.32,.52),'#FFF3D0',.02); limas((1.02,-.30,.54),.34,.34,.22,'#7A4A86',.05); jendela((1.02,-.46,.32),.16,.16,palang=0); lampu((-1.08,-.25,0)); semak((-.95,.2,0),.14)
@benda((-1.45,1.45,-1.45,1.45))
def bianglala_roda():
    for y in (-.13,.13): cincin((0,y,0),1.22,.022,PT,(pi/2,0,0)); cincin((0,y,0),.82,.014,'#F6B7C8',(pi/2,0,0)); [tabung((math.sin(i*pi/4)*.61,y,math.cos(i*pi/4)*.61),.013,1.22,PT,rot=(0,i*pi/4,0),s=6,b=0) for i in range(8)]
    for i in range(16): a=i*pi/8; bola((math.sin(a)*1.22,-.16,math.cos(a)*1.22),.030,mat('#FFF3D0',.4,malam=(['#FFD27A','#FF8FB4','#8FE8FF'][i%3],12,.5)),10)
    [tabung((math.sin(i*pi/4)*1.22,0,math.cos(i*pi/4)*1.22),.014,.30,'#D8607C',rot=(pi/2,0,0),s=8,b=0) for i in range(8)]; tabung((0,-.18,0),.11,.05,mat('#F2C04A',.3,m=1),rot=(pi/2,0,0),s=24)
@benda((-1.35,1.35,-.72,1.35),14)
def pasar():
    tanah(1.2,'#E6D6B8')
    for j,(x,y,c) in enumerate(((-.60,.22,'#D9573E'),(.58,.28,'#2F8F8B'),(.02,-.42,'#E2A63B'))):
        GS.append(GS[-1]@Matrix.Translation((x,y,0))); kotak((0,-.05,.20),(.72,.36,.05),'#B98A5E',.01); kotak((0,-.05,.10),(.66,.30,.20),'#D9B07E',.01); [tabung((sx*.36,sy*.24,.40),.018,.80,'#8A6242',s=8,b=0) for sx in (-1,1) for sy in (-1,1)]; [kotak((-.36+.72*(i+.5)/7,-.02,.82),(.72/7+.002,.62,.03),[c,'#FFF8EA'][i%2],.004,(.26,0,0)) for i in range(7)]; r=random.Random(j); [bola((-.28+.093*i,-.10+.10*(q%2),.255),.040,mat([['#E8503C','#F2A63B','#8CC152'],['#8E5BC9','#F2617A','#FFD36A'],['#F28C3B','#6FB45C','#E8503C']][j][(i//2)%3],.5),10) for q in range(2) for i in range(7)]; GS.pop()
    kotak((-.95,-.42,.10),(.26,.20,.20),'#C99A62',.015,(0,0,.4)); [bola((-.95+.06*i,-.42,.23),.05,mat('#E8503C',.5),10) for i in (-1,0,1)]; tabung((.95,-.42,.13),.12,.26,'#B07A4A',s=16); lampu((1.08,.1,0)); lampu((-1.10,.25,0))
@benda((-1.15,1.15,-.62,1.95),-20)
def roti():
    tanah(1.0,'#E6D6B8'); rumah(1.10,.90,.78,.56,'#FBE3B8','#B9654A',pt='#5A2E24',cb=1); n=7
    for i in range(n): x=-.50+1.0*(i+.5)/n; kotak((x,-.58,.62),(1.0/n+.002,.30,.03),['#F2B84A','#FFF8EA'][i%2],.004,(.42,0,0))
    GS.append(GS[-1]@Matrix.Translation((0,-.50,1.08))); [bola((-.17+.085*i,0,.02*math.sin(i*.8)),(.062,.055,.075-.010*abs(i-2)),mat('#D98F45',.6),14,(0,-.35+.17*i,0)) for i in range(5)]; GS.pop(); kotak((.66,-.56,.18),(.34,.20,.05),'#B98A5E',.01); [tabung((.66+s*.14,-.56,.08),.012,.16,'#8A6242',s=6,b=0) for s in (-1,1)]; [bola((.56+.10*i,-.56,.235),(.05,.035,.035),mat('#D98F45',.6),10) for i in range(3)]; semak((-.78,-.3,0),.14); lampu((-.82,.2,0))
@benda((-1.65,1.65,-.8,2.35),16)
def vila():
    tanah(1.5); rumah(1.30,.98,1.12,.50,PT,'#D9694A',lantai=2,pt='#3C4F8A',cb=1); GS.append(GS[-1]@Matrix.Translation((-.90,.05,0))); kotak((0,0,.80),(.58,.62,1.60),MN,.025); limas((0,0,1.60),.58,.62,.50,'#D9694A'); [jendela((0,-.31,z),.18,.26) for z in (.44,1.16)]; jendela((-.29,0,1.16),.18,.26,-pi/2); GS.pop(); GS.append(GS[-1]@Matrix.Translation((.92,-.02,0))); kotak((0,0,.34),(.62,.80,.68),PC,.025); kotak((0,0,.70),(.72,.90,.06),PT,.015); [tabung((x,-.42,.82),.012,.20,'#8A6242',s=6,b=0) for x in (-.3,-.1,.1,.3)]; kotak((0,-.42,.92),(.66,.02,.02),'#8A6242',0); jendela((0,-.40,.38),.28,.26); semak((.05,.05,.70),.13); GS.pop()
    [kotak((-.10+.02*i,-.72-.16*i,.02),(.26,.12,.03),'#D8CDBC',.01) for i in range(3)]; [semak((x,-.70,0),.11,sd=k) for k,x in enumerate((-.62,-.86,.52,.80))]; bunga((-.75,-.88,0),.28,11,['#F2617A','#FFFFFF','#FFD36A'],6); pohon((1.32,.35,0),1.1,'sakura',2)
@benda((-1.2,1.2,-.62,1.55),-14)
def rumah_kaca():
    tanah(1.1); G=mat('#CFF0EA',.06,cc=1,al=.34,malam=('#C8FFD8',.55)); w,d,h=1.36,.90,.58; kotak((0,0,.07),(w+.06,d+.06,.14),'#C9B8A4',.02); kotak((0,0,.14+h/2),(w,d,h),G,0); jaring([(-w/2,-d/2,.72),(-w/2,d/2,.72),(-w/2,0,1.10),(w/2,-d/2,.72),(w/2,d/2,.72),(w/2,0,1.10)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],G); R=PT
    for i in range(6):
        x=-w/2+w*i/5; [kotak((x,s*d/2,.43),(.028,.028,h),R,0) for s in (-1,1)]; L=math.hypot(.38,d/2); t=math.atan2(.38,d/2); [kotak((x,s*d/4,.91),(.028,L,.028),R,0,(-s*t,0,0)) for s in (-1,1)]
    [kotak((0,y,z),(w,.03,.03),R,0) for y,z in ((-d/2,.72),(d/2,.72),(0,1.10),(-d/2,.43))]; r=random.Random(5); [bola((r.uniform(-.55,.55),r.uniform(-.28,.28),r.uniform(.22,.50)),r.uniform(.08,.15),mat(['#5FA452','#7FC267','#4E9A5E'][k%3],.85),12) for k in range(16)]; [bola((r.uniform(-.55,.55),-.30,r.uniform(.25,.5)),.035,mat(['#F2617A','#FFD36A','#B98AE8'][k%3],.6),8) for k in range(10)]; [tabung((x,-.62,.08),.075,.15,'#C9704A',.06,s=14) for x in (-.45,-.2,.35)]; [semak((x,-.62,.13),.08,sd=k,n=3) for k,x in enumerate((-.45,-.2,.35))]; lampu((.95,-.25,0))
@benda((-1.25,1.25,-.72,1.6),12)
def gazebo():
    tanah(1.15,'#F1E8D2'); [cincin((-.45,-.35,.04),r,.012,'#DCCFB4') for r in (.16,.23,.30,.37)]; bola((-.45,-.35,.06),(.11,.09,.10),mat('#8E8A90',.9),12); bola((-.62,-.52,.04),(.06,.05,.05),mat('#A5A0A6',.9),10); GS.append(GS[-1]@Matrix.Translation((.28,.18,0))); tabung((0,0,.08),.62,.16,'#C99A6E',s=6,b=.02,halus=False); [tabung((math.cos(a)*.50,math.sin(a)*.50,.50),.030,.74,'#9A5E3E',s=10,b=0) for a in [k*pi/3 for k in range(6)]]; tabung((0,0,1.02),.78,.34,'#3F7A56',.10,s=6,b=.02,halus=False); tabung((0,0,1.26),.16,.16,'#3F7A56',.02,s=6,b=.01,halus=False); kotak((0,.12,.24),(.52,.16,.05),'#E3B98C',.01); bola((0,-.1,.62+.16),.075,mat('#FFE3A8',.5,malam=('#FFC46B',9,.4)),14); GS.pop(); pohon((-.72,.45,0),1.1,'gugur',9); semak((.95,-.40,0),.13); [tabung((-1.0+.05*k,.05+.03*(k%2),.32),.015,.64,'#7FB35A',s=6,b=0) for k in range(5)]
@benda((-1.4,1.4,-.75,1.7),-12)
def pemandian():
    tanah(1.25,'#D8D2B8'); tabung((-.30,-.28,.05),.62,.10,'#A79C94',s=36); o=tabung((-.30,-.28,.085),.54,.05,mat('#7FD6D2',.08,cc=1,malam=('#6FE0D8',.8)),s=36,b=0); r=random.Random(8); [bola((-.30+math.cos(a)*.60,-.28+math.sin(a)*.60,.08),(r.uniform(.08,.13),r.uniform(.07,.11),r.uniform(.06,.11)),mat(['#8E8A90','#A5A0A6','#B9B2AC'][k%3],.9),10) for k,a in enumerate([i*pi/7 for i in range(14)])]
    GS.append(GS[-1]@Matrix.Translation((.40,.42,0))); kotak((0,0,.10),(1.20,.80,.20),'#9A6A48',.02); kotak((0,.06,.46),(.98,.58,.56),'#F3E3C6',.015); [kotak((x,-.24,.46),(.03,.03,.56),'#7A4A30',0) for x in (-.48,-.16,.16,.48)]; [kotak((x,-.235,.44),(.27,.02,.42),mat('#FFF6E2',.6,malam=('#FFCf86',2.6)),0) for x in (-.32,.0,.32)]; limas((0,.03,.78),1.10,.74,.44,'#4A5570',.16); kotak((0,.03,1.24),(.30,.09,.07),'#4A5570',.02); GS.pop(); tabung((-.95,.25,.28),.012,.56,'#7A4A30',s=8,b=0); bola((-.95,.25,.58),(.075,.075,.10),mat('#FFE3A8',.5,malam=('#FF9E5A',8,.35)),14); pohon((-.75,.52,0),1.05,'sakura',4); semak((1.02,-.30,0),.14); [tabung((.62+.07*k,-.55,.07),.045,.10,'#D8CDBC',s=12) for k in range(3)]
@benda((-1.4,1.4,-.72,1.85),10)
def pendopo():
    tanah(1.25,'#E3D9B8'); kotak((0,0,.07),(1.90,1.30,.14),'#D8CDBC',.02); kotak((0,0,.17),(1.66,1.08,.08),'#C99A6E',.015); [kotak((x,y,.52),(.075,.075,.66),'#8A4B2E',.008) for x in (-.66,-.24,.24,.66) for y in (-.40,.40)]; a=mat('#B5532F',.75)
    def trap(z0,z1,w0,d0,w1,d1): jaring([(-w0,-d0,z0),(w0,-d0,z0),(w0,d0,z0),(-w0,d0,z0),(-w1,-d1,z1),(w1,-d1,z1),(w1,d1,z1),(-w1,d1,z1)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],a,.02)
    trap(.82,1.02,1.02,.74,.56,.36); trap(1.02,1.46,.54,.34,.26,.03); kotak((0,0,1.47),(.60,.07,.07),'#E9B27A',.02); [kotak((s*.30,0,1.52),(.05,.06,.12),'#E9B27A',.015,(0,s*.4,0)) for s in (-1,1)]; [bola((x,-.2,.66),.05,mat('#FFE3A8',.5,malam=('#FFC46B',10,.4)),12) for x in (-.45,0,.45)]; kotak((0,.0,.225),(1.1,.6,.02),'#D8607C',.005); [kotak((0,-.74-.10*k,.10-.045*k),(.5,.12,.05),'#EDE3D2',.01) for k in range(2)]; semak((-1.08,-.25,0),.14); bunga((1.05,-.40,0),.2,9,['#FFFFFF','#FFE08A'],4); pohon((1.08,.45,0),1.0,'bulat',6)
@benda((-1.4,1.4,-.7,2.55),0)
def pohon_harapan():
    tanah(1.25,'#A9CF7A'); tabung((0,0,.52),.19,1.05,'#7A5236',.13,s=14); [tabung((math.cos(a)*.20,math.sin(a)*.18,.07),.07,.36,'#7A5236',.02,rot=(math.sin(a)*-1.2,math.cos(a)*1.2,0),s=8,b=0) for a in [k*pi/3 for k in range(6)]]; [tabung((s*.24,.0,1.12),.065,.66,'#7A5236',.04,rot=(0,s*.72,0),s=10,b=0) for s in (-1,1)]; r=random.Random(11)
    for k in range(26): a=r.uniform(0,2*pi); q=math.sqrt(r.random())*.92; z=1.62+(1-q)*.55+r.uniform(-.14,.14); bola((math.cos(a)*q,math.sin(a)*q*.72,z),r.uniform(.20,.32),mat(['#F3A6BE','#F8BDCF','#FFD3DF','#EE93B0'][k%4],.88),16)
    for k in range(11): a=k*2*pi/11+.2; q=.55+.35*(k%2); x,y=math.cos(a)*q,-abs(math.sin(a))*q*.7-.05; z=1.18-.18*(k%3); tabung((x,y,z+.20),.005,.34,'#8A6242',s=5,b=0); bola((x,y,z),(.062,.062,.080),mat(['#FFE3A8','#FFC9A0','#FFF0C8'][k%3],.5,malam=(['#FFC46B','#FF9E5A','#FFE08A'][k%3],10,.6)),12); tabung((x,y,z-.075),.03,.02,'#B5532F',s=10,b=0)
    cincin((0,0,.13),.52,.055,'#D8CDBC'); bunga((-.6,-.62,0),.3,10,['#FFFFFF','#F8BDCF'],9); bunga((.7,-.5,0),.26,8,['#FFD36A','#FFFFFF'],10)
@benda((-1.3,1.3,-.68,2.6),0)
def gerbang():
    tanah(1.15,'#EFE4CC'); [kotak((0,-.62-.0*k+.12*k,.04+.05*k),(1.30-.12*k,.20,.09),'#E3D8C6',.015) for k in range(4)]; kotak((0,.12,.14),(1.60,.86,.26),'#E9E1D4',.03); [tabung((s*.58,.10,1.0),.10,1.50,'#FFFDF6',.085,s=20) for s in (-1,1)]; [kotak((s*.58,.10,.32),(.30,.30,.14),'#E3C9A4',.02) for s in (-1,1)]; [kotak((s*.58,.10,1.76),(.28,.28,.10),'#E3C9A4',.02) for s in (-1,1)]; n=16
    for i in range(n+1): a=pi*i/n; kotak((math.cos(a)*.58,.10,1.80+math.sin(a)*.50),(.135,.20,.17),['#FFFDF6','#F6E3BE'][i%2],.015,(0,pi/2-a,0))
    tabung((0,.10,1.62),.24,.04,mat('#FFF1C4',.2,malam=('#FFE08A',6),cc=.5),rot=(pi/2,0,0),s=32); cincin((0,.10,1.62),.27,.028,mat('#F2C04A',.3,m=1),(pi/2,0,0)); [kotak((math.sin(a)*.40,.10,1.62+math.cos(a)*.40),(.03,.03,.16),mat('#F2C04A',.3,m=1),0,(0,a,0)) for a in [k*pi/4 for k in range(8)]]; bola((0,.10,2.40),.07,mat('#F2C04A',.3,m=1),14); [lampu((s*.95,-.30,0),.5) for s in (-1,1)]; [semak((s*.92,.30,0),.17,sd=k,c='#6FB45C') for k,s in enumerate((-1,1))]; bunga((-.75,-.52,0),.18,7,['#FFFFFF','#FFE08A'],1); bunga((.75,-.52,0),.18,7,['#FFFFFF','#FFE08A'],2)
# ================= PERABOT KOTA =================
@benda((-.95,.95,-.55,1.55),-20)
def pondok_a(): tanah(.80); rumah(.92,.76,.60,.42,CR,'#D9694A',pt='#2F7E7A'); semak((-.62,-.25,0),.12); bunga((.35,-.55,0),.2,7,['#F2617A','#FFFFFF'],1)
@benda((-.95,.95,-.55,1.55),22)
def pondok_b(): tanah(.80); rumah(.92,.76,.60,.42,BL,'#7A4A86',pt='#E2A63B'); semak((.62,-.22,0),.12,sd=4); bunga((-.35,-.55,0),.2,7,['#FFD36A','#FFFFFF'],2)
@benda((-.95,.95,-.55,1.75),-14)
def pondok_c(): tanah(.80); rumah(.84,.76,.92,.40,MN,'#D8607C',lantai=2,pt='#8A4B2E'); semak((-.60,-.25,0),.12,sd=6); lampu((.62,-.30,0),.5)
@benda((-.62,.62,-.34,1.34))
def pohon_a(): pohon((0,0,0),1.05,'bulat',1)
@benda((-.62,.62,-.34,1.66))
def pohon_b(): pohon((0,0,0),1.05,'cemara',1)
@benda((-.62,.62,-.34,1.34))
def pohon_c(): pohon((0,0,0),1.05,'sakura',3)
@benda((-.62,.62,-.34,1.34))
def pohon_d(): pohon((0,0,0),1.05,'gugur',4)
@benda((-.22,.22,-.12,.85))
def lampu_a(): lampu((0,0,0),.66)
@benda((-.42,.42,-.22,.42),14)
def bangku(): kotak((0,0,.14),(.50,.16,.03),'#B98A5E',.008); kotak((0,.09,.26),(.50,.03,.12),'#B98A5E',.008,(-.2,0,0)); [kotak((s*.20,.02,.08),(.03,.16,.15),'#3E3A4A',.005) for s in (-1,1)]
@benda((-1.0,1.0,-.55,.75),-34)
def jembatan():
    n=11
    for i in range(n): x=-.80+1.60*(i+.5)/n; z=.05+.26*math.sin(pi*(i+.5)/n); t=math.cos(pi*(i+.5)/n)*.46; kotak((x,0,z),(.165,.56,.05),['#C99A6E','#B98A5E'][i%2],.008,(0,-t,0))
    for s in (-1,1):
        for i in range(5): x=-.72+.36*i; z=.05+.26*math.sin(pi*(x+.8)/1.6); tabung((x,s*.27,z+.14),.020,.28,'#8A4B2E',s=8,b=0)
        for i in range(8): x=-.63+.18*i; z=.05+.26*math.sin(pi*(x+.8)/1.6)+.28; kotak((x,s*.27,z),(.19,.03,.03),'#8A4B2E',.004,(0,-math.cos(pi*(x+.8)/1.6)*.46,0))
@benda((-.75,.75,-.45,.50),8)
def kebun():
    kotak((0,0,.02),(1.20,.74,.06),'#9A6A48',.02)
    for j in range(3):
        for i in range(6): x,y=-.46+.184*i,-.24+.24*j; bola((x,y,.10),(.062,.062,.055),mat([['#6FB45C','#7FC267'],['#E8703C','#F28C3B'],['#8CC152','#A5D66B']][j][i%2],.7),10); 
    [tabung((x,y,.10),.012,.22,PT,s=6,b=0) for x in (-.62,-.31,0,.31,.62) for y in (-.40,.40)]; [kotak((0,y,.15),(1.26,.015,.025),PT,0) for y in (-.40,.40)]
@benda((-.62,.62,-.35,.95),-20)
def perahu():
    v=[]; n=12
    for i in range(n+1): t=i/n*2-1; w=.20*(1-abs(t)**2.4); v+=[(t*.46,-w,.13+.07*t*t),(t*.44,-w*.55,-.02),(t*.44,w*.55,-.02),(t*.46,w,.13+.07*t*t)]
    f=[(i*4+k,i*4+k+1,i*4+k+5,i*4+k+4) for i in range(n) for k in range(3)]; o=jaring(v,f,mat('#B5532F',.6)); d=o.modifiers.new('s','SOLIDIFY'); d.thickness=.03; kotak((0,0,.10),(.09,.34,.025),'#E3B98C',.005); tabung((.03,0,.45),.013,.78,'#8A6242',s=8,b=0); jaring([(.05,0,.80),(.05,0,.20),(.42,.02,.22)],[(0,1,2)],mat('#FFF8EA',.8)); jaring([(.01,0,.74),(.01,0,.22),(-.30,.02,.24)],[(0,1,2)],mat('#F2B84A',.8))
@benda((-.70,.70,-.40,1.45))
def balon():
    n=16; 
    for i in range(n):
        a0,a1=2*pi*i/n,2*pi*(i+1)/n; v=[]; m=14
        for k in range(m+1): t=k/m; r=.56*math.sin(pi*min(1,.06+t*.94))**.72*(1 if t>.45 else .30+.70*(t/.45)**.75) if k else .10; z=.12+1.12*t; v+=[(math.cos(a0)*r,math.sin(a0)*r,z),(math.cos(a1)*r,math.sin(a1)*r,z)]
        jaring(v,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(m)],mat(['#F2617A','#FFF3E0','#F2B84A','#FFF3E0'][i%4],.6,malam=(['#FF7A8A','#FFE6B8','#FFC46B','#FFE6B8'][i%4],.75)),halus=True)
    kotak((0,0,-.18),(.22,.22,.17),'#B98A5E',.02); cincin((0,0,-.09),.13,.018,'#8A6242'); [tabung((sx*.09,sy*.09,.02),.006,.26,'#8A6242',s=5,b=0) for sx in (-1,1) for sy in (-1,1)]
@benda((-.52,.52,-.32,.50),0)
def bunga_a(): semak((0,.05,0),.13,'#6FB45C',5,2); bunga((0,-.04,.04),.26,16,['#F2617A','#FF9CB0','#FFFFFF'],1,.13)
@benda((-.52,.52,-.32,.50),0)
def bunga_b(): semak((0,.05,0),.13,'#5FA452',5,3); bunga((0,-.04,.04),.26,16,['#FFD36A','#FFF1B0','#F2A63B'],2,.13)
@benda((-.52,.52,-.32,.50),0)
def bunga_c(): semak((0,.05,0),.13,'#6FB45C',5,4); bunga((0,-.04,.04),.26,16,['#B98AE8','#8FB4FF','#FFFFFF'],3,.13)
@benda((-.55,.55,-.32,.66),-24)
def domba():
    r=random.Random(1); [bola((r.uniform(-.12,.12),r.uniform(-.06,.06),.20+r.uniform(-.04,.06)),r.uniform(.07,.10),mat('#FFFDF6',.95),12) for _ in range(12)]; bola((.21,-.02,.24),(.065,.055,.07),'#4A3E44',14); bola((.20,-.02,.31),.05,mat('#FFFDF6',.95),10); [tabung((x,y,.06),.016,.12,'#4A3E44',s=6,b=0) for x in (-.09,.10) for y in (-.05,.05)]
@benda((-.66,.66,-.38,1.10),10)
def sumur(): tabung((0,0,.13),.22,.26,'#C9B8A4',s=20); tabung((0,0,.255),.17,.02,'#3E6E86',s=20,b=0); [kotak((s*.21,0,.40),(.04,.04,.62),'#8A6242',.005) for s in (-1,1)]; atap.dd=mat('#B98A5E'); atap((0,0,.66),.46,.30,.18,'#D9694A',.05,.04)
@benda((-1.6,1.6,-.5,.95))
def awan_a(): r=random.Random(3); [bola((x,y,z),s,mat('#FFFFFF',1),24) for x,y,z,s in [(-.95,0,.12,.30),(-.5,.1,.28,.44),(0,0,.36,.52),(.5,.05,.26,.42),(.95,0,.10,.28),(.2,-.2,.08,.36),(-.3,-.2,.06,.34)]]
@benda((-1.3,1.3,-.4,.75))
def awan_b(): [bola((x,y,z),s,mat('#FFFFFF',1),24) for x,y,z,s in [(-.7,0,.08,.24),(-.3,.1,.20,.36),(.15,0,.24,.38),(.6,.05,.10,.26),(.0,-.2,.04,.28)]]

# ================= TANAH =================
# Lereng bukit di tepi sungai. Tiap petak bangunan diratakan, lalu dihubungkan jalan setapak.
def rom(P,k=8):
    o=[]; Q=[P[0]]+P+[P[-1]]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for t in range(k): t/=k; o.append(tuple(.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t**3) for q in (0,1)))
    return o+[P[-1]]
SUNGAI=rom([(11.6,13.5),(9.9,10.2),(9.6,7.4),(7.6,5.4),(7.2,3.0),(5.2,1.0),(3.2,-.6),(.6,-1.35),(-2.2,-1.9),(-5.0,-2.1),(-7.6,-2.9),(-10.2,-3.3)],6)
LETAK={'gerbang':(.4,9.2),'observatorium':(4.6,8.3),'kincir':(-7.6,8.0),'vila':(-3.6,8.0),'perpustakaan':(-5.9,5.3),'galeri':(-1.9,5.8),'menara_jam':(1.4,5.7),'menara_taman':(4.2,5.2),'rumah_pohon':(-10.0,5.0),'pohon_harapan':(-8.3,2.6),'kafe':(-5.0,2.5),'air_mancur':(-1.7,2.5),'roti':(1.2,2.7),'pasar':(3.9,2.6),'mercusuar':(-11.0,.3),'pemandian':(-7.9,-.3),'panggung':(-4.6,-.1),'studio':(-1.5,-.1),'bianglala':(9.6,3.4),'bengkel':(7.4,.4),'rumah_kaca':(4.5,-1.9),'pendopo':(1.5,-3.3),'kolam':(10.3,-.5),'gazebo':(7.7,-2.7)}
def jarak_s(x,y):
    m=9; w=.5
    for i,((a,b),(c,d)) in enumerate(zip(SUNGAI,SUNGAI[1:])):
        if abs((a+c)/2-x)>4 or abs((b+d)/2-y)>4: continue
        L=(c-a)**2+(d-b)**2; t=max(0,min(1,((x-a)*(c-a)+(y-b)*(d-b))/L)); q=math.hypot(x-a-t*(c-a),y-b-t*(d-b)); u=(i+t)/(len(SUNGAI)-1); lb=.34+.24*u+.05*math.sin(u*23)
        if q-lb<m-w: m=q; w=lb
    dn=math.hypot((x+11.0)/3.0,(y+3.7)/1.5); return min(m-w,(dn-1)*1.5)
hl=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
def tinggi0(x,y):
    s=jarak_s(x,y); ln=hl(.8,10.2,y)*3.0*(1-.72*hl(5.6,9.0,x)); h=.10+ln+.9*math.exp(-((x+7.8)**2/8+(y-9.2)**2/5))+.55*math.exp(-((x-.2)**2/7+(y-9.8)**2/3))+.7*math.exp(-((x-4.6)**2/3.2+(y-8.9)**2/3))+.9*math.exp(-((x-13)**2/6+(y-7)**2/14))+.16*noise.noise((x*.42,y*.42,3)); h-=2.6*hl(10.6,14.5,y)
    return h*hl(-.05,2.0,s+.10)-.36*hl(.22,-.25,s)
TP={n:tinggi0(x,y) for n,(x,y) in LETAK.items()}
def tinggi(x,y):
    h=tinggi0(x,y)
    for n,(a,b) in LETAK.items():
        q=math.hypot(x-a,(y-b)/.9)
        if q<1.75: h=h+(TP[n]-h)*hl(1.75,.95,q)
    return h
JALAN=[['kincir','vila','gerbang','observatorium'],['rumah_pohon','perpustakaan','galeri','menara_jam','menara_taman'],['pohon_harapan','kafe','air_mancur','roti','pasar'],['mercusuar','pemandian','panggung','studio'],['vila','perpustakaan','kafe','panggung'],['gerbang','menara_jam','roti'],['galeri','air_mancur','studio'],['rumah_pohon','pohon_harapan','pemandian'],['bianglala','bengkel','rumah_kaca','pendopo'],['bianglala','kolam','gazebo','rumah_kaca']]
RUAS=[(LETAK[a],LETAK[b]) for J in JALAN for a,b in zip(J,J[1:])]+[((-1.5,-.1),(-.6,-1.55)),((-.6,-1.55),(1.5,-3.3)),((3.9,2.6),(6.25,1.95)),((6.25,1.95),(7.4,.4))]
def jarak_j(x,y):
    m=9
    for k,((a,b),(c,d)) in enumerate(RUAS):
        if x<min(a,c)-1.2 or x>max(a,c)+1.2 or y<min(b,d)-1.2 or y>max(b,d)+1.2: continue
        L=(c-a)**2+(d-b)**2; t=max(0,min(1,((x-a)*(c-a)+(y-b)*(d-b))/L)); bl=(.34*math.sin(t*pi)+.10*math.sin(t*3*pi))*(1 if k%2 else -1); q=math.hypot(x-a-t*(c-a)+bl*(d-b)/math.sqrt(L),y-b-t*(d-b)-bl*(c-a)/math.sqrt(L)); m=min(m,q)
    return m
def jarak_p(x,y): return min(math.hypot(x-a,(y-b)/.86) for a,b in LETAK.values())
def dasar():
    nx,ny=330,250; X0,X1,Y0,Y1=-13.4,13.4,-7.0,15.0; v=[]; kol=[]; C=[lin(c) for c in ('#A9C478','#86AE5E','#C6CC84','#5E8F54')]; cm=lambda a,b,t:[p*(1-t)+q*t for p,q in zip(a,b)]
    for j in range(ny+1):
        for i in range(nx+1):
            x=X0+(X1-X0)*i/nx; y=Y0+(Y1-Y0)*j/ny; z=tinggi(x,y); s=jarak_s(x,y); p=jarak_p(x,y); jl=jarak_j(x,y); n=noise.noise((x*.40,y*.40,0))*.5+.5; n1=noise.noise((x*1.1,y*1.5,5))*.5+.5; n2=noise.noise((x*3.4,y*3.4,7))*.5+.5
            c=cm(C[1],C[0],hl(.30,.70,n)); c=cm(c,C[2],hl(.55,.85,n1)*.55); c=cm(c,C[3],hl(.60,.20,n)*.40+.18*n2); c=cm(c,lin('#93B78E'),hl(8,14,y)*.45)
            a=max(.92*hl(.17,.07,jl+.09*(n2-.5)),.62*hl(.92,.62,p+.18*(n2-.5)),hl(.30,.04,s+.10*(n2-.5))); c=cm(c,cm(lin('#DCC493'),lin('#C9AE7C'),n2),a); v.append((x,y,z)); kol.append((*c,1))
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]; me=bpy.data.meshes.new('t'); me.from_pydata(v,[],f); at=me.color_attributes.new('W','FLOAT_COLOR','POINT'); at.data.foreach_set('color',[q for k in kol for q in k]); o=bpy.data.objects.new('t',me); sc.collection.objects.link(o)
    m=bpy.data.materials.new('tanah'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.95; q=t.nodes.new('ShaderNodeVertexColor'); q.layer_name='W'; t.links.new(q.outputs[0],b.inputs['Base Color']); tambah(o,m,True)
    air=mat('#4FAFC4',.12,cc=.5); x=air.node_tree; bs=x.nodes['Principled BSDF']; ns=x.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=2.2; rp=x.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color=(*lin('#3D9DB8'),1); rp.color_ramp.elements[1].color=(*lin('#7FCFD6'),1); rp.color_ramp.elements[0].position=.35; rp.color_ramp.elements[1].position=.68; x.links.new(ns.outputs[0],rp.inputs[0]); x.links.new(rp.outputs[0],bs.inputs['Base Color']); bp=x.nodes.new('ShaderNodeBump'); n2=x.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=9; bp.inputs['Strength'].default_value=.12; x.links.new(n2.outputs[0],bp.inputs['Height']); x.links.new(bp.outputs[0],bs.inputs['Normal']); kotak((0,3.5,-.17),(27,21,.04),air,0)
    r=random.Random(5); MR=[mat(c,.95) for c in ('#BFDC86','#A3CC74','#D6E49A','#86B463','#B2D480')]; TF=[]
    def cetak(f):   # satu benda dibuat sekali, lalu dipakai berulang tanpa membebani memori
        n0=len(BR); f(); L=BR[n0:]; del BR[n0:]; bpy.ops.object.select_all(action='DESELECT'); [x.select_set(True) for x in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.convert(target='MESH')
        if len(L)>1: bpy.ops.object.join()
        q=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); me=q.data; bpy.data.objects.remove(q); return me
    PH=[cetak(lambda k=k:pohon((0,0,0),1,'cemara',k)) for k in range(2)]+[cetak(lambda k=k:pohon((0,0,0),1,'bulat',k)) for k in (1,2,3)]
    BT=[cetak(lambda k=k:[bola((random.Random(k*9+q).uniform(-.12,.12),random.Random(k*7+q).uniform(-.08,.08),.02),(.11-.02*q,.09-.015*q,.08-.015*q),mat(['#B9B2AC','#A39C98','#C9C2B8'][q],.9),10) for q in range(3)]) for k in range(4)]
    AL=[cetak(lambda k=k:[tabung((random.Random(k*9+q).uniform(-.09,.09),random.Random(k*5+q).uniform(-.05,.05),.17),.012,.28+.03*q,['#7FA858','#94B865'][q%2],.003,s=5,b=0,rot=(.05*(q-3),.07*(q%4-1.5),0)) for q in range(6)]) for k in range(3)]
    PK=cetak(lambda:tabung((0,0,.10),.022,.24,'#A8784E',s=7,b=0)); LL=cetak(lambda:[tabung((0,0,0),.13,.02,'#6FA65A',s=16,b=0),bola((.05,0,.035),(.05,.05,.04),mat('#F8BDCF',.6),10)])
    for q in range(5):   # rumpun rumput
        vv=[]; ff=[]
        for k in range(6): a=r.uniform(0,2*pi); d=r.uniform(0,.05); h=r.uniform(.07,.15); lx,ly=math.cos(a),math.sin(a); n=len(vv); vv+=[(lx*d-ly*.011,ly*d+lx*.011,0),(lx*d+ly*.011,ly*d-lx*.011,0),(lx*(d+h*.45),ly*(d+h*.45),h)]; ff.append((n,n+1,n+2))
        me=bpy.data.meshes.new('r'); me.from_pydata(vv,[],ff); me.materials.append(MR[q]); TF.append(me)
    FL=[cetak(lambda c=c:bola((0,0,0),.030,mat(c,.8),8)) for c in ('#FFFFFF','#FFE08A','#F4A6BE','#C3B2F2')]
    def tanam(me,x,y,z,k=1,a=0): o=bpy.data.objects.new('t',me); o.location=(x,y,z); o.rotation_euler=(0,0,a); o.scale=(k,k,k); sc.collection.objects.link(o); BR.append(o)
    for n,(a,b) in LETAK.items():   # patok di petak yang masih kosong
        z=TP[n]; Q=[(a-.62,b-.42),(a+.62,b-.42),(a+.62,b+.42),(a-.62,b+.42)]; [tanam(PK,x,y,z) for x,y in Q]; [tali_((*Q[i],z+.17),(*Q[(i+1)%4],z+.17)) for i in range(4)]
    n=0
    while n<6800:
        x,y=r.uniform(-12.9,12.9),r.uniform(-6.6,12.5); n+=1
        if jarak_s(x,y)<.16 or jarak_j(x,y)<.17 or jarak_p(x,y)<.80: continue
        w=noise.noise((x*.5,y*.5,9))*.5+.5
        if r.random()>.35+w*.9: continue
        tanam(TF[min(4,int(w*3.2+r.uniform(0,1.6)))],x,y,tinggi(x,y)-.01,r.uniform(.8,1.5),r.uniform(0,6.28))
        if r.random()<.055 and w>.5:
            for _ in range(r.randint(2,5)): a,b2=x+r.uniform(-.22,.22),y+r.uniform(-.22,.22); tanam(FL[int(w*17)%4],a,b2,tinggi(a,b2)+r.uniform(.07,.13))
    k=n=0
    while k<150 and n<9000:   # hutan di punggung bukit dan tepi layar
        x,y=r.uniform(-13,13),r.uniform(-5.5,12.6); n+=1; dl=max(hl(9.6,11.2,y),hl(11.6,12.6,abs(x)),hl(6.2,9.5,y)*hl(6.0,7.4,x))
        if r.random()>dl or jarak_s(x,y)<.45 or jarak_j(x,y)<.4 or jarak_p(x,y)<1.35: continue
        k+=1; tanam(PH[r.choice([0,1,0,1,2,3,4])],x,y,tinggi(x,y)-.03,r.uniform(.75,1.25),r.uniform(0,6.28))
    for _ in range(520):
        x,y=r.uniform(-12.8,12.8),r.uniform(-6,11); s=jarak_s(x,y)
        if jarak_p(x,y)<1.05 or jarak_j(x,y)<.33: continue
        if -.10<s<.10: tanam(AL[r.randrange(3)],x,y,-.03,r.uniform(.8,1.2),r.uniform(0,6.28))
        elif .02<s<.40 and r.random()<.5: tanam(BT[r.randrange(4)],x,y,tinggi(x,y),r.uniform(.8,1.3),r.uniform(0,6.28))
    for x,y in ((-11.6,-3.4),(-10.4,-4.2),(-9.6,-3.6),(-11.9,-4.3),(-9.9,-2.9)): tanam(LL,x,y,-.135)
# ================= KARNAVAL, PARADE, RUMAH ISTIMEWA, MONUMEN =================
# Gambar ini masuk lembar terpisah (pesta, rumah) supaya hanya dimuat saat dipakai.
def geser(x,y,z=0,p=0,s=1): GS.append(GS[-1]@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(p),4,'Z')@Matrix.Scale(s,4))
def lepas(): GS.pop()
def lampuk(p,c='#FFD27A',r=.028,k=12): bola(p,r,mat('#FFF3D0',.4,malam=(c,k,.5)),10)
WL=['#FFD27A','#FF8FB4','#8FE8FF','#C9A6FF','#9BF0B4']
def kerucut_garis(p,r,h,C,n=16,r2=.02,bib=.0,malam=.9):   # atap tenda bergaris
    x,y,z=p
    for i in range(n):
        a0,a1=2*pi*i/n,2*pi*(i+1)/n; m=8; v=[]
        for k in range(m+1): t=k/m; rr=r+(r2-r)*(t**.80); zz=z+h*t**1.25; v+=[(x+math.cos(a0)*rr,y+math.sin(a0)*rr,zz),(x+math.cos(a1)*rr,y+math.sin(a1)*rr,zz)]
        c=C[i%len(C)]; jaring(v,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(m)],mat(c,.7,malam=(c,malam)),halus=True)
        if bib: am=(a0+a1)/2; jaring([(x+math.cos(a0)*r,y+math.sin(a0)*r,z+.004),(x+math.cos(a1)*r,y+math.sin(a1)*r,z+.004),(x+math.cos(a1)*r*1.01,y+math.sin(a1)*r*1.01,z-bib*.55),(x+math.cos(am)*r*1.01,y+math.sin(am)*r*1.01,z-bib),(x+math.cos(a0)*r*1.01,y+math.sin(a0)*r*1.01,z-bib*.55)],[(0,1,2,3,4)],mat(C[(i+1)%len(C)],.7,malam=(C[(i+1)%len(C)],malam)))
def bendera_kecil(p,c='#F2617A',h=.22): tabung((p[0],p[1],p[2]+h/2),.008,h,'#F2C04A',s=6,b=0); jaring([(p[0],p[1],p[2]+h),(p[0],p[1],p[2]+h-.11),(p[0]+.17,p[1]-.02,p[2]+h-.055)],[(0,1,2)],c)
def stan(C,L,w=.62,neon='#FFD27A',tanda='bulat'):   # stan jajanan beratap garis
    kotak((0,-.04,.17),(w,.36,.34),C[0],.02); kotak((0,-.06,.36),(w+.08,.44,.04),'#FFF3E0',.01); [tabung((sx*w*.47,sy*.18,.56),.016,.46,'#FFF3E0',s=8,b=0) for sx in (-1,1) for sy in (-1,1)]
    n=7; [kotak((-w*.58+w*1.16*(i+.5)/n,-.06,.86),(w*1.16/n+.002,.60,.028),mat(C[1+i%2],.7,malam=(C[1+i%2],.95)),.004,(.24,0,0)) for i in range(n)]; [bola((-w*.58+w*1.16*(i+.5)/n,-.36,.775),(w*.58/n,.020,.045),mat(C[1+i%2],.7,malam=(C[1+i%2],.95)),10) for i in range(n)]
    [lampuk((-w*.52+w*1.04*i/6,-.375,.725),WL[i%5] if neon=='campur' else neon,.022,14) for i in range(7)]; r=random.Random(L); [bola((-w*.40+w*.80*i/6,-.14+.10*(i%2),.41),.038,mat(['#E8503C','#F2A63B','#8CC152','#F7C6D8','#C98A5E'][(L+i)%5],.5),10) for i in range(7)]
    kotak((0,-.25,.18),(w*.62,.02,.18),mat('#FFF8EA',.6,malam=('#FFE6B0',.8)),.01)
@benda((-1.0,1.0,-.5,1.15),-10)
def pm_stan_a(): stan(['#D9573E','#E8503C','#FFF8EA'],1,neon='campur')
@benda((-1.0,1.0,-.5,1.15),12)
def pm_stan_b(): stan(['#2F8F8B','#F2B84A','#FFF8EA'],3,neon='campur'); tabung((.52,-.20,.18),.09,.34,'#FFF3E0',s=16); [bola((.52+.05*math.cos(a),-.20+.05*math.sin(a),.42),.05,mat('#F7C6D8',.9,malam=('#F7A6C8',.4)),12) for a in (0,2,4)]
@benda((-1.35,1.35,-.72,.95),0)
def komidi_bawah():
    tabung((0,0,.06),1.02,.12,'#FFF3E0',s=48,b=.02); tabung((0,0,.13),.96,.05,'#E88AA2',s=48,b=.01); [lampuk((math.cos(a)*1.02,math.sin(a)*1.02,.09),WL[i%5],.024,10) for i,a in enumerate([k*2*pi/22 for k in range(22)])]; tabung((0,0,.62),.26,.98,'#FFF8EA',s=10,b=.01,halus=False); [kotak((math.cos(a)*.255,math.sin(a)*.255,.62),(.02,.10,.50),mat('#BFE4F2',.15,cc=.6,malam=('#FFD9A0',1.6)),.006,(0,0,a)) for a in [k*pi/5+pi/10 for k in range(10)]]; cincin((0,0,.36),.27,.025,mat('#F2C04A',.3,m=1)); cincin((0,0,.98),.27,.025,mat('#F2C04A',.3,m=1))
@benda((-1.35,1.35,-.42,1.15),0)
def komidi_atap():
    kerucut_garis((0,0,.10),1.12,.62,['#E8607C','#FFF3E0'],20,bib=.20,malam=1.2); [lampuk((math.cos(a)*1.13,math.sin(a)*1.13,.11),WL[i%5],.030,14) for i,a in enumerate([k*2*pi/20 for k in range(20)])]; bola((0,0,.75),.06,mat('#F2C04A',.3,m=1),14); bendera_kecil((0,0,.78),'#4FB4E4',.26)
def kuda(c,su):
    tabung((0,0,.34),.012,.76,mat('#F2C04A',.3,m=1),s=8,b=0); bola((0,0,.26),(.135,.062,.070),c,16); bola((.10,0,.33),(.05,.045,.085),c,14,(0,.5,0)); bola((.165,0,.405),(.060,.036,.040),c,14,(0,.25,0)); [bola((.075-.02*i,0,.425-.045*i),(.028,.018,.036),su,8) for i in range(4)]; bola((-.155,0,.26),(.055,.022,.026),su,10,(0,-.7,0)); [tabung((x,y,.155),.018,.15,c,.014,s=8,b=0,rot=(0,q,0)) for x,y,q in ((.09,.03,.5),(.09,-.03,.8),(-.09,.03,-.5),(-.09,-.03,-.2))]; bola((-.005,0,.325),(.055,.066,.022),mat('#E8503C',.5),12); bola((.19,-.03,.42),.008,'#2A2030',6)
@benda((-.32,.32,-.12,.72),0)
def kuda_a(): kuda('#FFF8F0','#F2B84A')
@benda((-.32,.32,-.12,.72),0)
def kuda_b(): kuda('#F5C6D4','#B04A7A')
@benda((-.32,.32,-.12,.72),0)
def kuda_c(): kuda('#B8DCEC','#3F6AA8')
@benda((-1.5,1.5,-.75,2.15),0)
def sk_tenda():   # tenda sirkus
    n=20; C=['#D9423E','#FFF3E0']
    for i in range(n):
        a0,a1=2*pi*i/n,2*pi*(i+1)/n; c=C[i%2]
        if i in (14,15): continue
        jaring([(math.cos(a)*q,math.sin(a)*q,z) for q,z in ((1.02,0),(1.02,.62)) for a in (a0,a1)],[(0,1,3,2)],mat(c,.75,malam=(c,1.0)))
    tabung((0,0,.02),.98,.04,'#E6C98E',s=40); kerucut_garis((0,0,.60),1.16,.86,C,n,r2=.10,bib=.16,malam=1.1); tabung((0,0,1.50),.10,.16,'#FFF3E0',s=16); kerucut_garis((0,0,1.56),.18,.20,['#F2B84A','#D9423E'],10,malam=1.1); bendera_kecil((0,0,1.72),'#F2B84A',.28); [bendera_kecil((math.cos(a)*1.12,math.sin(a)*1.12,.62),WL[i%5],.18) for i,a in enumerate([k*2*pi/10 for k in range(10)])]
    [lampuk((math.cos(a)*1.17,math.sin(a)*1.17,.60),'#FFD27A',.028,14) for a in [k*2*pi/26 for k in range(26)]]; a=pi*1.5; [jaring([(s*.30,-.98,0),(s*.10,-1.00,.60),(s*.34,-.97,.62),(s*.36,-.95,0)],[(0,1,2,3)],mat('#F2B84A',.7)) for s in (-1,1)]; [bola((s*.62,-1.02,.11),.11,mat(c,.5),16) for s,c in ((-1,'#4FB4E4'),(1,'#F2B84A'))]; kotak((0,-.70,.25),(.44,.02,.5),mat('#FFB45A',.6,malam=('#FFB45A',2.2)),0)
@benda((-1.15,1.15,-.45,1.95),0)
def sk_kapal_tiang():   # tiang kapal ayun
    [tabung((s*.36,y,.74),.040,1.62,'#FFF3E0',rot=(0,-s*.46,0),s=12) for s in (-1,1) for y in (-.24,.24)]; tabung((0,0,1.46),.075,.62,'#E8607C',rot=(pi/2,0,0),s=18); kotak((0,0,.05),(1.70,.70,.10),'#4F6FB0',.03); [lampuk((s*(.02+.10*i),-.27,1.40-.20*i),WL[i%5],.026,14) for s in (-1,1) for i in range(7)]; bola((0,-.33,1.46),.09,mat('#F2C04A',.3,m=1),16)
@benda((-1.2,1.2,-1.85,.35),0)
def sk_kapal():   # kapal ayun, porosnya di titik nol
    [tabung((s*.30,y,-.62),.016,1.30,'#F2C04A',rot=(0,s*.42,0),s=8,b=0) for s in (-1,1) for y in (-.16,.16)]; P=[(x,-1.42+.42*(x/.8)**2) for x in [-.8+.1*i for i in range(17)]]; v=[]; 
    for x,z in P: w=.23*(1-(abs(x)/.86)**2.6)+.03; v+=[(x,-w,z+.30),(x,-w*.75,z+.05),(x,0,z),(x,w*.75,z+.05),(x,w,z+.30)]
    jaring(v,[(5*i+k,5*i+k+1,5*i+k+6,5*i+k+5) for i in range(16) for k in range(4)],mat('#B5533C',.6),halus=True); jaring([(x,y,z+.27) for x,z in P for y in (-.20*(1-(abs(x)/.86)**2.6)-.02,.20*(1-(abs(x)/.86)**2.6)+.02)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(16)],'#8A5236'); [bola((x,-(.23*(1-(abs(x)/.86)**2.6)+.05),z+.31),(.055,.02,.026),mat('#F2C04A',.3,m=1,malam=('#FFC04A',.5)),10) for x,z in P]
    [bola((x,-.05+.10*(i%2),-1.42+.42*(x/.8)**2+.36),.062,mat(['#F2617A','#4FB4E4','#8CC152','#F2B84A','#C9A6FF'][i%5],.6),12) for i,x in enumerate([-.52,-.32,-.12,.10,.30,.50])]; [bola((s*.86,0,-.72),(.07,.07,.11),mat('#F2C04A',.3,m=1),14) for s in (-1,1)]
@benda((-1.1,1.1,-.6,2.35),0)
def lp_menara():   # panggung genderang berlampion
    kotak((0,0,.34),(.92,.80,.66),'#B8423A',.02); [kotak((0,-.405,.16+.18*i),(.94,.02,.05),'#FFF3E0',.004) for i in range(3)]; [tabung((sx*.40,sy*.34,1.06),.030,.86,'#8A3A30',s=10,b=0) for sx in (-1,1) for sy in (-1,1)]; kotak((0,0,.70),(1.06,.94,.06),'#7A4A30',.01); [kotak((0,sy*.44,.86),(1.0,.025,.03),'#8A3A30',.005) for sy in (-1,1)]; [kotak((sx*.50,0,.86),(.025,.88,.03),'#8A3A30',.005) for sx in (-1,1)]; tabung((0,-.02,.98),.17,.34,'#B5533C',s=24,rot=(0,pi/2,0)); [tabung((sx*.18,-.02,.98),.16,.02,'#FFF3DC',s=24,rot=(0,pi/2,0)) for sx in (-1,1)]
    limas((0,0,1.50),1.06,.96,.36,'#3E4A7A',.10); tabung((0,0,1.90),.03,.16,'#F2C04A',s=8,b=0); bola((0,0,2.0),.05,mat('#F2C04A',.3,m=1),12)
    for s in (-1,1):
        for i in range(4): t=(i+.5)/4; lampion_((s*.02+s*(.08+.94*t),-.52-.0*t,1.44-.98*t),.075,['#FF6A4A','#FFD27A'][i%2])
    [lampion_((-.36+.24*i,-.50,1.30),.07,['#FF6A4A','#FFF0D0'][i%2]) for i in range(4)]
def lampion_(p,r,c='#FF6A4A'): bola(p,(r,r,r*1.12),mat(c,.7,malam=(c,2.6,.25)),16); [tabung((p[0],p[1],p[2]+s*r*1.05),r*.42,r*.22,'#5A2E24',s=12,b=0) for s in (-1,1)]; tabung((p[0],p[1],p[2]-r*1.5),.006,r*.6,'#F2C04A',s=5,b=0)
@benda((-.75,.75,-.35,1.70),0)
def lp_tiang():   # tiang lampion bertangan dua
    tabung((0,0,.05),.13,.10,'#5A2E24',s=16); tabung((0,0,.68),.028,1.30,'#8A3A30',s=10,b=0); bola((0,0,1.36),.05,mat('#F2C04A',.3,m=1),12)
    for s in (-1,1):
        for z,L in ((1.24,.42),(.84,.30)): [bola((s*L*t,0,z+.07*math.sin(t*pi)),.020,'#8A3A30',8) for t in [k/7 for k in range(8)]]; lampion_((s*L,-.02,z-.15),.098 if L>.4 else .080,['#FF6A4A','#FFD9A0'][(s>0)^(L>.4)])
@benda((-.52,.52,-.52,.52),0)
def lampion_a(): bola((0,0,0),(.20,.20,.235),mat('#FF7A4A',.7,malam=('#FF7A3A',2.2,.35)),24); [tabung((0,0,s*.235),.085,.035,'#5A2E24',s=16,b=0) for s in (-1,1)]
@benda((-.52,.52,-.52,.52),0)
def lampion_b(): tabung((0,0,.02),.15,.34,mat('#FFE0A0',.7,malam=('#FFC878',2.4,.4)),.20,s=20,b=.02); tabung((0,0,-.16),.15,.02,'#8A5236',s=16,b=0)
@benda((-.60,.60,-.40,.62),0)
def lampion_air(): tabung((0,0,.02),.26,.05,mat('#F5A6C0',.6),.30,s=16,b=.01); [bola((math.cos(a)*.24,math.sin(a)*.24,.05),(.09,.055,.03),mat('#F7B8CC',.6,malam=('#FF9AB4',.5)),10,(0,0,a)) for a in [k*pi/4 for k in range(8)]]; bola((0,0,.13),(.10,.10,.12),mat('#FFE6B0',.6,malam=('#FFC060',5,.6)),14)
def balon_(C,mal,bentuk=0):
    n=18
    for i in range(n):
        a0,a1=2*pi*i/n,2*pi*(i+1)/n; v=[]; m=16
        for k in range(m+1): t=k/m; r=.62*math.sin(pi*min(1,.06+t*.94))**.72*(1 if t>.45 else .30+.70*(t/.45)**.75) if k else .10; z=.12+1.26*t; v+=[(math.cos(a0)*r,math.sin(a0)*r,z),(math.cos(a1)*r,math.sin(a1)*r,z)]
        for k in range(m): c=C[(i%len(C)) if bentuk==0 else ((k//3)%len(C) if bentuk==1 else ((i//2+k//2)%len(C)))]; jaring(v[2*k:2*k+4],[(0,1,3,2)],mat(c,.6,malam=(c,mal)),halus=True)
    kotak((0,0,-.18),(.24,.24,.18),'#B98A5E',.02); cincin((0,0,-.085),.14,.018,'#8A6242'); [tabung((sx*.09,sy*.09,.02),.006,.28,'#8A6242',s=5,b=0) for sx in (-1,1) for sy in (-1,1)]; bola((0,0,.06),(.03,.03,.05),mat('#FFB03A',.4,malam=('#FFB03A',9,1)),8)
@benda((-.75,.75,-.40,1.60),0)
def balon_b(): balon_(['#3F8FD0','#BFE4F6','#FFF3E0'],1.7,0)
@benda((-.75,.75,-.40,1.60),0)
def balon_c(): balon_(['#F28C3B','#F2617A','#C94A8A','#7A4AB0'],1.8,1)
@benda((-.75,.75,-.40,1.60),0)
def balon_d(): balon_(['#4FB48A','#FFE08A'],1.6,2)
@benda((-1.15,1.15,-.55,1.25),0)
def bl_landasan():   # balon yang sedang diisi udara di tanah
    tabung((0,0,.01),1.0,.03,'#F4F0E4',s=40); cincin((0,0,.03),.86,.022,mat('#F28C3B',.7)); geser(-.62,-.10,.17,-6); kotak((0,0,0),(.26,.24,.20),'#B98A5E',.02,(0,.9,0)); lepas(); n=12
    for i in range(n):
        a0,a1=2*pi*i/n,2*pi*(i+1)/n; v=[]; m=12
        for k in range(m+1): t=k/m; r=(.10+.36*math.sin(pi*t**.72)**.8)*(1 if t<.98 else .02); v+=[(-.46+1.36*t,math.cos(a)*r,max(.02,.30+.14*math.sin(pi*t)+math.sin(a)*r*.86)) for a in (a0,a1)]
        jaring(v,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(m)],mat(['#F2617A','#FFF3E0','#F2B84A'][i%3],.6,malam=(['#F2617A','#FFF3E0','#F2B84A'][i%3],.35)),halus=True)
    [bendera_kecil((math.cos(a)*.98,math.sin(a)*.98,0),WL[i%5],.34) for i,a in enumerate([k*2*pi/8+.2 for k in range(8)])]
@benda((-1.2,1.2,-.5,1.75),0)
def kb_lengkung():   # gerbang bunga
    r=random.Random(8); C=['#F2617A','#FFB3C7','#FFD95A','#FFFFFF','#C9A6FF','#F28C3B']
    for i in range(27): a=pi*i/26; x,z=math.cos(a)*.86,.42+math.sin(a)*.92 if 0<i<26 else .30; bola((x,0,z),(.115,.11,.115),mat('#5E9E4E',.85),12); [bola((x+r.uniform(-.09,.09),-.09+r.uniform(-.04,.02),z+r.uniform(-.09,.09)),(.058,.045,.058),mat(C[(i+q)%6],.7),10) for q in range(4)]
    [tabung((s*.86,0,.18),.10,.36,'#FFF3E0',.13,s=18) for s in (-1,1)]; [lampuk((math.cos(a)*.76,-.10,.42+math.sin(a)*.82),'#FFD27A',.018,12) for a in [pi*k/16 for k in range(17)]]
@benda((-.95,.95,-.48,1.75),0)
def kb_menara():   # menara bunga bertingkat
    r=random.Random(4); C=[['#F2617A','#FFB3C7'],['#FFD95A','#FFF3C4'],['#C9A6FF','#8E6BD0'],['#FF9E7A','#F28C3B']]
    for k,(q,z) in enumerate(((.66,.10),(.48,.46),(.32,.82),(.17,1.14))): tabung((0,0,z),q,.16,'#FFF3E0',s=36); n=int(34*q+8); [bola((math.cos(a)*q*.92,math.sin(a)*q*.92,z+.13+.03*math.sin(a*5)),(.075,.075,.065),mat(C[k][i%2],.7),10) for i,a in enumerate([2*pi*j/n for j in range(n)])]; [bola((r.uniform(-.7,.7)*q,r.uniform(-.7,.7)*q,z+.15),(.075,.075,.06),mat(C[k][_%2],.7),10) for _ in range(int(20*q))]; tabung((0,0,z+.20),q*.34,.24,'#5E9E4E',s=16,b=0)
    [bola((math.cos(a)*.085,math.sin(a)*.085,1.36),(.075,.075,.06),mat('#FFFFFF',.7),12) for a in [k*pi/3 for k in range(6)]]; bola((0,0,1.39),.065,mat('#FFD95A',.5,malam=('#FFD27A',3)),12)
def roda_(x,y,r=.12): tabung((x,y,r),r,.07,'#3A3440',s=20,rot=(pi/2,0,0),b=.01); tabung((x,y-.04,r),r*.5,.02,'#F2C04A',s=14,rot=(pi/2,0,0),b=0)
def mobil(c,bib):   # alas mobil hias, menghadap kanan
    [roda_(x,y) for x in (-.52,.50) for y in (-.27,.27)]; kotak((0,0,.24),(1.56,.62,.20),c,.05); n=13; [bola((-.76+1.52*i/(n-1),-.325,.20),(.075,.02,.085),mat(bib[i%len(bib)],.7,malam=(bib[i%len(bib)],.8)),10) for i in range(n)]; [lampuk((-.76+1.52*i/(n-1),-.335,.335),WL[i%5],.020,14) for i in range(n)]; kotak((.70,0,.40),(.22,.46,.20),'#FFF8EA',.05); kotak((.79,0,.42),(.05,.36,.12),KC(),.01); [lampuk((.80,y,.24),'#FFF3D0',.035,16) for y in (-.2,.2)]
@benda((-1.15,1.15,-.42,1.65),0)
def kb_mobil():   # mobil hias bunga berbentuk kupu-kupu
    mobil('#7FB86A',['#F2617A','#FFD95A','#FFFFFF']); r=random.Random(3); C=['#F2617A','#FFB3C7','#FFD95A','#FFFFFF','#C9A6FF']; [bola((r.uniform(-.68,.42),r.uniform(-.24,.24),.36+r.uniform(0,.05)),(.08,.08,.065),mat(C[i%5],.7),10) for i in range(46)]
    for s in (-1,1):
        for (cx,cz,q,c) in ((.34,.95,.30,'#F2617A'),(.26,.60,.21,'#F28C3B')): bola((-.12+s*cx,-.02,cz),(q,.07,q*.95),mat(c,.7),20,(0,s*.4,0)); [bola((-.12+s*cx+math.cos(a)*q*.86,-.07,cz+math.sin(a)*q*.80),(.055,.045,.055),mat(['#FFFFFF','#FFD95A'][k%2],.7),10) for k,a in enumerate([j*2*pi/11 for j in range(11)])]; bola((-.12+s*cx,-.085,cz),(q*.42,.03,q*.42),mat('#FFE9A0',.7,malam=('#FFD27A',.8)),14)
    bola((-.12,-.05,.74),(.055,.055,.36),mat('#6A4A8E',.6),14); bola((-.12,-.05,1.12),.085,mat('#6A4A8E',.6),14); [tabung((-.12+s*.09,-.05,1.27),.009,.24,'#6A4A8E',s=6,b=0,rot=(0,s*.5,0)) for s in (-1,1)]
@benda((-1.15,1.15,-.42,1.75),0)
def pr_mobil_a():   # mobil hias perahu layar merah putih
    mobil('#D9332E',['#FFFFFF','#D9332E']); P=[(x,.42+.22*(x/.55)**2) for x in [-.55+.1*i for i in range(12)]]; v=[]
    for x,z in P: w=.20*(1-(abs(x)/.62)**2.4)+.02; v+=[(x-.14,-w,z+.20),(x-.14,-w*.6,z),(x-.14,w*.6,z),(x-.14,w,z+.20)]
    jaring(v,[(4*i+k,4*i+k+1,4*i+k+5,4*i+k+4) for i in range(11) for k in range(3)],mat('#8A5236',.6),halus=True); tabung((-.14,0,1.02),.022,1.0,'#6A3A26',s=10,b=0)
    for a,b,c in ((.98,1.46,'#D9332E'),(.60,.98,'#FFF8F2')): m=6; v=[(-.10+(.50*(1-(j/m)*.0))*t,-.06*math.sin(pi*t)-.02,a+(b-a)*j/m-.05*math.sin(pi*t)) for j in range(m+1) for t in [q/8 for q in range(9)]]; jaring(v,[(9*j+q,9*j+q+1,9*j+q+10,9*j+q+9) for j in range(m) for q in range(8)],mat(c,.75,malam=(c,1.0)),halus=True)
    [bola((-.60+.20*i,-.20,.37),(.09,.05,.05),mat('#BFE4F6',.4),10) for i in range(6)]
@benda((-1.15,1.15,-.42,1.65),0)
def pr_mobil_b():   # mobil hias tumpeng dan hasil panen
    mobil('#2F8F5E',['#FFD95A','#FFFFFF']); tabung((-.12,0,.38),.46,.05,'#D9B07E',.50,s=30); tabung((-.12,0,.76),.27,.72,mat('#FFC83A',.8,malam=('#FFC83A',.25)),.02,s=30); tabung((-.12,0,1.12),.045,.10,'#5E9E4E',.005,s=14); [bola((-.12+math.cos(a)*.37,math.sin(a)*.37,.45),(.075,.075,.065),mat(['#E8503C','#8CC152','#F28C3B','#FFF3E0','#7A4AB0'][i%5],.5),12) for i,a in enumerate([k*2*pi/14 for k in range(14)])]; [tabung((.36+.05*i,-.16+.11*i,.56),.012,.40,'#C9A24A',s=6,b=0,rot=(0,.2*(i-1),0)) for i in range(3)]; [bola((.36+.05*i+.04*(i-1),-.16+.11*i,.78),(.03,.03,.09),mat('#E8B84A',.7),8) for i in range(3)]
@benda((-1.3,1.3,-.45,2.05),0)
def pr_gapura():   # gapura merah putih
    for s in (-1,1): kotak((s*.88,0,.62),(.30,.30,1.24),'#FFF8F2',.02); [kotak((s*.88,0,.20+.34*i),(.315,.315,.10),'#D9332E',.01) for i in range(4)]; limas((s*.88,0,1.24),.34,.34,.30,'#D9332E',.05); bola((s*.88,0,1.56),.05,mat('#F2C04A',.3,m=1),12); bola((s*.88,-.0,1.66),(.035,.035,.075),mat('#FFB03A',.4,malam=('#FF9A2A',8,1)),10)
    kotak((0,0,1.34),(1.56,.14,.26),'#D9332E',.03); kotak((0,-.08,1.34),(1.44,.02,.16),mat('#FFF8F2',.6,malam=('#FFE6C0',.6)),.01); [lampuk((-.70+.14*i,-.09,1.20),'#FFD27A',.022,14) for i in range(11)]; [bola((-.60+.20*i,-.10,1.34),(.045,.012,.045),mat(['#D9332E','#F2C04A'][i%2],.4),10) for i in range(7)]
@benda((-.5,.5,-.42,.52),0)
def pr_drum(): R=(-.30,0,0); tabung((0,0,.05),.17,.20,mat('#D9332E',.5,malam=('#D9332E',.5)),s=28,rot=R,b=0); [tabung((0,s*.10*math.sin(.30),.05+s*.10*math.cos(.30)),.18,.028,mat('#F2C04A',.3,m=1),s=28,rot=R) for s in (-1,1)]; tabung((0,.112*math.sin(.30),.05+.112*math.cos(.30)),.158,.012,'#FFF8F2',s=28,rot=R,b=0); [tabung((s*.07,-.05,.24),.010,.22,'#C99A62',s=6,b=0,rot=(.7,s*.5,0)) for s in (-1,1)]
# ---- rumah istimewa dari kartu Epic: tiap gaya tiga warna, menggantikan pondok ----
def r_jamur(c,c2):
    tanah(.80); v=[]; n=28; PF=[(.36,0),(.40,.10),(.37,.30),(.32,.52),(.34,.66)]; jaring([(math.cos(2*pi*i/n)*r,math.sin(2*pi*i/n)*r,z) for r,z in PF for i in range(n)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(4) for i in range(n)],mat('#FBF1DF',.8),halus=True)
    H=[(.34,.60),(.70,.56),(.80,.66),(.74,.86),(.56,1.06),(.30,1.20),(.02,1.25)]; jaring([(math.cos(2*pi*i/n)*r,math.sin(2*pi*i/n)*r,z) for r,z in H for i in range(n)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(6) for i in range(n)],mat(c,.5,cc=.3),halus=True); r=random.Random(3)
    [bola((math.cos(a)*q,math.sin(a)*q,z),(.10*u,.10*u,.05*u),mat('#FFF8EA',.7),14,(0,0,0)) for a,q,z,u in ((-1.2,.70,.83,1),(-2.0,.70,.84,.85),(-1.6,.50,1.08,1.1),(-.5,.68,.88,.9),(-2.7,.66,.90,1),(-.95,.33,1.18,.7),(-2.3,.36,1.17,.7),(.6,.6,1.0,.9))]; pintu((0,-.36,0),.20,.38,c2); [jendela((s*.27,-.25,.36),.13,.15,s*.75) for s in (-1,1)]; tabung((.24,.18,1.20),.05,.26,'#B9654A',s=12); semak((-.58,-.25,0),.11); bunga((.42,-.42,0),.18,6,['#FFFFFF','#FFD95A'],2)
    geser(.60,-.10); tabung((0,0,.07),.045,.14,'#FBF1DF',s=12); bola((0,0,.16),(.10,.10,.065),mat(c,.5),14); lepas()
def r_kastil(c,c2):
    tanah(.82,'#C9C2B0'); kotak((0,.02,.36),(.72,.60,.72),c,.02); [kotak((-.30+.15*i,-.28,.75),(.085,.06,.09),c,.01) for i in range(5)]; [kotak((sx*.36,-.18+.18*i,.75),(.06,.09,.09),c,.01) for sx in (-1,1) for i in range(3)]
    for sx,sy,h in ((-.40,-.28,.92),(.40,-.28,.92),(.34,.28,1.22)): tabung((sx,sy,h/2),.155,h,c,.145,s=20); [kotak((sx+math.cos(a)*.14,sy+math.sin(a)*.14,h+.03),(.055,.055,.08),c,.008,(0,0,a)) for a in [k*pi/4 for k in range(8)]]; tabung((sx,sy,h+.20),.17,.34,c2,.005,s=20,b=.01); bendera_kecil((sx,sy,h+.34),'#F2B84A',.18); jendela((sx,sy-.150,h*.66),.075,.15,palang=0,lk='#EDE6DA')
    pintu((0,-.28,0),.22,.42,'#7A4A30',lk='#8E8678'); jendela((0,-.28,.56),.13,.13,palang=0,lk='#EDE6DA'); [kotak((x,-.285,z),(.09,.02,.045),'#B8B0A2',.006) for x,z in ((-.22,.16),(.24,.30),(-.20,.50),(.20,.62))]; semak((.68,-.30,0),.11); lampu((-.70,-.30,0),.44)
def r_kapal(c,c2):
    tanah(.86,'#E2D2A8'); P=[(-.62+.124*i) for i in range(11)]; v=[]
    for x in P: u=abs(x)/.70; w=.34*(1-u**2.6)+.02; z=.04+.24*u**2.2; v+=[(x,-w,z+.40),(x,-w*.86,z+.16),(x,-w*.3,z),(x,w*.3,z),(x,w*.86,z+.16),(x,w,z+.40)]
    jaring(v,[(6*i+k,6*i+k+1,6*i+k+7,6*i+k+6) for i in range(10) for k in range(5)],mat(c,.55,cc=.3),halus=True); jaring([(x,y,.40+.24*(abs(x)/.70)**2.2) for x in P for y in (-.33*(1-(abs(x)/.70)**2.6),.33*(1-(abs(x)/.70)**2.6))],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(10)],'#C99A62'); [bola((x,-(.34*(1-(abs(x)/.70)**2.6)+.03),.045+.24*(abs(x)/.70)**2.2+.40),(.075,.022,.022),'#FFF3E0',8) for x in P]
    kotak((-.04,0,.60),(.56,.40,.38),'#FFF8EA',.02); atap.dd=mat('#FFF8EA'); atap((-.04,0,.79),.56,.40,.24,c2,.06,.05); [jendela((-.20+.32*i,-.20,.62),.13,.15) for i in range(2)]; [bola((x,-.355*(1-(abs(x)/.70)**2.6)-.005,.30),(.052,.02,.052),mat('#F2C04A',.3,m=1),14) for x in (-.26,0,.26)]; [bola((x,-.355*(1-(abs(x)/.70)**2.6)-.02,.30),(.036,.014,.036),KC(),12) for x in (-.26,0,.26)]; tabung((.36,0,.86),.016,.86,'#8A5236',s=8,b=0); jaring([(.34,-.01,1.24),(.34,-.01,.70),(.0,-.02,.76)],[(0,1,2)],mat('#FFF8EA',.8)); bendera_kecil((.36,0,1.20),c2,.20); kotak((-.46,-.44,.09),(.20,.05,.32),'#B98A5E',.01,(.75,0,.2)); semak((.72,-.26,0),.10)
def r_teko(c,c2):
    tanah(.80); n=32; H=[(.30,.03),(.46,.10),(.55,.32),(.52,.54),(.38,.70),(.28,.74)]; jaring([(math.cos(2*pi*i/n)*r,math.sin(2*pi*i/n)*r,z) for r,z in H for i in range(n)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(5) for i in range(n)],mat(c,.25,cc=.7),halus=True); tabung((0,0,.76),.31,.05,c2,s=30); bola((0,0,.78),(.29,.29,.13),mat(c2,.25,cc=.7),24); bola((0,0,.94),.065,mat('#F2C04A',.3,m=1),14); tabung((0,0,.045),.36,.07,c2,s=30)
    for i in range(9): t=i/8; bola((.50+.26*t,0,.30+.38*t**1.4),(.095-.042*t,)*3,mat(c,.25,cc=.7),14)
    [bola((-.52-.20*math.sin(a),0,.44+.19*math.cos(a)),.040,mat(c2,.25,cc=.7),12) for a in [pi*k/14 for k in range(15)]]; pintu((0,-.52,0),.20,.36,'#8A4B2E'); [jendela((s*.29,-.455,.42),.13,.15,s*.55) for s in (-1,1)]; [bola((math.cos(a)*.555,math.sin(a)*.555,.30),(.03,.03,.03),mat('#FFF8EA',.5),10) for a in [k*2*pi/22 for k in range(22)]]; semak((-.62,-.32,0),.10); bunga((.55,-.40,0),.15,5,['#F2617A','#FFFFFF'],4)
for _g,_f,_C in (('jamur',r_jamur,(('#D9423E','#2F7E7A'),('#7A5AC0','#C94A6A'),('#E8973A','#5A7A3E'))),('kastil',r_kastil,(('#D8CFC0','#4F6FB0'),('#CFC6D6','#8E4A8E'),('#D6CDB8','#B9453A'))),('kapal',r_kapal,(('#3F7FB0','#D9573E'),('#B5533C','#2F8F8B'),('#4A8E6A','#F2B84A'))),('teko',r_teko,(('#F7B8C6','#FFF3E0'),('#A8D8E8','#FFF3E0'),('#F4D58A','#C96A4A')))):
    for _i,_c in enumerate(_C): B[f'{_g}_{"abc"[_i]}']=((lambda f=_f,c=_c:f(*c)),(-1.0,1.0,-.5,2.0 if _g=='kastil' else 1.75),[-16,20,-6][_i])
# ---- monumen campaign ----
@benda((-1.2,1.2,-.6,2.55),0)
def mon_tempa():   # palu dan landasan tempa di atas batu, dengan api di puncaknya
    [tabung((0,0,z),q,h,c,s=8,b=.03,halus=False) for z,q,h,c in ((.08,1.0,.16,'#8E8A9A'),(.24,.80,.16,'#A5A0B2'),(.40,.60,.16,'#8E8A9A'))]; M=mat('#3E4660',.35,m=.8); kotak((0,0,.62),(.50,.34,.28),M,.05); kotak((0,0,.82),(.34,.24,.14),M,.03); kotak((.02,0,.98),(.84,.32,.18),M,.05); tabung((-.52,0,.99),.12,.32,M,.02,s=16,rot=(0,-pi/2,0)); grupz=GS.append(GS[-1]@Matrix.Translation((.10,0,1.06))@Matrix.Rotation(.42,4,'Y')); tabung((0,0,.46),.045,.92,'#8A5236',s=14); kotak((0,0,.98),(.50,.26,.26),mat('#C9CEDC',.25,m=1),.04); [kotak((s*.255,0,.98),(.03,.28,.28),mat('#F2C04A',.25,m=1),.01) for s in (-1,1)]; GS.pop()
    [bola((math.cos(a)*.86,math.sin(a)*.86,.24),(.05,.05,.10),mat('#FFB03A',.4,malam=('#FF7A2A',9,1.2)),12) for a in [k*pi/4+pi/8 for k in range(8)]]; [tabung((math.cos(a)*.86,math.sin(a)*.86,.18),.07,.05,mat('#F2C04A',.3,m=1),.09,s=12) for a in [k*pi/4+pi/8 for k in range(8)]]; r=random.Random(2); [bola((r.uniform(-.4,.5),-.18,1.12+r.uniform(0,.5)),.016,mat('#FFD27A',.4,malam=('#FFB03A',12,3)),8) for _ in range(12)]; kotak((0,-.60,.40),(.44,.03,.12),mat('#F2C04A',.3,m=1),.01)
@benda((-1.25,1.25,-.6,2.55),0)
def mon_otak():   # tumpukan buku raksasa dengan otak bercahaya di puncaknya
    tabung((0,0,.05),1.02,.10,'#DCD0EC',s=48); z=.12; r=random.Random(5)
    for i,(w,d,h,c,a) in enumerate(((1.30,.92,.22,'#B9453A',.10),(1.16,.84,.20,'#2F6FA8',-.16),(1.04,.78,.22,'#E2A63B',.12),(.90,.70,.18,'#3F8F6A',-.08))):
        geser(0,0,z,math.degrees(a)); kotak((0,0,h/2),(w-.05,d-.04,h-.05),'#FFF8EA',.01); [kotak((0,0,q),(w,d,.028),c,.012) for q in (.014,h-.014)]; bola((0,0,0),.001,c,6); tabung((-w/2+.01,0,h/2),h/2,d,c,s=16,rot=(pi/2,0,0),b=.005); kotak((.12,-d/2-.001,h/2),(.30,.012,.012),'#E6D6B8',0); lepas(); z+=h
    n=10; [bola((s*(.02+.14*math.sin(t)*1.0+.06*math.cos(u)),.17*math.cos(t)*1.35,z+.22+.21*math.sin(t)*math.sin(u)+.02),(.085,.085,.080),mat('#FF9EC4',.45,malam=('#FF7AB8',1.6,.5)),12) for s in (-1,1) for t in [.25+k*.53 for k in range(6)] for u in [-.6+q*.62 for q in range(6)]]; bola((0,0,z+.20),(.19,.24,.17),mat('#F27AAE',.5,malam=('#FF7AB8',1.6,.4)),20); [bola((math.cos(a)*(.46+.05*(k%2)),math.sin(a)*.40,z+.30+.18*math.sin(a*2.2)),.026,mat('#FFF3D0',.4,malam=('#8FE8FF',12,2)),10) for k,a in enumerate([j*2*pi/12 for j in range(12)])]; [tabung((s*1.0,-.30,.32),.025,.56,'#F2C04A',s=8,b=0) for s in (-1,1)]; [bola((s*1.0,-.30,.64),.065,mat('#FFF3D0',.4,malam=('#FFD27A',12,.6)),12) for s in (-1,1)]
def alur(P,R,m,res=5):   # sulur meruncing mengikuti garis
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=res; c.use_fill_caps=True; q=c.splines.new('POLY'); q.points.add(len(P)-1); q.use_smooth=True
    for i,(p,r) in enumerate(zip(P,R)): q.points[i].co=(*p,1); q.points[i].radius=r
    o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); return taruh(tambah(o,m))
@benda((-1.45,1.45,-.62,2.95),0)
def mon_ombak():   # ombak raksasa yang membeku memeluk bulan purnama, hadiah 30 Hari Ditempa di level Penuh
    E=mat('#F6D27A',.22,m=1,malam=('#FFC860',1.4,.10)); BT=['#1B2450','#26326A']
    [tabung((0,0,z),q,h,BT[i%2],s=48,b=.03) for i,(z,q,h) in enumerate(((.07,1.16,.14),(.19,.98,.12)))]; [cincin((0,0,z),q,.022,E) for z,q in ((.14,1.15),(.255,.975))]; tabung((0,0,.262),.90,.03,mat('#38C8E8',.08,cc=1,malam=('#2AD0FF',3.2,.55)),s=48,b=0)
    [bola((math.cos(a)*1.07,math.sin(a)*1.07,.17),.040,mat('#CFFBFF',.3,malam=('#7AF0FF',9,1.6)),12) for a in [k*2*pi/16 for k in range(16)]]
    # tubuh ombak: sulur-sulur yang menggulung ke arah bulan
    ks,kz=.18,1.52; W=['#0E2F8A','#1550B8','#1E7ADC','#36A6F0','#6CD6F6','#B4F4FA']
    def garis_(o,yy,ek):
        P=[];R=[]; n=46
        for i in range(n):
            t=i/(n-1); a=math.radians(250-ek*t); q=(1.18-o)*(1-.36*t**1.5)+.10*(1-t)**3; x=ks+math.cos(a)*q*(1.02 if t>.2 else 1.02); z=kz+math.sin(a)*q*1.02
            if t<.16: u=(.16-t)/.16; x-=u*u*.34; z=max(.24,z-u*.05)
            P.append((x,yy*(1-.55*t),z)); R.append(max(.006,(.150 if o<.32 else .125)*(1-t**2.2)*(.72+.5*math.sin(pi*min(1,t*1.3)))))
        return P,R
    for k,o in enumerate((0,.11,.22,.33,.43,.52)):
        for j,yy in enumerate((-.30,-.10,.12,.32)): P,R=garis_(o,yy*(1-.10*k),252-k*9+j*5); alur(P,R,mat(W[k],.14,cc=1,malam=(W[min(5,k+1)],.75+.32*k,.10+.05*k)))
    # buih di bibir ombak, dan cakar air di ujungnya
    BU=mat('#FFFFFF',.35,cc=.4,malam=('#C8FAFF',2.6,.30)); r=random.Random(9)
    for i in range(30):
        t=.40+.60*i/29; P,R=garis_(-.10,-.22+.44*(i%3)/2,252); q=P[int(t*45)]; s=r.uniform(.045,.10)*(1.15-.45*t); bola((q[0]+r.uniform(-.03,.03),q[1]-.05,q[2]+r.uniform(-.03,.03)),s,BU,14)
    for i in range(9):
        t=.46+.52*i/8; P,R=garis_(-.16,-.10,252); q=P[int(t*45)]; a=math.radians(250-252*t); d=(math.cos(a+.5),math.sin(a+.5)); alur([(q[0]+d[0]*u*.30-.09*u*u*math.sin(a),q[1],q[2]+d[1]*u*.30+.09*u*u*math.cos(a)-.16*u*u) for u in [j/6 for j in range(7)]],[max(.004,.052*(1-u/1.02)) for u in [j/6 for j in range(7)]],BU,3)
    [bola((-.52+r.uniform(-.26,.30),-.30+r.uniform(-.22,.42),.30+r.uniform(0,.07)),r.uniform(.07,.14),BU,16) for _ in range(20)]
    # bulan purnama yang menyala, dengan cincin emas
    bola((ks+.05,-.10,kz-.03),.40,mat('#FFF4D2',.5,malam=('#FFE6A0',6.5,.85)),40); [bola((ks+.05+a,-.10-math.sqrt(max(.01,.156-a*a-b*b)),kz-.03+b),(c,.018,c),mat('#F2D9A4',.7,malam=('#FFCF78',4.5,.55)),14) for a,b,c in ((-.13,.12,.075),(.12,-.09,.095),(.05,.20,.05),(-.18,-.12,.045))]; cincin((ks+.05,-.10,kz-.03),.60,.020,E,(1.18,.34,0)); cincin((ks+.05,-.10,kz-.03),.69,.012,mat('#CFFBFF',.3,malam=('#7AF0FF',7,1.0)),(1.30,-.42,0))
    for i in range(16): a=r.uniform(0,2*pi); q=r.uniform(.78,1.28); bola((ks+math.cos(a)*q*1.0,-.35+r.uniform(-.15,.3),kz+math.sin(a)*q*.92),r.uniform(.016,.042),mat('#D8FCFF',.15,cc=1,malam=('#8AF4FF',8,.9)),12)
    [alur([(x0+.10*math.sin(j*.7+x0*5),-.62+.10*abs(x0),.27+.02*j) for j in range(5)],[.03*(1-j/5)+.004 for j in range(5)],BU,3) for x0 in (-.55,-.28,.02,.34,.60)]
PESTA=['pm_stan_a','pm_stan_b','komidi_bawah','komidi_atap','kuda_a','kuda_b','kuda_c','sk_tenda','sk_kapal_tiang','sk_kapal','lp_menara','lp_tiang','lampion_a','lampion_b','lampion_air','balon_b','balon_c','balon_d','bl_landasan','kb_lengkung','kb_menara','kb_mobil','pr_mobil_a','pr_mobil_b','pr_gapura','pr_drum']
ISTIMEWA=[f'{g}_{k}' for g in ('jamur','kastil','kapal','teko') for k in 'abc']+['mon_tempa','mon_otak','mon_ombak']
def tali_(a,b): a,b=Vector(a),Vector(b); d=b-a; o=tabung(tuple((a+b)/2),.006,d.length,'#F2E6CC',s=5,b=0); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o

# ================= POTRET =================
def hapus():
    for o in list(BR): bpy.data.objects.remove(o,do_unlink=True)
    BR.clear(); [bpy.data.meshes.remove(m) for m in list(bpy.data.meshes) if not m.users]
def cahaya(malam):
    sun.data.energy=.62 if malam else 2.55; sun.data.color=(.55,.68,1) if malam else (1,.93,.80); sun.data.angle=.12; isi.data.energy=.10 if malam else .55; isi.data.color=(.6,.7,1) if malam else (.80,.88,1); BG.inputs[0].default_value=(.16,.22,.52,1) if malam else (.74,.86,1,1); BG.inputs[1].default_value=.42 if malam else .52
    for b,e,s in NYALA: b.inputs['Emission Strength'].default_value=e*.42 if malam else s*.8
def layar(x,y,z): return x*PX+LB/2, TG/2-((y*SE+z*CE)-CY)*PX
def potret(nama,k,malam,sampel,taruh0=(0,0,0)):
    l,r,b,t=k; w,h=round((r-l)*PX),round((t-b)*PX); sc.render.resolution_x=w; sc.render.resolution_y=h; cam.data.ortho_scale=max(w,h)/PX; cx,cv=(l+r)/2,(b+t)/2   # cv: arah tegak layar
    n=Vector((0,-CE,SE)); u=Vector((0,SE,CE)); cam.rotation_euler=(pi/2-EL,0,0); cam.location=Vector((cx,0,0))+u*cv+n*30; cam.data.clip_end=90; sc.cycles.samples=sampel; cahaya(malam); f=f'{KE}/{nama}{"-m" if malam else ""}'; sc.render.filepath=f+'.png'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; bpy.ops.render.render(write_still=True)
    from PIL import Image; import numpy as np; im=Image.open(f+'.png'); a=np.array(im).astype(np.float32)
    if nama!='dasar': H2,W2=a.shape[:2]; yy,xx=np.mgrid[:H2,:W2]; t=np.clip(np.minimum(np.minimum(xx,W2-1-xx),np.minimum(yy,H2-1-yy))/22,0,1); a[...,3]*=t*t*(3-2*t)   # bayangan memudar sebelum tepi gambar
    Image.fromarray(a.astype(np.uint8)).save(f+'.webp',quality=86,method=6,alpha_quality=90); os.remove(f+'.png')
def data():
    D={n:{'x':round(k[0]*PX),'y':round(k[3]*PX),'w':round((k[1]-k[0])*PX),'h':round((k[3]-k[2])*PX)} for n,(f,k,p) in B.items()}; L={n:[*map(round,layar(x,y,tinggi(x,y)))] for n,(x,y) in LETAK.items()}; r=random.Random(21); IS=[]
    def bebas(x,y,rp,rj): return min(math.hypot(x-a,(y-b)/.9) for a,b in LETAK.values())>rp and jarak_j(x,y)>rj and jarak_s(x,y)>.42 and all(math.hypot(x-q[1],(y-q[2])/.8)>q[3] for q in IS)
    def cari(n,rp,rj,sp,X=(-11.8,11.8),Y=(-5.0,9.8)):
        for _ in range(4000):
            x,y=r.uniform(*X),r.uniform(*Y)
            if bebas(x,y,rp,rj): IS.append([n,x,y,sp]); return
    urut=[('lampu_a',1.0,.20,.5),('pohon_a',1.15,.34,.8),('bangku',1.0,.24,.6),('pondok_a',1.72,.75,1.7),('pohon_c',1.15,.34,.8),('kebun',1.5,.55,1.2),('pohon_b',1.15,.34,.8),('lampu_a',1.0,.20,.5),('domba',1.1,.4,.7),('pondok_b',1.72,.75,1.7),('pohon_d',1.15,.34,.8),('sumur',1.3,.45,.9),('pohon_a',1.15,.34,.8),('pondok_c',1.72,.75,1.7),('pohon_c',1.15,.34,.8),('lampu_a',1.0,.20,.5),('domba',1.1,.4,.7),('pohon_b',1.15,.34,.8),('bangku',1.0,.24,.6)]
    for i in range(66): cari(*urut[i%len(urut)])
    BG2=[]
    for i in range(40):
        for _ in range(4000):
            x,y=r.uniform(-11.6,11.6),r.uniform(-5.2,9.0)
            if bebas(x,y,1.0,.22) and all(math.hypot(x-a,y-b)>.6 for a,b in BG2): BG2.append((x,y)); break
    AIRT=[[round(q) for q in layar(x,y,-.14)] for x,y in [(a+(c-a)*t+r.uniform(-.25,.25),b+(d-b)*t) for (a,b),(c,d) in zip(SUNGAI[10:],SUNGAI[11:]) for t in (.25,.75)]+[(-11.0+r.uniform(-2.2,2.2),-3.7+r.uniform(-.9,.9)) for _ in range(30)]]
    # tempat karnaval dan monumen: petak kosong yang tidak menutup bangunan, rumah kecil, jalan, atau sungai
    BSR={'pondok_a','pondok_b','pondok_c','kebun','sumur'}; r2=random.Random(77); PS=[]
    def lapang(x,y,rp,ri,rj,rs): return min(math.hypot(x-a,(y-b)/.9) for a,b in LETAK.values())>rp and jarak_j(x,y)>rj and jarak_s(x,y)>rs and all(math.hypot(x-q[1],(y-q[2])/.85)>ri for q in IS if q[0] in BSR)
    def petak(n,k,rp,ri,rj,rs,sp,X,Y):
        for _ in range(n):
            bk=None
            for _ in range(5000):
                x,y=r2.uniform(*X),r2.uniform(*Y)
                if lapang(x,y,rp,ri,rj,rs) and all(math.hypot(x-q[0],(y-q[1])/.85)>max(sp,q[3]) for q in PS): m=min([min(5.5,math.hypot(x-q[0],(y-q[1])/.85)) for q in PS] or [0])*.8+r2.random()*1.5-abs(x)*.10; bk=max(bk,(m,x,y)) if bk else (m,x,y)
            if bk: PS.append((bk[1],bk[2],k,sp))
    petak(2,'m',1.62,1.55,.55,.75,2.4,(-7.5,8),(-4.6,8.5)); petak(6,'b',1.60,1.55,.50,.75,2.2,(-10.5,10.5),(-4.6,8.8)); petak(12,'k',1.28,1.25,.34,.55,1.35,(-11,11),(-4.8,9.2)); petak(1,'m',1.50,1.40,.50,.70,2.2,(-8.5,8.5),(-4.6,6.5)); [print(k,round(x,1),round(y,1)) for x,y,k,_ in PS]
    PT2={k:[[*map(round,layar(x,y,tinggi(x,y))),round(y,2),[i for i,q in enumerate(IS) if math.hypot(x-q[1],(y-q[2])/.85)<(1.30 if k!='k' else .85)]] for x,y,k2,_ in PS if k2==k] for k in 'mbk'}
    J={'petak':PT2,'w':LB,'h':TG,'px':PX,'benda':D,'letak':L,'kedalaman':{n:round(y,2) for n,(x,y) in LETAK.items()},'isi':[[q[0],*map(round,layar(q[1],q[2],tinggi(q[1],q[2]))),round(q[2],2)] for q in IS],'bunga':[[*map(round,layar(x,y,tinggi(x,y))),round(y,2)] for x,y in BG2],'jembatan':[[*map(round,layar(x,y,.02)),y] for x,y in ((-.75,-1.62),(6.35,2.0))],'air':AIRT,'jalan':[[a,b,[[*map(round,layar(x,y,tinggi(x,y))),round(y,2)] for x,y in ((LETAK[a][0]+(LETAK[b][0]-LETAK[a][0])*k/8,LETAK[a][1]-.62+(LETAK[b][1]-LETAK[a][1])*k/8) for k in range(9))]] for J in JALAN for a,b in zip(J,J[1:])],'perahu':[list(map(round,layar(x,y,-.14))) for x,y in ((-10.8,-3.7),(-8.9,-3.2))],'kincir':list(map(round,(0,-1.46*CE*PX-.42*SE*PX))),'roda':[0,round(-1.62*CE*PX)]}
    open(A+'/kota-data.js','w').write('// Dibuat oleh alat/kota.py. Letak semua benda di gambar kota, dalam piksel.\nconst KOTA = '+json.dumps(J,separators=(',',':'))+';\nif (typeof module !== \'undefined\') module.exports = {KOTA};\n')
if __name__=='__main__':
    apa=sys.argv[1] if len(sys.argv)>1 else "semua"; (data() if apa in ("semua","dasar","data") else None)
    if apa=='data': sys.exit()
    import time
    if apa in('semua','dasar'):
        dasar(); k=(-LB/2/PX,LB/2/PX,CY-TG/2/PX,CY+TG/2/PX)
        for m in (0,1): t=time.time(); potret('dasar',k,m,SAMPEL); print('dasar',m,round(time.time()-t),flush=True)
        hapus()
    if apa!='dasar':
        L=list(B) if apa=='semua' else PESTA if apa=='pesta' else ISTIMEWA if apa=='istimewa' else apa.split(',')
        for n in L:
            f,k,p=B[n]; t=time.time(); GS[:]=[Matrix.Rotation(math.radians(p),4,'Z')]; f()
            if n not in('kincir_baling','bianglala_roda','balon','awan_a','awan_b','komidi_atap','kuda_a','kuda_b','kuda_c','sk_kapal','lampion_a','lampion_b','lampion_air','balon_b','balon_c','balon_d','pr_drum'): bpy.ops.mesh.primitive_plane_add(size=12); q=bpy.context.object; q.is_shadow_catcher=True; BR.append(q)
            for m in (0,1): potret(n,k,m,SAMPEL)
            hapus(); print(n,round(time.time()-t),flush=True)
