# Membangun model 3D GIFARGO, roh api: kepala api, wajah, badan, syal, jubah, lambang G, dan perlengkapannya.
# Bentuk lunaknya dipahat dari rumus jarak (SDF). Warna tidak dipanggang: tiap titik menyimpan bobot empat warna, lalu skin.js memilih warnanya.
# Pakai: python3 alat/gifargo.py keluaran.glb   (butuh: pip install bpy scikit-image opencv-python-headless)
import bpy, bmesh, sys, math, random, numpy as np, cv2
from mathutils import Vector, Matrix
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
KE=sys.argv[1] if len(sys.argv)>1 else 'tokoh.glb'; pi=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
SENDI={}; def_induk={'akar':(None,(0,0,0)),'pinggul':('akar',(0,0,.52)),'badan':('pinggul',(0,0,.62)),'kepala':('badan',(0,0,1.24)),'mataL':('kepala',(-.42,-1.06,2.0)),'mataR':('kepala',(.42,-1.06,2.0)),'alisL':('kepala',(-.42,-1.08,2.22)),'alisR':('kepala',(.42,-1.08,2.22)),
 'bahuL':('badan',(-.48,-.02,1.00)),'sikuL':('bahuL',(-.65,-.05,.79)),'bahuR':('badan',(.48,-.02,1.00)),'sikuR':('bahuR',(.65,-.05,.79)),'pahaL':('pinggul',(-.34,0,.50)),'pahaR':('pinggul',(.34,0,.50)),'punggung':('badan',(0,.42,.95)),'sayapL':('punggung',(-.16,.52,1.02)),'sayapR':('punggung',(.16,.52,1.02)),'jubah':('badan',(0,.20,1.16)),'percikL':('kepala',(-.60,-.10,3.42)),'percikR':('kepala',(1.36,-.05,3.18))}
for n,(i,p) in def_induk.items():
    o=bpy.data.objects.new(n,None); bpy.context.collection.objects.link(o); o.location=Vector(p)-(Vector(def_induk[i][1]) if i else Vector())
    if i: o.parent=SENDI[i]
    SENDI[n]=o
KINI=['akar','dasar']; SEMUA=[]; BAHAN={}
def di(sendi,grup): KINI[0]=sendi; KINI[1]=grup
def bahan(n):
    if n not in BAHAN: BAHAN[n]=bpy.data.materials.new(n)
    return BAHAN[n]
def catat(o,m,halus=True):
    if o.type=='MESH' and halus:
        for p in o.data.polygons: p.use_smooth=True
    o.data.materials.clear(); o.data.materials.append(bahan(m)); SEMUA.append([o,KINI[0],KINI[1],m]); return o
def buang(o): SEMUA[:]=[x for x in SEMUA if x[0] is not o]
def bola(p,s,m,rot=(0,0,0),sg=28,rg=18):
    if not hasattr(s,'__len__'): s=(s,)*3
    if max(s)<.09: sg,rg=16,10
    bpy.ops.mesh.primitive_uv_sphere_add(segments=sg,ring_count=rg,radius=1,location=p,rotation=rot); o=bpy.context.object; o.scale=s; return catat(o,m)
def kotak(p,s,m,r=.08,rot=(0,0,0),seg=3):
    bpy.ops.mesh.primitive_cube_add(size=2,location=p,rotation=rot); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=o.modifiers.new('b','BEVEL'); b.width=min(r,min(s)*.97); b.segments=seg; return catat(o,m)
def silinder(p,r,h,m,rot=(0,0,0),bev=.02,sisi=32,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=sisi,radius1=r,radius2=r if r2 is None else r2,depth=h,location=p,rotation=rot); o=bpy.context.object
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'
    return catat(o,m)
def cincin(p,R,r,m,rot=(0,0,0),s=(1,1,1),a=44,b=12):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=a,minor_segments=b,location=p,rotation=rot); o=bpy.context.object; o.scale=s; return catat(o,m)
def tali(t,r,m,jari=None,res=10,bres=4):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.resolution_u=res; c.bevel_depth=r; c.bevel_resolution=bres; c.use_fill_caps=True; s=c.splines.new('BEZIER'); s.bezier_points.add(len(t)-1)
    for i,q in enumerate(t):
        b=s.bezier_points[i]; b.co=q; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=jari[i] if jari else 1
    o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); return catat(o,m)
def kapsul(t,r,m,jari=None):
    jari=jari or [1]*len(t); a=[tali(t,r,m,jari,res=6,bres=5),bola(t[0],r*jari[0],m,sg=22,rg=14),bola(t[-1],r*jari[-1],m,sg=22,rg=14)]; return a
def jadikan(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); return bpy.context.object
def lebur(objs,m,voxel=.034,halus=8,maks=5200):
    for o in objs: buang(o)
    objs=[jadikan(o) for o in objs]; bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join(); o=bpy.context.object
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=voxel; r.use_smooth_shade=True; s=o.modifiers.new('s','SMOOTH'); s.factor=.6; s.iterations=halus; o=jadikan(o)
    n=len(o.data.polygons)*2
    if n>maks: d=o.modifiers.new('d','DECIMATE'); d.ratio=maks/n; o=jadikan(o)
    return catat(o,m)
def setengah(p,s,m,rot=(0,0,0),bidang=(0,0,1)):
    o=bola(p,s,m,rot,sg=24,rg=16); buang(o); o=jadikan(o); b=bmesh.new(); b.from_mesh(o.data); n=Vector(bidang); g=b.verts[:]+b.edges[:]+b.faces[:]
    q=bmesh.ops.bisect_plane(b,geom=g,plane_co=p,plane_no=n,clear_outer=True); e=[x for x in q['geom_cut'] if isinstance(x,bmesh.types.BMEdge)]; bmesh.ops.holes_fill(b,edges=e); b.to_mesh(o.data); b.free(); return catat(o,m)
def bintang(p,s,m,rot=(pi/2,0,0),ujung=4,dalam=.36,tebal=.26):
    n=ujung*2; v=[(math.sin(i*pi/ujung)*(1 if i%2==0 else dalam),math.cos(i*pi/ujung)*(1 if i%2==0 else dalam),0) for i in range(n)]; me=bpy.data.meshes.new('k'); me.from_pydata(v+[(0,0,tebal),(0,0,-tebal)],[],[(i,(i+1)%n,n) for i in range(n)][::1]+[((i+1)%n,i,n+1) for i in range(n)]); o=bpy.data.objects.new('k',me); bpy.context.collection.objects.link(o); o.location=p; o.rotation_euler=rot; o.scale=(s,)*3
    b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); return catat(o,m,False)
def lembar(f,nx,nz,m,tebal=.03,sub=1):
    v=[f(i/nx,j/nz) for j in range(nz+1) for i in range(nx+1)]; q=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]
    me=bpy.data.meshes.new('l'); me.from_pydata(v,[],q); o=bpy.data.objects.new('l',me); bpy.context.collection.objects.link(o); d=o.modifiers.new('s','SOLIDIFY'); d.thickness=tebal; d.offset=0
    if sub: o.modifiers.new('u','SUBSURF').levels=sub
    return catat(o,m)
S=(-1,1)
def sisi(s): return 'L' if s<0 else 'R'


# ================= PAHAT: rumus jarak menjadi permukaan =================
def elips(p,c,r):
    q=(p-np.array(c))/np.array(r); k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/np.array(r),axis=-1); return k0*(k0-1)/np.maximum(k1,1e-6)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def rantai(p,L,k=.05):
    d=None
    for (a,ra),(b,rb) in zip(L,L[1:]):
        a=np.array(a,float); b=np.array(b,float); ab=b-a; t=np.clip(((p-a)@ab)/(ab@ab),0,1); q=np.linalg.norm(p-(a+t[...,None]*ab),axis=-1)-(ra+(rb-ra)*t); d=q if d is None else smin(d,q,k)
    return d
def halus_rantai(L,n=6):  # titik kasar menjadi kurva halus (Catmull-Rom)
    P=[np.array([*a,r],float) for a,r in L]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; H=[]
    for i in range(1,len(P)-2):
        for j in range(n):
            t=j/n; a,b,c,d=P[i-1:i+3]; H.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    H.append(P[-2]); return [(q[:3],max(.012,q[3])) for q in H]
def pahat(f,kotak3,langkah,m,maks,bobot=None):
    (x0,x1),(y0,y1),(z0,z1)=kotak3; X,Y,Z=[np.arange(a,b+langkah,langkah) for a,b in kotak3]; V=np.empty((len(X),len(Y),len(Z)),np.float32)
    for i in range(0,len(X),24): P=np.stack(np.meshgrid(X[i:i+24],Y,Z,indexing='ij'),-1); V[i:i+24]=f(P)
    v,t,_,_=marching_cubes(V,0,spacing=(langkah,)*3); v=v+np.array([X[0],Y[0],Z[0]]); me=bpy.data.meshes.new('p'); me.from_pydata(v.tolist(),[],t[:,::-1].tolist()); o=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(o)
    s=o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=3; o=jadikan(o)
    if len(o.data.polygons)>maks: d=o.modifiers.new('d','DECIMATE'); d.ratio=maks/len(o.data.polygons); o=jadikan(o)
    b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces)
    if b.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(b,faces=b.faces)
    b.to_mesh(o.data); b.free()
    if bobot: warnai(o,bobot)
    return catat(o,m)
def warnai(o,bobot):
    me=o.data; q=np.array([o.matrix_world@v.co for v in me.vertices]); n=np.array([v.normal for v in me.vertices]); w=np.clip(bobot(q,n),0,1); s=np.maximum(1,w.sum(1,keepdims=True)); w=w/s
    a=me.color_attributes.new('Color','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([w,np.ones((len(w),1))],1).astype(np.float32).ravel()); me.color_attributes.active_color=a
def mulus(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def bidang2(poli,skala=160,ox=2.0,oz=.6,w=640,h=640,blur=2.2):  # jarak bertanda dari gambar datar (x, z)
    im=np.zeros((h,w),np.uint8); cv2.fillPoly(im,[np.array([[(x+ox)*skala,(z-oz)*skala] for x,z in poli],np.int32)],255,lineType=cv2.LINE_AA)
    if blur: im=cv2.GaussianBlur(im,(0,0),blur)
    b=(im>127).astype(np.uint8); d=(cv2.distanceTransform(1-b,cv2.DIST_L2,5)-cv2.distanceTransform(b,cv2.DIST_L2,5))/skala; d=cv2.GaussianBlur(d.astype(np.float32),(0,0),1.6)
    def f(x,z): return map_coordinates(d,[((z-oz)*skala).ravel(),((x+ox)*skala).ravel()],order=1,mode='nearest').reshape(x.shape)
    return f
px=lambda x,y:((x-453)*.0112,(383-y)*.0112)   # titik di character sheet tampak depan menjadi satuan model

# ================= KEPALA API =================
LIDAH=halus_rantai([((.04,.14,2.28),.92),((.20,.12,2.72),.62),((.36,.08,3.06),.44),((.45,.02,3.38),.300),((.36,-.05,3.66),.170),((.10,-.10,3.88),.075),((-.10,-.12,3.94),.012)])
KIRI=halus_rantai([((-.84,.04,2.20),.40),((-1.00,.00,2.56),.215),((-.98,-.04,2.84),.115),((-.80,-.08,3.06),.055),((-.68,-.10,3.12),.012)]); KANAN=halus_rantai([((.86,.04,2.16),.42),((1.05,.00,2.50),.215),((1.07,-.04,2.76),.115),((.96,-.08,2.98),.050),((.86,-.10,3.07),.012)]); BLKG=halus_rantai([((-.10,.72,2.22),.44),((-.12,1.02,2.56),.25),((-.06,1.13,2.84),.13),((.06,1.04,3.06),.05),((.12,.96,3.14),.012)])
KUNCIR=halus_rantai([((-.10,-1.16,2.30),.015),((-.17,-1.10,2.44),.095),((-.22,-1.00,2.58),.155),((-.13,-.84,2.76),.205),((.12,-.66,2.92),.200),((.36,-.50,3.10),.150),((.47,-.36,3.32),.085),((.44,-.26,3.52),.015)])
BUKA=bidang2([px(*q) for q in [(394,292),(381,250),(374,225),(373,205),(378,189),(389,175),(401,163),(410,141),(415,158),(424,171),(437,184),(447,168),(457,137),(465,156),(478,169),(497,181),(512,194),(521,208),(530,178),(535,205),(535,226),(528,250),(512,292)]])
MUKA=((0,-.28,1.92),(.985,.90,.87))
def kepala0(p): d=elips(p,(0,.02,2.04),(1.22,1.13,.79)); d=smin(d,rantai(p,LIDAH),.13); d=smin(d,rantai(p,KIRI),.09); d=smin(d,rantai(p,KANAN),.09); return smin(d,rantai(p,BLKG),.10)
def tudung(p): d=smax(kepala0(p),-np.maximum(BUKA(p[...,0],p[...,2]),(p[...,1]+.15)),.045); return smin(d,rantai(p,KUNCIR),.030)
def bobot_api(q,n):
    x,y,z=q.T; dl=rantai(q[:,None,:],KUNCIR)[:,0]; dep=mulus(-.2,-.7,y); tepi=BUKA(x,z); R=np.abs(x)/1.22
    kun=.95*mulus(.10,-.02,dl)*(1-.85*mulus(2.95,3.35,z))                      # kuncir kuning di dahi
    kun=np.maximum(kun,.90*dep*mulus(.26,.0,tepi)*mulus(2.75,2.0,z))              # cahaya di tepi wajah
    kun=np.maximum(kun,.62*mulus(1.75,1.30,z))                                    # pangkal api
    kun=np.maximum(kun,.40*mulus(.55,0,np.hypot(x-.05,z-1.95))*mulus(.4,1.0,y))   # belakang kepala
    mer=np.maximum(.98*mulus(2.45,3.25,z),.90*mulus(.60,.98,R)*mulus(1.50,2.25,z)); mer=np.maximum(mer,.55*mulus(2.2,2.9,z)*mulus(.1,.9,y)); mer=mer*(1-.80*np.clip(kun/.9,0,1))
    kun=np.where(z>3.0,kun*(1-mulus(3.0,3.5,z)*.7),kun); return np.stack([mer,np.clip(1-mer-kun,0,1),kun],1)
di('kepala','dasar'); pahat(tudung,((-1.45,1.45),(-1.35,1.45),(1.12,4.06)),.026,'api',15000,bobot_api)
def bobot_muka(q,n):
    x,y,z=q.T; t=BUKA(x,z); k=.95*mulus(-.20,.02,t)+.30*mulus(1.62,1.28,z); j=.42*mulus(-.07,.05,t); p=sum(mulus(1,.25,np.hypot((x-s*.625)/.205,(z-1.70)/.150)) for s in S)*.36; return np.stack([p,j,np.clip(k,0,.95)*(1-p)],1)
pahat(lambda p:elips(p,*MUKA),((-1.05,1.05),(-1.25,-.05),(1.05,2.82)),.036,'wajah',5200,bobot_muka)
def tempel(f2,m,tebal,kt,naik=0,maks=700,bobot=None,lk=.013): return pahat(lambda p:smax(f2(p[...,0],p[...,2]),np.abs(elips(p,*MUKA)-naik)-tebal,.022),kt,lk,m,maks,bobot)
def ov(cx,cz,rx,rz,a=0):
    c,s=math.cos(a),math.sin(a)
    def f(x,z): u=((x-cx)*c+(z-cz)*s)/rx; v=(-(x-cx)*s+(z-cz)*c)/rz; r=np.hypot(u,v); return (r-1)*min(rx,rz)*.9
    return f
def dimuka(x,z,naik=0): c,r=MUKA; return c[1]-r[1]*math.sqrt(max(0,1-((x-c[0])/r[0])**2-((z-c[2])/r[2])**2))-naik
for s in S:
    cx=s*.42; kt=((cx-.2,cx+.2),(-1.30,-.75),(1.72,2.28)); di('mata'+sisi(s),'mata_buka'); tempel(ov(cx,2.0,.128,.215,-s*.10),'mata',.030,kt,.004,900,lambda q,n:np.stack([.95*mulus(1.98,1.80,q[:,2]),0*q[:,0],0*q[:,0]],1)); tempel(ov(cx+.040,2.105,.040,.053,-.2),'kilau',.012,kt,.036,220); tempel(ov(cx-.045,1.885,.020,.026),'kilau',.010,kt,.034,120)
    lk=[(cx+t*.145,2.0+(.085 if True else 0)*(1-(t)**2)-.035) for t in (-1,-.5,0,.5,1)]; di('mata'+sisi(s),'mata_senang'); tali([(x,dimuka(x,z,.012),z) for x,z in lk],.027,'mata',[.55,1,1.15,1,.55]); di('mata'+sisi(s),'mata_tidur'); tali([(x,dimuka(x,z,.012),z) for x,z in [(cx+t*.150,1.975-.075*(1-t*t)+.02) for t in (-1,-.5,0,.5,1)]],.025,'mata',[.55,1,1.15,1,.55])
    di('alis'+sisi(s),'mata_buka'); tali([(x,dimuka(x,z,.022),z) for x,z in [(s*.565,2.325),(s*.45,2.268),(s*.315,2.185)]],.023,'alis',[.45,1.15,.75])
di('kepala','mulut_tawa'); M0=bidang2([(-.185,1.905)]+[(-.09,1.888),(.0,1.882),(.09,1.888)]+[(.185,1.905)]+[(.182*math.cos(a)*(1-.12*math.sin(a)),1.87-.285*math.sin(a)) for a in np.linspace(.0,pi,18)],blur=2); tempel(M0,'mulut',.024,((-.26,.26),(-1.32,-.9),(1.50,1.98)),.004,900); L0=ov(0,1.600,.150,.105); tempel(lambda x,z:np.maximum(L0(x,z),M0(x,z)+.018),'lidah',.016,((-.26,.26),(-1.32,-.9),(1.50,1.98)),.030,500)
di('kepala','mulut_senyum'); tali([(x,dimuka(x,z,.012),z) for x,z in ((-.105,1.835),(-.05,1.795),(0,1.783),(.05,1.795),(.105,1.835))],.021,'mulut',[.6,1,1.1,1,.6])
di('kepala','mulut_o'); tempel(ov(0,1.78,.062,.098),'mulut',.024,((-.2,.2),(-1.32,-.9),(1.6,1.96)),.004,500); tempel(ov(0,1.735,.040,.040),'lidah',.014,((-.2,.2),(-1.32,-.9),(1.6,1.96)),.030,200)
di('kepala','mulut_miring'); tali([(x,dimuka(x,z,.012),z) for x,z in ((-.085,1.775),(-.03,1.808),(.03,1.808),(.085,1.775))],.021,'mulut',[.6,1,1,.6])
PC=halus_rantai([((.045,0,-.25),.012),((-.025,0,-.09),.095),((-.01,0,.05),.105),((.055,0,.16),.055),((.075,0,.27),.012)])
for nm,c,sk,mr in (('percikL',(-.60,-.10,3.42),.92,1),('percikR',(1.36,-.05,3.18),1.02,-1)): di(nm,'dasar'); pahat(lambda p:rantai((p-np.array(c))*np.array([mr,1,1])/sk,PC)*sk,((c[0]-.22,c[0]+.22),(c[1]-.2,c[1]+.2),(c[2]-.34,c[2]+.36)),.017,'api',620,lambda q,n:np.stack([.35*mulus(.0,.22,q[:,2]-c[2]),mulus(-.10,.14,q[:,2]-c[2])*.8,mulus(.12,-.12,q[:,2]-c[2])],1))

# ================= BADAN =================
def bobot_badan(q,n): x,y,z=q.T; pr=mulus(.52,.05,np.hypot(x/1.0,(z-.66)/.72))*mulus(-.1,-.42,y); mer=.22*mulus(.45,.62,np.abs(x))+.25*mulus(.95,1.2,z); return np.stack([mer*(1-pr),np.clip(1-mer-pr*.95,0,1)*.80,.20+.50*pr*(1-pr)],1)*np.array([[1,1,1]])*(1-.62*pr[:,None])
di('badan','dasar'); pahat(lambda p:smin(elips(p,(0,0,.70),(.640,.52,.50)),elips(p,(0,0,1.08),(.44,.38,.30)),.20),((-.80,.80),(-.68,.68),(.10,1.45)),.034,'badan',2800,bobot_badan)
bk=lambda q,n:np.stack([.10+0*q[:,0],.82-.15*mulus(.35,0,q[:,2]),.10+.20*mulus(.35,0,q[:,2])],1)
for s in S:
    di('paha'+sisi(s),'dasar'); pahat(lambda p:smax(rantai(p,[((s*.34,0,.56),.300),((s*.405,-.01,.20),.292)]),-(p[...,2]-.0),.09),((s*.38-.42,s*.38+.42),(-.48,.42),(-.06,.92)),.030,'badan',1500,bk)
    di('bahu'+sisi(s),'dasar'); pahat(lambda p:rantai(p,[((s*.48,-.02,1.0),.180),((s*.65,-.05,.79),.186)]),((min(s*.2,s*.9),max(s*.2,s*.9)),(-.3,.25),(.52,1.25)),.028,'badan',700,bk)
    di('siku'+sisi(s),'dasar'); pahat(lambda p:smin(rantai(p,[((s*.65,-.05,.79),.186),((s*.78,-.09,.57),.228)]),rantai(p,[((s*.70,-.22,.62),.105),((s*.65,-.31,.68),.070)]),.05),((min(s*.35,s*1.05),max(s*.35,s*1.05)),(-.45,.2),(.28,1.05)),.026,'badan',1100,bk)

# ================= SYAL, LAMBANG, JUBAH =================
def gelang(p,cz,Rx,Ry,r,tx,ty,cx=0,cy=0,rz=None):  # cincin lonjong yang miring
    q=p-np.array([cx,cy,cz]); z=q[...,2]-q[...,0]*ty-q[...,1]*tx; a=np.arctan2(q[...,1]/Ry,q[...,0]/Rx); dx=q[...,0]-Rx*np.cos(a); dy=q[...,1]-Ry*np.sin(a); return np.sqrt(dx*dx+dy*dy+(z*(r/(rz or r)))**2)-r*(1+.10*np.sin(a*3+cz*9))
di('badan','dasar'); pahat(lambda p:smin(smin(gelang(p,1.255,.70,.63,.135,.05,-.03),gelang(p,1.135,.775,.70,.135,.10,.07),.035),gelang(p,1.03,.74,.66,.105,.14,-.10,.03,-.03),.03),((-1.05,1.05),(-1.0,1.0),(.78,1.50)),.028,'kain',6500)
G=[(155,697),(102,699),(72,740),(98,774),(142,772),(158,736),(118,736),(110,751),(134,751),(130,758),(106,758),(93,739),(111,715),(146,713)]
def huruf(P,sk,p,rot,m,tb=.042,bv=.016):
    c=bpy.data.curves.new('g','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=tb; c.bevel_depth=bv; c.bevel_resolution=3; s=c.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
    for i,(x,y) in enumerate(P): s.points[i].co=((x-115)*sk,(736-y)*sk,0,1)
    o=bpy.data.objects.new('g',c); bpy.context.collection.objects.link(o); o.location=p; o.rotation_euler=rot; return catat(o,m,False)
huruf(G,.0058,(.30,-.915,1.115),(pi/2-.10,0,.30),'emas',.045,.020)
def jub(u,v,luar=0):
    th=-1.66+3.62*u; fl=mulus(.60,1,np.array(u)).item(); fk=mulus(.35,0,np.array(u)).item(); R=.70+.44*v**1.1; lp=.085*math.sin(u*15.5+1.1)*v**1.5
    x=math.sin(th)*(R+lp)*1.05+.52*fl*v**1.6-.16*fk*v**1.6; y=.02+math.cos(th)*(R+lp)-.05*fl*v; z=1.10-.86*v+.055*math.sin(u*15.5+2.5)*v**1.6+.40*fl*v**2.2+.10*fk*v**2
    return (x+math.sin(th)*luar,y+math.cos(th)*luar,z)
di('jubah','b_jubah'); lembar(lambda u,v:jub(u,v*.91),44,12,'kain',.030); lembar(lambda u,v:jub(u,.88+v*.12,.004),44,2,'emas',.050)

# ================= HIASAN KEPALA =================
def pindah(mulai,dari,ke,sk):  # ukuran hiasan disesuaikan ke kepala api
    for x in SEMUA[mulai:]: x[0].data=x[0].data.copy(); o=jadikan(x[0]); x[0]=o; o.data.transform(Matrix.Translation(ke)@Matrix.Diagonal((*sk,1))@Matrix.Translation(-Vector(dari)))
n0=len(SEMUA)
di('kepala','h_google'); tali([(-.82,.02,2.78),(-.61,-.52,2.82),(0,-.83,2.85),(.61,-.52,2.82),(.82,.02,2.78)],.056,'tali')
for s in S: silinder((s*.235,-.825,2.875),.200,.13,'emas',(pi/2-.12,0,s*.22),.03); bola((s*.245,-.890,2.880),(.155,.050,.155),'kaca',(-.12,0,s*.22))
di('kepala','h_headset'); tali([(-.87,.02,2.46),(-.76,.04,3.08),(0,.06,3.50),(.76,.04,3.08),(.87,.02,2.46)],.055,'baja')
for s in S: silinder((s*.865,.02,2.40),.200,.13,'aksen',(0,pi/2,0),.045); silinder((s*.935,.02,2.40),.135,.05,'baja',(0,pi/2,0),.02); cincin((s*.955,.02,2.40),.105,.018,'cahaya',(0,pi/2,0),a=28,b=8)
tali([(-.90,-.06,2.28),(-.80,-.46,2.04),(-.42,-.80,1.985)],.022,'baja'); bola((-.40,-.81,1.985),(.052,.044,.044),'aksen')
di('kepala','h_telinga'); tali([(-.87,.02,2.46),(-.78,.04,3.06),(0,.06,3.48),(.78,.04,3.06),(.87,.02,2.46)],.050,'aksen')
for s in S:
    silinder((s*.865,.02,2.40),.205,.14,'aksen',(0,pi/2,0),.05); cincin((s*.945,.02,2.40),.130,.022,'cahaya',(0,pi/2,0),a=28,b=8)
    e=silinder((s*.50,.02,3.46),.215,.34,'aksen',(.05,s*.42,0),.03,sisi=20,r2=.03); e.scale=(1,.52,1); e=silinder((s*.505,-.068,3.45),.130,.22,'cahaya',(.05,s*.42,0),0,sisi=16,r2=.015); e.scale=(1,.4,1)
di('kepala','h_kacamata')
for s in S: bola((s*.285,-.785,2.385),(.225,.050,.158),'kaca2',(-.02,0,s*.22)); cincin((s*.285,-.790,2.385),.205,.022,'baja',(pi/2-.02,0,s*.22),(1.08,.74,1),a=30,b=8); tali([(s*.48,-.755,2.44),(s*.74,-.44,2.45),(s*.84,.02,2.42)],.026,'baja')
tali([(-.085,-.835,2.42),(0,-.845,2.445),(.085,-.835,2.42)],.026,'baja')
di('kepala','h_visor'); lembar(lambda u,v:(math.sin((u-.5)*2.7)*.905,.02-math.cos((u-.5)*2.7)*.895,2.545-v*.31+.03*math.cos((u-.5)*2.7)),24,4,'gelas2',.03); tali([(math.sin(a)*.915,.02-math.cos(a)*.905,2.555+.03*math.cos(a)) for a in (-1.35,-.7,0,.7,1.35)],.020,'cahaya')
for s in S: silinder((s*.885,.0,2.42),.150,.09,'baju2',(0,pi/2,0),.03); cincin((s*.935,.0,2.42),.085,.016,'cahaya',(0,pi/2,0),a=24,b=8)


pindah(n0,(0,0,2.42),(0,-.02,2.05),(1.46,1.46,1.30)); n0=len(SEMUA)
di('kepala','h_mahkota'); cincin((0,.02,3.10),.610,.058,'emas',(-.10,0,0)); silinder((0,.02,3.21),.612,.23,'emas',(-.10,0,0),0,sisi=40,r2=.650)
for i in range(7):
    a=i/7*2*pi; x,y=math.sin(a)*.640,.02-math.cos(a)*.640; z=3.46-y*.10; silinder((x,y,z),.150,.36,'emas',(-.10+math.cos(a)*-.16,math.sin(a)*.16,0),0,sisi=4 if False else 10,r2=.012); bola((x*1.05,y*1.05,z+.195),.055,'emas'); bola((x*1.04,y*1.04,3.22-y*.10),(.064,.064,.064),'aksen' if i%2 else 'kaca')

pindah(n0,(0,.02,3.10),(.27,.06,2.86),(.95,.95,.95))
di('kepala','h_ikat'); cincin((0,.02,2.44),1.0,.085,'aksen',(-.10,0,0),(1.145,1.075,1.15)); cincin((0,.02,2.365),1.0,.024,'emas',(-.10,0,0),(1.185,1.11,1)); lebur([bola((-.62,-.98,2.60),(.17,.10,.20),'aksen',(0,-.5,0)),bola((-.80,-.86,2.44),(.19,.10,.12),'aksen',(0,.4,0)),bola((-.70,-.98,2.46),(.10,.08,.10),'aksen')],'aksen',.028,6,1300); tali([(-.72,-.98,2.42),(-.86,-1.00,2.22),(-.84,-1.02,2.05)],.055,'aksen',[1,1.2,.6])
di('kepala','h_bunga')
for i in range(5): a=i/5*2*pi; bola((.86+math.cos(a)*.145,-.78-math.cos(a)*.06,2.52+math.sin(a)*.150),(.125,.050,.105),'bulu',(0,-a,.62))
bola((.84,-.84,2.52),(.085,.06,.085),'emas'); bola((1.05,-.62,2.36),(.17,.035,.075),'daun',(0,.5,.7)); bola((.66,-.92,2.36),(.15,.035,.07),'daun',(0,2.5,.4))

# ================= PUNGGUNG =================
n0=len(SEMUA)
def paket(p,s,rot): kotak(p,(s,)*3,'kardus',.03,rot,2); kotak(p,(s*1.035,s*.26,s*1.035),'pita',.012,rot,2); kotak(p,(s*.26,s*1.035,s*1.035),'pita',.012,rot,2); m=Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X'); [bola(Vector(p)+m@Vector((k*s*.34,0,s*1.18)),(s*.30,s*.17,s*.20),'pita',(rot[0],rot[1]+k*.5,rot[2])) for k in S]
di('punggung','b_ransel'); kotak((0,.585,1.38),(.475,.245,.50),'tali',.15); kotak((0,.80,1.22),(.31,.10,.21),'tali',.08); kotak((0,.905,1.36),(.075,.02,.055),'emas',.014); kotak((0,.60,1.93),(.44,.185,.115),'kain',.10); [tali([(s*.26,.40,1.97),(s*.26,.80,1.94),(s*.26,.86,1.55)],.028,'emas') for s in S]; paket((-.76,.55,1.60),.205,(0,.12,.25)); tali([(.615,.56,.98),(.66,.53,1.5),(.68,.51,2.04)],.105,'kemeja'); cincin((.645,.535,1.30),.112,.022,'pita',a=26,b=8); cincin((.68,.51,2.04),.060,.016,'pita',a=20,b=8)

pindah(n0,(0,.585,1.38),(0,.70,.88),(1.12,1.0,1.0)); n0=len(SEMUA)
for s in S:
    di('sayap'+sisi(s),'b_sayap'); bola((s*.18,.55,1.52),(.13,.11,.15),'emas')
    for i in range(6):
        a=1.02-.31*i; L=2.05-.19*i; q=[(s*(.18+math.cos(a)*L*t),.56+.16*t+.03*i,1.50+math.sin(a)*L*t+.24*math.sin(t*pi)) for t in (0,.35,.72,1)]; tali(q,.150,'bulu',[.45,1.15,.98,.16],res=8,bres=3)
    tali([(s*.16,.50,1.50),(s*.66,.54,2.10),(s*1.12,.62,2.86)],.062,'emas',[1.1,1,.5],res=8)

pindah(n0,(0,.52,1.50),(0,.56,1.02),(1.05,1,1.0)); n0=len(SEMUA)
di('punggung','b_jet'); kotak((0,.52,1.42),(.20,.12,.30),'baja',.07)
for s in S: silinder((s*.27,.62,1.42),.195,.66,'baju2',bev=.05); setengah((s*.27,.62,1.74),(.195,.195,.22),'aksen',bidang=(0,0,-1)); silinder((s*.27,.62,1.00),.125,.20,'baja',bev=.02,r2=.175) if False else silinder((s*.27,.62,.99),.195,.20,'baja',bev=.02,r2=.120); cincin((s*.27,.62,1.62),.200,.022,'emas',a=30,b=8); cincin((s*.27,.62,1.24),.200,.022,'emas',a=30,b=8); kotak((s*.50,.64,1.20),(.075,.022,.15),'aksen',.02,(0,-s*.35,0))


pindah(n0,(0,.52,1.42),(0,.62,.86),(1.05,1,.95))

# ================= SATUKAN DAN KIRIM =================
kel={}
for o,sd,g,m in SEMUA: kel.setdefault((sd,g,m),[]).append(o)
tot=0; hit={}
for (sd,g,m),L in kel.items():
    L=[jadikan(o) for o in L]; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]
    if len(L)>1: bpy.ops.object.join()
    o=bpy.context.object; me=o.data
    b=bmesh.new(); b.from_mesh(me); bmesh.ops.triangulate(b,faces=b.faces)
    uv=b.loops.layers.uv.get('UVMap') or b.loops.layers.uv.new('UVMap'); cx=0
    for f in b.faces:   # proyeksi tabung, supaya motif kain mengalir di badan dan lengan
        us=[]
        for l in f.loops: us.append(math.atan2(l.vert.co.x-cx,-l.vert.co.y)/(2*pi))
        if max(us)-min(us)>.5: us=[u+1 if u<0 else u for u in us]
        for l,u in zip(f.loops,us): l[uv].uv=(u*(4 if cx==0 else 2),l.vert.co.z*1.6)
    b.to_mesh(me); b.free()
    for k in [x.name for x in me.uv_layers if x.name!='UVMap']: me.uv_layers.remove(me.uv_layers[k])
    n=len(me.polygons); tot+=n; hit[g]=hit.get(g,0)+n
    o.name=f'{g}__{m}__{sd}'; o['g']=g; o['m']=m; p=SENDI[sd]; bpy.context.view_layer.update(); w=o.matrix_world.copy(); o.parent=p; o.matrix_parent_inverse=Matrix(); o.matrix_world=w
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    # titik asal di sendinya
    d=o.location.copy(); me.transform(Matrix.Translation(d)); o.location=(0,0,0)
print('segitiga',tot,sorted(hit.items(),key=lambda x:-x[1]))
bpy.ops.export_scene.gltf(export_vertex_color='ACTIVE',export_all_vertex_colors=False,filepath=KE,export_format='GLB',export_extras=True,export_yup=True,export_apply=False,export_animations=False,export_materials='EXPORT',export_tangents=False,export_cameras=False,export_lights=False)
