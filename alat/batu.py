# BATU: merender 12 batu rank hari bersih. Satu keluarga dengan batu rank GenFX, bentuknya dirancang untuk GIFARGO.
# Pakai: python3 alat/batu.py [semua|1,5,12] [ukuran] [sampel]
import bpy,math,sys,os,random
from math import sin,cos,pi,sqrt
from mathutils import Vector,Matrix,Euler
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIL=sys.argv[1] if len(sys.argv)>1 else 'semua'; UK=int(sys.argv[2]) if len(sys.argv)>2 else 480; SM=int(sys.argv[3]) if len(sys.argv)>3 else 160
def lin(h): h=h.lstrip('#'); return tuple((lambda c: c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
def mat(n): m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; return m,t,t.nodes['Principled BSDF'].inputs,t.nodes['Principled BSDF']
def kaca(c,ior=1.77,r=.0,disp=.35,emi=0,pekat=None,kep=1.2):
    m,t,I,b=mat('kaca'); I['Base Color'].default_value=(1,1,1,1) if pekat else lin(c); I['Roughness'].default_value=r; I['IOR'].default_value=ior; I['Transmission Weight'].default_value=1; I['Transmission Dispersion Scale'].default_value=disp; I['Transmission Dispersion Abbe Number'].default_value=24
    if emi: I['Emission Color'].default_value=lin(c); I['Emission Strength'].default_value=emi
    if pekat: v=t.nodes.new('ShaderNodeVolumeAbsorption'); v.inputs['Color'].default_value=lin(pekat); v.inputs['Density'].default_value=kep; t.links.new(v.outputs[0],t.nodes['Material Output'].inputs['Volume'])
    return m
def logam(c,r=.18,bump=0,skala=6,c2=None):
    m,t,I,b=mat('logam'); I['Base Color'].default_value=lin(c); I['Metallic'].default_value=1; I['Roughness'].default_value=r
    if bump or c2:
        n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=skala; n.inputs['Detail'].default_value=5; co=t.nodes.new('ShaderNodeTexCoord'); t.links.new(co.outputs['Object'],n.inputs['Vector'])
        if bump: bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.05; t.links.new(n.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],I['Normal'])
        if c2: cr=t.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.40; cr.color_ramp.elements[0].color=lin(c2); cr.color_ramp.elements[1].position=.60; cr.color_ramp.elements[1].color=lin(c); t.links.new(n.outputs[0],cr.inputs[0]); t.links.new(cr.outputs[0],I['Base Color'])
    return m
def mesh(v,f,m,lok=(0,0,0),rot=(0,0,0),sk=1,bev=0,halus=False):
    d=bpy.data.meshes.new('m'); d.from_pydata([tuple(x) for x in v],[],f); d.validate(); d.update(); o=bpy.data.objects.new('m',d); bpy.context.collection.objects.link(o); d.materials.append(m); o.location=lok; o.rotation_euler=rot; o.scale=(sk,)*3 if not isinstance(sk,tuple) else sk
    import bmesh; b=bmesh.new(); b.from_mesh(d); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(d); b.free()
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=2; q.limit_method='ANGLE'; q.angle_limit=.3
    if halus: [setattr(p,'use_smooth',True) for p in d.polygons]
    return o
def cembung(P,m,**k): # selubung cembung dari titik-titik
    import bmesh; b=bmesh.new(); [b.verts.new(p) for p in P]; bmesh.ops.convex_hull(b,input=b.verts); bmesh.ops.delete(b,geom=[v for v in b.verts if not v.link_faces],context='VERTS'); bmesh.ops.dissolve_limit(b,angle_limit=.02,verts=b.verts,edges=b.edges); d=bpy.data.meshes.new('h'); b.to_mesh(d); b.free(); o=bpy.data.objects.new('h',d); bpy.context.collection.objects.link(o); d.materials.append(m); o.location=k.get('lok',(0,0,0)); o.rotation_euler=k.get('rot',(0,0,0)); s=k.get('sk',1); o.scale=(s,)*3 if not isinstance(s,tuple) else s
    if k.get('bev'): q=o.modifiers.new('b','BEVEL'); q.width=k['bev']; q.segments=2; q.limit_method='ANGLE'; q.angle_limit=.25
    return o
# potongan brilian. R(sudut) memberi jari-jari garis luar, jadi bisa bulat, oval, atau hati. Meja menghadap -y
def brilian(R,m,meja=.55,mahkota=.34,paviliun=.86,sabuk=.05,n=8,lok=(0,0,0),rot=(0,0,0),sk=1,tengah=(0,0)):
    def p(a,k,y): r=R(a)*k; return (tengah[0]*(1-k)+sin(a)*r,y,tengah[1]*(1-k)+cos(a)*r)
    d=2*pi/n; V=[]; F=[]; ix=lambda q:(V.append(q),len(V)-1)[1]
    T=[ix(p(i*d,meja,-mahkota)) for i in range(n)]; K=[ix(p((i+.5)*d,.80,-mahkota*.60)) for i in range(n)]; G=[ix(p(i*d/2,1,0)) for i in range(2*n)]; H=[ix(p(i*d/2,1,sabuk)) for i in range(2*n)]; L=[ix(p(i*d,.34,sabuk+paviliun*.70)) for i in range(n)]; C=ix((tengah[0],sabuk+paviliun,tengah[1]))
    F.append(tuple(T)); N=2*n
    for i in range(n):
        j=(i+1)%n; g=(2*i+1)%N; F+=[(T[i],T[j],K[i]),(K[i],G[g],G[2*i]),(K[i],G[(2*i+2)%N],G[g]),(T[i],K[i],G[2*i],K[i-1])]
        F+=[(H[2*i],H[g],L[i]),(H[g],H[(2*i+2)%N],L[j]),(H[g],L[j],C,L[i])]
    for i in range(N): j=(i+1)%N; F.append((G[i],G[j],H[j],H[i]))
    return mesh(V,F,m,lok,rot,sk)
def prisma(r,h,ujung,m,n=6,lok=(0,0,0),rot=(0,0,0),sk=1,dua=False,bev=.012,acak=0,sd=1): # kristal bersisi enam berujung runcing
    random.seed(sd); z0=-h/2; z1=h/2; g=[1+(random.random()-.5)*acak for _ in range(n)]; B=[(cos(i*2*pi/n)*r*g[i],sin(i*2*pi/n)*r*g[i],z0) for i in range(n)]; T=[(cos(i*2*pi/n)*r*g[i],sin(i*2*pi/n)*r*g[i],z1+(random.random()-.5)*acak*.5) for i in range(n)]; o=(random.random()-.5)*acak*r; V=B+T+[(o,o*.4,z1+ujung)]+([(0,0,z0-ujung)] if dua else []); F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(n+i,n+(i+1)%n,2*n) for i in range(n)]
    F+=[((i+1)%n,i,2*n+1) for i in range(n)] if dua else [tuple(range(n))[::-1]]; return mesh(V,F,m,lok,rot,sk,bev)
def okta(k=.32): P=[]; [P.append((s*a[0],s*a[1],s*a[2])) for s in(-1,1) for a in[(1,0,0),(0,1,0),(0,0,1)]]; Q=[]; [Q.append(tuple(P[i][c]*(1-k)+P[j][c]*k for c in range(3))) for i in range(6) for j in range(6) if i!=j and any(P[i][c]!=-P[j][c] for c in range(3))]; return Q
def kubus(s=1): return [(x*s,y*s,z*s) for x in(-1,1) for y in(-1,1) for z in(-1,1)]
def serpih(sd,sk,n=34,runcing=0): # pecahan kaca gunung api: titik acak di elipsoid, lalu diiris
    random.seed(sd); P=[]
    for _ in range(n): u=random.random()*2-1; a=random.random()*2*pi; r=sqrt(1-u*u)*(1-runcing*max(0,u)); P.append((cos(a)*r*sk[0],sin(a)*r*sk[1],u*sk[2]))
    return P
def panggung(lens=95,eks=.1,rim=('#FFFFFF','#FFFFFF'),env=.10):
    s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(env,env,env*1.12,1)
    def lampu(l,uk,e,c,t=(0,0,0)): d=bpy.data.lights.new('l','AREA'); d.shape='RECTANGLE'; d.size,d.size_y=uk; d.energy=e; d.color=lin(c)[:3]; o=bpy.data.objects.new('l',d); bpy.context.collection.objects.link(o); o.location=l; o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
    lampu((-3,-5,4.5),(3,2.4),520,'#FFF8EE'); lampu((4,-4,1),(1.2,4),260,'#E6EEFF'); lampu((0,-7,-4),(5,1),160,'#FFFFFF'); lampu((-4.4,1.5,0),(1.4,4),320,rim[0]); lampu((4.6,1.8,2),(1.4,4),320,rim[1]); lampu((0,3.5,4.6),(4,1.4),420,'#FFFFFF'); lampu((-1.2,-12,2.6),(5,2.6),520,'#FFFFFF'); lampu((0,6,0),(3.4,3.4),240,'#FFFFFF'); lampu((5,-9,5),(3,3),300,'#FFFFFF'); lampu((-6,-8,-1),(2,5),260,'#FFFFFF')
    d=bpy.data.cameras.new('k'); d.lens=lens; k=bpy.data.objects.new('k',d); bpy.context.collection.objects.link(k); k.location=(0,-9.6,0); k.rotation_euler=(pi/2,0,0); s.camera=k; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=SM; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=14; s.cycles.transmission_bounces=14; s.cycles.sample_clamp_indirect=6; s.cycles.caustics_refractive=True; s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=UK; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.exposure=eks
def jejer(P,f): [f(*p) for p in P]
def hati(a): # jari-jari garis luar hati terhadap pusatnya
    best=0
    for i in range(400):
        t=i/400*2*pi; x=sin(t)**3; z=.86*cos(t)-.34*cos(2*t)-.13*cos(3*t)-.05*cos(4*t)+.12; b=math.atan2(x,z)%(2*pi); dd=abs((b-a%(2*pi)+pi)%(2*pi)-pi)
        if dd<.02: best=max(best,sqrt(x*x+z*z))
    return best or 1
def buat(n):
    if n==1: # perunggu: gugusan oktahedron tembaga, sedikit berkarat hijau
        m=logam('#F0955A',.16,.05,5,'#D9783F'); O=okta(.24)
        jejer([((0,-.1,.08),(.3,.5,.2),.92),((-.66,.05,-.30),(.9,.2,.6),.66),((.66,.0,-.26),(.2,1.1,.4),.68),((-.42,.1,.60),(.5,.1,1),.54),((.48,.1,.58),(1.1,.4,.1),.52),((.02,-.35,-.62),(.4,.9,.8),.58),((-.90,.2,.26),(.1,.6,.9),.36),((.94,.2,.26),(.8,.3,.2),.34)],lambda l,r,s:cembung(O,m,lok=l,rot=r,sk=s,bev=.02)); panggung(102,.20,('#FFB37A','#FFE0C2'),.30)
    if n==2: # perak: tangga persegi yang tumbuh berpilin
        m=logam('#E9EEF6',.13); T=[((0,-.1,-.12),(.95,-.12,.55),1.42),((-.80,.35,.34),(1.0,-.55,.2),.74),((.80,.35,.30),(.95,.55,1.0),.78)]
        for l,r,s in T:
            for i in range(6):
                q=1-i*.15; e=Euler(r).to_matrix(); p=e@Vector((0,0,.52*s*i*.30)); a=.20*q
                for u,v,w,h in[(0,1-a,1,a),(0,-1+a,1,a),(1-a,0,a,1),(-1+a,0,a,1)]: cembung([((u+x*w)*q,(v+y*h)*q,z*.13) for x in(-1,1) for y in(-1,1) for z in(-1,1)],m,lok=tuple(Vector(l)+p*1.0),rot=r,sk=.62*s,bev=.02)
            cembung([(x*.98,y*.98,z*.1-.06) for x in(-1,1) for y in(-1,1) for z in(-1,1)],m,lok=l,rot=r,sk=.62*s,bev=.02)
        panggung(100,.10,('#BFD0FF','#FFFFFF'),.42)
    if n==3: # emas: bongkah emas yang halus, dibentuk sungai
        m=logam('#FFC02E',.21,.8,3.0); mb=bpy.data.metaballs.new('b'); mb.resolution=.05; mb.render_resolution=.035; o=bpy.data.objects.new('b',mb); bpy.context.collection.objects.link(o); mb.materials.append(m)
        for x,y,z,r in[(0,0,0,1.25),(-.56,.05,.34,.86),(.62,0,.06,1.0),(.30,-.1,.62,.70),(-.42,-.15,-.46,.86),(.44,.05,-.44,.74),(-.92,.1,-.06,.50),(1.10,.1,-.16,.52),(-.12,-.3,.30,.6)]: e=mb.elements.new(); e.co=(x,y,z); e.radius=r
        panggung(116,.42,('#FFE9A0','#FFF6D8'),.17)
    if n==4: # platina: tiga kubus yang tumbuh saling menembus
        m=logam('#BFEBFA',.10); jejer([((-.08,0,-.12),(.60,.12,.62),.82),((.62,.0,.52),(.35,.55,.25),.50),((-.74,-.05,.56),(.8,.2,1.0),.42),((.60,-.25,-.72),(.2,.5,.7),.38),((-.86,.1,-.72),(.5,.4,.2),.28)],lambda l,r,s:cembung(kubus(),m,lok=l,rot=r,sk=s,bev=.06)); panggung(98,.05,('#4FD8FF','#C9F6FF'),.17)
    if n==5: # zamrud: prisma segi enam, bentuk kristal aslinya
        m=kaca('#12B45E',1.62,.0,.25,.015); jejer([((0,0,.05),(0,.10,.25),.50,1.75,.10,1),((-.72,.15,-.38),(.05,-.30,.6),.34,1.15,.08,2),((.70,.1,-.34),(-.05,.36,.1),.36,1.25,.08,3),((.28,-.35,-.72),(.1,.22,.9),.22,.70,.06,4),((-.30,-.35,-.80),(.1,-.16,.3),.20,.58,.06,5)],lambda l,r,q,h,u,sd:prisma(q,h,u,m,lok=l,rot=r,sd=sd,bev=.03)); panggung(100,.55,('#7CFFC0','#D8FFE9'),.14)
    if n==6: # safir: bipiramida, seperti tong berujung runcing
        m=kaca('#2B5BFF',1.77,.0,.3,.12); V=[(0,0,1.32),(0,0,-1.32)]; F=[]; N=8
        for z,r in[(.52,.62),(0,.86),(-.52,.62)]: V+=[(cos((i+(.5 if z else 0))*2*pi/N)*r,sin((i+(.5 if z else 0))*2*pi/N)*r,z) for i in range(N)]
        cembung(V,m,rot=(.10,-.20,.3)); panggung(108,.65,('#7FB0FF','#C8DCFF'),.16)
    if n==7: brilian(hati,kaca('#FF1F42',1.77,.0,.3,.03),.52,.34,.80,n=10,tengah=(0,-.06),rot=(.08,0,.16),sk=1.10); panggung(104,.45,('#FF7A94','#FFD6DE'))
    if n==8: # ametis: rongga penuh kristal ungu
        m=kaca('#A648F2',1.55,.0,.2,.02); b=logam('#6B5A7A',.85,.8,7,'#3E3150'); b.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=0; o=cembung(serpih(3,(1.18,.62,.42),60),b,lok=(0,.18,-.92),bev=.05); random.seed(5)
        for i in range(15): a=-1.02+i*2.04/14; h=1.55-abs(a)*.62+random.random()*.22; prisma(.21+random.random()*.09,h,.34,m,lok=(sin(a)*(.32+h*.42),-.12+(i%3)*.16-.1,-.86+cos(a)*(h*.52)),rot=((i%3-1)*.14,a*.92,random.random()),sd=i,bev=.012)
        panggung(98,.55,('#E0A0FF','#F6DCFF'),.16)
    if n==9: brilian(lambda a:1.18,kaca('#FFFFFF',2.42,.0,.9),.56,.36,.92,rot=(-1.32,0,.2),lok=(0,0,.16)); panggung(104,.42,('#BFE4FF','#FFFFFF'),.62)
    if n==10: # opal hitam: kepingan warna kecil yang berpindah halus di atas dasar gelap
        m,t,I,b=mat('opal'); N=t.nodes.new; Lk=t.links.new; co=N('ShaderNodeTexCoord'); v=N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=8.5; v.inputs['Randomness'].default_value=.9; ns=N('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.25; ns.inputs['Detail'].default_value=1; Lk(co.outputs['Object'],v.inputs['Vector']); Lk(co.outputs['Object'],ns.inputs['Vector']); sp=N('ShaderNodeSeparateColor'); Lk(v.outputs['Color'],sp.inputs[0])
        a=N('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.34; k=N('ShaderNodeMath'); k.operation='MULTIPLY_ADD'; k.inputs[1].default_value=2.1; k.inputs[2].default_value=-.72; Lk(ns.outputs[0],k.inputs[0]); Lk(sp.outputs[0],a.inputs[0]); Lk(k.outputs[0],a.inputs[2]); cr=N('ShaderNodeValToRGB'); E=cr.color_ramp.elements; W=[(0,'#2A1BA8'),(.18,'#1C5BFF'),(.34,'#08C7E8'),(.50,'#19E59A'),(.64,'#C6F03A'),(.76,'#FFB12E'),(.88,'#FF4B5C'),(1,'#D93BFF')]; E[0].color=lin(W[0][1]); E[1].color=lin(W[-1][1])
        for q,w in W[1:-1]: E.new(q).color=lin(w)
        Lk(a.outputs[0],cr.inputs[0]); dk=N('ShaderNodeMath'); dk.operation='MULTIPLY_ADD'; dk.inputs[1].default_value=1.25; dk.inputs[2].default_value=.06; Lk(sp.outputs[1],dk.inputs[0]); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lin('#0A0C24'); Lk(dk.outputs[0],mx.inputs[0]); Lk(cr.outputs[0],mx.inputs[7]); Lk(mx.outputs[2],I['Base Color']); Lk(mx.outputs[2],I['Emission Color']); I['Emission Strength'].default_value=.5; I['Roughness'].default_value=.3; I['Coat Weight'].default_value=1; I['Coat Roughness'].default_value=.02; I['Metallic'].default_value=.5
        bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.scale=(1.18,.62,.98); o.rotation_euler=(.1,-.35,.1); o.data.materials.append(m); o.scale=(1.2,.6,.95); panggung(108,.10,('#A98CFF','#8CF0FF'))
    if n in(11,12): # obsidian: kaca gunung api dengan pecahan melengkung
        m,t,I,b=mat('obs'); I['Base Color'].default_value=lin('#1B1722' if n==11 else '#0E070B'); I['Roughness'].default_value=.10; I['Specular IOR Level'].default_value=.9; I['Coat Weight'].default_value=1; I['Coat Roughness'].default_value=.02; co=t.nodes.new('ShaderNodeTexCoord'); wv=t.nodes.new('ShaderNodeTexWave'); wv.wave_type='RINGS'; wv.inputs['Scale'].default_value=1.7; wv.inputs['Distortion'].default_value=2.5; bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.04; t.links.new(co.outputs['Object'],wv.inputs['Vector']); t.links.new(wv.outputs[1],bp.inputs['Height']); t.links.new(bp.outputs[0],I['Normal'])
        if n==11:
            jejer([((0,0,.12),(.1,.12,.3),(.72,.46,1.24),8,70),((-.70,.1,-.36),(.1,-.42,.5),(.44,.32,.84),12,46),((.72,.05,-.42),(-.1,.46,.2),(.46,.32,.78),21,46),((.10,-.30,-.86),(.2,.1,.4),(.52,.34,.38),33,40)],lambda l,r,s,sd,nn:cembung(serpih(sd,s,nn,.72),m,lok=l,rot=r)); panggung(98,.75,('#FFA95C','#8FB4FF'),.13)
        else:
            v=t.nodes.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=1.9; ns=t.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=3; mx=t.nodes.new('ShaderNodeMixRGB'); mx.inputs[0].default_value=.12; t.links.new(co.outputs['Object'],mx.inputs[1]); t.links.new(ns.outputs[1],mx.inputs[2]); t.links.new(mx.outputs[0],v.inputs['Vector']); cr=t.nodes.new('ShaderNodeValToRGB'); E=cr.color_ramp.elements; E[0].position=0; E[0].color=(1,1,1,1); E[1].position=.040; E[1].color=(0,0,0,1); t.links.new(v.outputs[0],cr.inputs[0]); mt=t.nodes.new('ShaderNodeMath'); mt.operation='MULTIPLY'; mt.inputs[1].default_value=2.0; t.links.new(cr.outputs[0],mt.inputs[0]); I['Emission Color'].default_value=lin('#FF1535'); t.links.new(mt.outputs[0],I['Emission Strength'])
            jejer([((0,-.05,.26),(.05,.04,.2),(.60,.42,1.36),8),((-.52,.08,.0),(.05,-.34,.5),(.42,.32,1.10),12),((.54,.08,-.02),(-.05,.36,.2),(.42,.32,1.08),21),((-.92,.16,-.42),(.1,-.72,.1),(.32,.26,.76),5),((.94,.16,-.42),(.1,.74,.8),(.32,.26,.76),17),((0,-.34,-.80),(.2,.1,.4),(.74,.34,.40),33)],lambda l,r,s,sd:cembung(serpih(sd,s,26,.80),m,lok=l,rot=r)); panggung(92,.45,('#FF2B55','#8A4BFF'),.24)
os.makedirs('/tmp/uji/batu',exist_ok=True); os.makedirs(A+'/img/batu',exist_ok=True)
from PIL import Image
for n in(range(1,13) if PIL=='semua' else [int(x) for x in PIL.split(',')]):
    bpy.ops.wm.read_factory_settings(use_empty=True); buat(n); f=f'/tmp/uji/batu/{n}.png'; s=bpy.context.scene; s.render.filepath=f; bpy.ops.render.render(write_still=True); im=Image.open(f).convert('RGBA'); b=im.getbbox(); print('batu',n,b)
    w=max(b[2]-b[0],b[3]-b[1]); c=((b[0]+b[2])/2,(b[1]+b[3])/2); q=w/2*1.05; im=im.crop((int(c[0]-q),int(c[1]-q),int(c[0]+q),int(c[1]+q))).resize((400,400),Image.LANCZOS); im.save(f'{A}/img/batu/{n}.webp',quality=90); im.resize((112,112),Image.LANCZOS).save(f'{A}/img/batu/{n}k.webp',quality=90)
