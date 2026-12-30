# LENCANA: merender 12 medali dan 7 ikon krom pelangi. Tiap medali punya bingkai, lambang, dan warna sendiri. Bentuknya dirancang untuk GIFARGO.
# Pakai: python3 alat/lencana.py [semua|m-air,m-kaki,i-kerja,...] [ukuran] [sampel]
import bpy,math,sys,os,random
from math import sin,cos,pi
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIL=sys.argv[1] if len(sys.argv)>1 else 'semua'; UK=int(sys.argv[2]) if len(sys.argv)>2 else 512; SM=int(sys.argv[3]) if len(sys.argv)>3 else 72
def lin(h): h=h.lstrip('#'); return tuple((lambda c: c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
def bersih(): bpy.ops.wm.read_factory_settings(use_empty=True)
MAT={}
def bahan(n,c,m=1.,r=.2,film=0,emi=0,coat=0,emic=None,var=0):
    k=(n,c,m,r,film,emi,coat,var)
    if k in MAT: return MAT[k]
    x=bpy.data.materials.new(n); x.use_nodes=True; t=x.node_tree; b=t.nodes['Principled BSDF']; I=b.inputs; I['Base Color'].default_value=lin(c); I['Metallic'].default_value=m; I['Roughness'].default_value=r; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.04
    if emi: I['Emission Color'].default_value=lin(emic or c); I['Emission Strength'].default_value=emi
    if film: # krom pelangi: warna bergeser menurut arah permukaan dan sedikit gelombang
        lw=t.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value=.42; ge=t.nodes.new('ShaderNodeNewGeometry'); ns=t.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=.85; ns.inputs['Detail'].default_value=1; ns.inputs['Distortion'].default_value=1.2; ad=t.nodes.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=1.75; cr=t.nodes.new('ShaderNodeValToRGB'); ad2=t.nodes.new('ShaderNodeMath'); ad2.operation='ADD'; ad2.inputs[1].default_value=-.62+(film%7)*.02
        E=cr.color_ramp.elements; W=[(0,'#FFFFFF'),(.16,'#BFF6FF'),(.30,'#35D6FF'),(.44,'#5B6CFF'),(.57,'#C05BFF'),(.70,'#FF7AC8'),(.83,'#FFD07A'),(1,'#FFFFFF')]
        E[0].position,E[0].color=0,lin(W[0][1]); E[1].position,E[1].color=1,lin(W[-1][1])
        for q,w in W[1:-1]: z=E.new(q); z.color=lin(w)
        t.links.new(ge.outputs['Position'],ns.inputs['Vector']); t.links.new(ns.outputs[0],ad.inputs[0]); t.links.new(lw.outputs['Facing'],ad.inputs[2]); t.links.new(ad.outputs[0],ad2.inputs[0]); t.links.new(ad2.outputs[0],cr.inputs[0]); t.links.new(cr.outputs[0],I['Base Color'])
    if var: # tiap faset permata sedikit berbeda terangnya
        at=t.nodes.new('ShaderNodeAttribute'); at.attribute_name='fas'; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lin(c); mx.inputs[7].default_value=lin(var); t.links.new(at.outputs['Fac'],mx.inputs[0]); t.links.new(mx.outputs[2],I['Base Color']); t.links.new(mx.outputs[2],I['Emission Color'])
    MAT[k]=x; return x
def objek(d,m,lok=(0,0,0),rot=(0,0,0),sk=1): o=bpy.data.objects.new('o',d); bpy.context.collection.objects.link(o); d.materials.append(m); o.location=lok; o.rotation_euler=rot; o.scale=(sk,)*3 if not isinstance(sk,tuple) else sk; return o
# pelat dari garis 2D (x,z). y negatif menghadap kamera
def pelat(garis,m,tebal=.10,bev=.05,y=0,res=4,rz=0,lok=(0,0),sk=1,tutup=True):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=tebal/2; c.bevel_depth=bev; c.bevel_resolution=res
    for g in (garis if isinstance(garis[0][0],(tuple,list)) else [garis]):
        s=c.splines.new('POLY'); s.points.add(len(g)-1); s.use_cyclic_u=True
        for i,(a,b) in enumerate(g): s.points[i].co=(a,b,0,1)
    o=objek(c,m,(lok[0],y,lok[1]),(pi/2,-rz,0),sk)
    # gabungkan sudut dengan bayangan halus
    for s in c.splines: s.use_smooth=True
    return o
def tabung(p,r,m,y=0,cyc=False,jari=None):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.use_fill_caps=True; s=c.splines.new('NURBS' if not cyc else 'POLY'); s.points.add(len(p)-1); s.use_cyclic_u=cyc; s.use_endpoint_u=True; s.order_u=3
    for i,q in enumerate(p): s.points[i].co=(q[0],y+(q[2] if len(q)>2 else 0),q[1],1); s.points[i].radius=(jari[i] if jari else 1)
    s.use_smooth=True; return objek(c,m)
def bola(l,r,m,sk=(1,1,1)): 
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36,ring_count=20,radius=r,location=l); o=bpy.context.object; o.scale=sk; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def poli(n,r,a0=0,sx=1,sz=1): return [(sin(a0+i*2*pi/n)*r*sx,cos(a0+i*2*pi/n)*r*sz) for i in range(n)]
def skala(g,k,kz=None): return [(x*k,z*(kz or k)) for x,z in g]
def bintang(n,R,r,a0=0): return [(sin(a0+i*pi/n)*(R if i%2==0 else r),cos(a0+i*pi/n)*(R if i%2==0 else r)) for i in range(2*n)]
# perisai: bahu sedikit melengkung, meruncing ke bawah
def perisai(w=1.0,h=1.2):
    P=[(0,h*.86)]; P+=[(w*(.16+.62*t),h*(.86-.10*t+.0*t)-h*.05*sin(t*pi)) for t in [i/8 for i in range(1,9)]]
    P+=[(w*(.78+.17*sin(t*pi/2)),h*(.76-.14*t)) for t in [.35,.7,1]]
    P+=[(w*(.95*cos(t*pi/2)**.72),h*(.62-1.62*t**1.02)) for t in [i/22 for i in range(1,22)]]; P+=[(0,-h*1.02)]
    return P+[(-x,z) for x,z in P[1:-1]][::-1]
def permata(g,m,h=.26,meja=.56,y=0,lok=(0,0),sk=1,geser=(0,0)): # garis luar jadi permata berfaset
    n=len(g); v=[(x*sk,0,z*sk) for x,z in g]+[(x*sk*.80+0,-h*.62*sk,z*sk*.80) for x,z in [((g[i][0]+g[(i+1)%n][0])/2,(g[i][1]+g[(i+1)%n][1])/2) for i in range(n)]]+[(x*sk*meja+geser[0],-h*sk,z*sk*meja+geser[1]) for x,z in g]
    f=[]; 
    for i in range(n): j=(i+1)%n; f+=[(i,j,n+i),(n+i,j,2*n+j),(n+i,2*n+j,2*n+i),(i,n+i,2*n+i)]
    f.append(tuple(range(2*n,3*n))); me=bpy.data.meshes.new('p'); me.from_pydata(v,[],f); me.update(); at=me.attributes.new('fas','FLOAT','FACE'); random.seed(7)
    for i,q in enumerate(me.polygons): nn=q.normal; at.data[i].value=max(0,min(1,.20+.50*(-nn.x*.6+nn.z*.8)+(random.random()-.5)*.30 if i<len(f)-1 else .22))
    o=objek(me,m,(lok[0],y,lok[1])); d=o.modifiers.new('b','BEVEL'); d.width=.012*sk; d.segments=2; d.limit_method='ANGLE'; return o
def bulu(L,w): # satu helai sayap, pangkal di (0,0) mengarah ke +x
    a=[(0,-w*.35),(L*.30,-w*.62),(L*.66,-w*.55),(L*.90,-w*.16),(L,.10*w+w*.30)]; b=[(L*.78,w*.42),(L*.44,w*.50),(L*.12,w*.42),(0,w*.30)]
    return halus(a+b,5)
def halus(p,k): # catmull-rom tertutup
    n=len(p); o=[]
    for i in range(n):
        p0,p1,p2,p3=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        for s in range(k): t=s/k; o.append(tuple(.5*((2*p1[d])+(-p0[d]+p2[d])*t+(2*p0[d]-5*p1[d]+4*p2[d]-p3[d])*t*t+(-p0[d]+3*p1[d]-3*p2[d]+p3[d])*t**3) for d in(0,1)))
    return o
def sayap(n,L,m,m2,lapis=1,z0=.10,naik=1.0):
    for s in(-1,1):
        for l in range(lapis):
            for i in range(n-l):
                f=i/max(1,n-1); a=(.92*naik-f*1.12)-(l*.10); p=L*(1-.42*f)*(1-.30*l); w=.23*(1-.18*f)*(1-.1*l); g=[(s*x,z) for x,z in bulu(p,w)]; g=g if s>0 else g[::-1]
                pelat(g,m if l==0 else m2,.045,.022,y=.20-.055*l+.018*i-.10*l,rz=0,lok=(0,0)).matrix_world
                o=bpy.context.collection.objects[-1]; o.rotation_euler=(pi/2,-s*a,0); o.location=(s*(.66-.04*l),o.location.y,z0+.34-f*.70-l*.05)
def nyala(R): return halus([(0,R*1.30),(R*.34,R*.62),(R*.66,R*.02),(R*.52,-R*.62),(0,-R*.92),(-R*.52,-R*.62),(-R*.62,-R*.02),(-R*.30,R*.30),(-R*.16,R*.72)],6)
def mahkota(m,mp,z=1.18,s=1.0,y=-.02):
    g=[(-.52,-.16),(-.60,.30),(-.30,.08),(0,.46),(.30,.08),(.60,.30),(.52,-.16)]; pelat([(x*s,q*s) for x,q in g][::-1],m,.10,.035,y=y,lok=(0,z)); pelat([(x*s,q*s) for x,q in [(-.54,-.24),(-.54,-.10),(.54,-.10),(.54,-.24)]][::-1],m,.16,.035,y=y,lok=(0,z))
    for x,q in [(-.60,.36),(0,.53),(.60,.36)]: bola((x*s,y,z+q*s),.075*s,m)
    permata(poli(6,.12*s),mp,y=y-.10,lok=(0,z+.06*s))
def dahan(m,n=6): # daun salam yang mekar keluar dari kaki perisai
    for s in(-1,1):
        for i in range(n):
            t=.935-i*.066; x=.95*cos(t*pi/2)**.72; z=1.2*(.62-1.62*t); f=-.80+i*.17; f=f if s>0 else pi-f; k=1.0+.10*i; g=halus([(0,0),(.075*k,.12*k),(0,.32*k),(-.075*k,.12*k)],5); o=pelat(g,m,.035,.018,y=-.02-.012*i,lok=(s*(x-.06),z)); o.rotation_euler=(pi/2,-(f-pi/2),0)
S2=(-1,1)
LG={'perunggu':('#C9743A','#FFB988','#5A2A14'),'perak':('#B9C6D8','#FFFFFF','#2E3A50'),'emas':('#F2A81F','#FFE08A','#6B3206'),'merah':('#E0313F','#FFC24A','#3A0610'),'pelangi':('#F2F2FA','#FFFFFF','#17102E')}
def potong(im,uk=360):
    im=im.convert('RGBA'); b=im.getbbox(); w=max(b[2]-b[0],b[3]-b[1])*.525; cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2; from PIL import Image; return im.crop((int(cx-w),int(cy-w),int(cx+w),int(cy+w))).resize((uk,uk),Image.LANCZOS)
def pita(w1,w2,lebar=.30): # pita gantungan di atas medali
    a=bahan('pita1',w1,0,.6,coat=.2); b=bahan('pita2',w2,0,.6,coat=.2)
    for s in S2: pelat([(s*.10,1.02),(s*(.10+lebar),1.02),(s*(.42+lebar),1.86),(s*.42,1.86)][::s],a,.05,.015,y=.16); pelat([(s*(.10+lebar*.36),1.02),(s*(.10+lebar*.64),1.02),(s*(.42+lebar*.64),1.86),(s*(.42+lebar*.36),1.86)][::s],b,.07,.012,y=.15)
def bunga(n,R,a=.09): return [(sin(t)*R*(1+a*cos(n*t)),cos(t)*R*(1+a*cos(n*t))) for t in [i/180*2*pi for i in range(180)]]
def bingkai(g,M,T,D,k1=.82,k2=.74): pelat([g,skala(g,k1)[::-1]],M,.24,.055,y=0,res=5); pelat([skala(g,k1+.035),skala(g,k2)[::-1]],T,.20,.022,y=-.075); pelat(skala(g,k1),D,.06,.01,y=.06)
def ruas(n,R1,R2,ws,y=-.02): # cincin beruas warna-warni
    for i in range(n): a=i*2*pi/n; b=(i+1)*2*pi/n-.05; K=8; pelat([(sin(a+(b-a)*q/K)*R1,cos(a+(b-a)*q/K)*R1) for q in range(K+1)]+[(sin(b-(b-a)*q/K)*R2,cos(b-(b-a)*q/K)*R2) for q in range(K+1)],bahan('ruas%d'%(i%len(ws)),ws[i%len(ws)],.75,.22,coat=.5),.22,.025,y=y,res=3)
def salam(M,n=8,R=1.0,z=0,dari=.35,sd=2.35,sk=1): # dua dahan daun yang melingkar
    for s in S2:
        for i in range(n):
            a=pi-(dari+(sd-dari)*i/(n-1)); g=halus([(0,0),(.085*sk,.13*sk),(0,.34*sk),(-.085*sk,.13*sk)],5); o=pelat(g,M,.04,.02,y=-.02-.004*i,lok=(s*sin(a)*R,cos(a)*R+z)); f=pi/2-a; f=f+1.05; f=f if s>0 else pi-f; o.rotation_euler=(pi/2,-(f-pi/2),0)
def medali(n):
    P={'ombak':'pelangi','awal':'perunggu','hijau1':'perunggu','biru':'perak','air':'perak','kaki':'perak','hijau7':'perak','tidur':'emas','fokus':'emas','hijau30':'emas','tugas100':'emas','bangkit':'merah','utuh':'pelangi','naga':'merah','phoenix':'merah','semesta':'pelangi','waktu':'pelangi','tempa':'merah','otak':'pelangi'}[n]; l1,l2,l3=LG[P]; f=430 if P=='pelangi' else 0; M=bahan('logam',l1,1,.18,film=f); T=bahan('terang',l2,1,.13,film=f*1.1); G=lambda c,v,e=.14:bahan('permata'+c,c,.3,.08,coat=.4,emi=e,var=v); D=lambda c:bahan('isi'+c,c,.6,.34,coat=.6); E=lambda c,r=.3:bahan('lak'+c,c,.1,r,coat=1); y=-.08
    if n=='awal': # langkah pertama: bendera di puncak bukit
        pita('#E8573F','#FFE7C9'); bingkai(poli(64,1),M,T,D('#6B2E16')); pelat(halus([(-.62,-.46),(-.30,-.10),(0,.08),(.28,-.16),(.62,-.46),(0,-.62)],6),M,.10,.04,y=y); tabung([(0,-.02),(0,.58)],.035,T,y=y-.06); pelat([(.03,.58),(.46,.42),(.03,.24)],E('#FF5A46'),.05,.03,y=y-.06)
    if n=='hijau1': # tunas pertama
        g=poli(6,1.08); bingkai(g,M,T,D('#123B26')); tabung([(0,-.52),(.03,-.20),(0,.06)],.05,T,y=y); [pelat([(s*x,q) for x,q in halus([(0,0),(.30,.05),(.56,.42),(.20,.38)],6)][::s],E('#34D07F' if s>0 else '#7BEFA8'),.08,.04,y=y-.02*s) for s in S2]; pelat(halus([(-.44,-.52),(0,-.40),(.44,-.52),(0,-.64)],6),M,.08,.03,y=y-.02)
    if n=='hijau7': # tujuh daun, satu untuk tiap hari hijau
        g=bunga(7,1.02,.055); bingkai(g,M,T,D('#0E3A2A'))
        for i in range(7): a=i*2*pi/7; permata([(sin(a)*.40+x*cos(a)+z*sin(a),cos(a)*.40-x*sin(a)+z*cos(a)) for x,z in [(0,.30),(.15,.04),(0,-.20),(-.15,.04)]],G('#1FC97A','#C2FFDF'),h=.16,y=y,meja=.45)
        bola((0,y-.02,0),.13,T)
    if n=='hijau30': # pohon yang sudah rimbun
        salam(T,9,1.04,0,.30,2.2,.95); bingkai(poli(64,.92),M,T,D('#0D3A22')); pelat([(-.09,-.58),(.09,-.58),(.06,.0),(-.06,.0)][::-1],bahan('kayu','#A8643A',.2,.4,coat=.4),.10,.03,y=y); [bola((x,y-.03+k*.03,z),r,E(c),(1,.42,1)) for x,z,r,c,k in[(-.24,.06,.25,'#27B868',1),(.24,.06,.25,'#27B868',1),(0,.28,.30,'#3FDD85',0),(0,.02,.22,'#1D9F58',0)]]; [bola((x,y-.17,z),.045,bahan('buah','#FFCF5A',.3,.2,coat=1,emi=.3)) for x,z in[(-.18,.20),(.16,.30),(.04,.06),(.28,.04),(-.28,.0)]]
    if n=='tugas100': # angka 100 di dalam ledakan bintang
        g=bintang(14,1.14,.92); bingkai(g,M,T,D('#7A2708'),.80,.73)
        d=bpy.data.curves.new('t','FONT'); d.body='100'; d.size=.74; d.extrude=.08; d.bevel_depth=.022; d.bevel_resolution=3; d.align_x='CENTER'; d.align_y='CENTER'; d.space_character=.94
        try: d.font=bpy.data.fonts.load('/tmp/uji/Archivo.ttf')
        except Exception: pass
        objek(d,T,(0,y-.04,.02),(pi/2,0,0),(1.0,1,1.18)); pelat([(x,z-.50) for x,z in bintang(5,.12,.055)],T,.05,.02,y=y)
    if n=='kaki': # sepatu bersayap
        g=poli(8,1.08,pi/8); bingkai(g,M,T,D('#3B1D5E')); S=[(-.58,.10),(-.30,.22),(-.18,.10),(.06,.02),(.26,-.12),(.56,-.18),(.64,-.34),(.58,-.40),(-.58,-.40)]; pelat(halus(S,5),E('#FF6A4D'),.20,.05,y=y-.02); pelat(bulatk(.64,.07,.06),E('#FFFFFF'),.24,.03,y=y-.02,lok=(.02,-.45)); [tabung([(-.12+i*.13,.12-i*.055),(.02+i*.13,.0-i*.06)],.024,E('#FFFFFF'),y=y-.17) for i in range(3)]
        for i in range(3): o=pelat([(-x,z) for x,z in bulu(.58-.10*i,.19)][::-1],E('#FFE6A0' if i!=1 else '#FFC85A',.16),.05,.02,y=y-.16+.02*i); o.rotation_euler=(pi/2,.62-.34*i,0); o.location=(-.22,y-.20+.03*i,.12-.06*i)
    if n=='air': # tetes air di atas gelombang
        pita('#2C8BE8','#D9F1FF'); g=poli(64,1); bingkai(g,M,T,D('#0A3358')); permata([(0,.66),(.17,.36),(.35,.06),(.38,-.18),(.26,-.40),(0,-.50),(-.26,-.40),(-.38,-.18),(-.35,.06),(-.17,.36)],G('#1E9BFF','#BDEBFF'),y=y,meja=.5,h=.26); [tabung([(-.72+i*.12,-.50-k*.13+(.05 if i%2 else -.03)) for i in range(13)],.035,E('#9ADBFF'),y=y-.02) for k in range(1)]
    if n=='tidur': # bulan dan bintang di langit malam
        g=bunga(12,1.03,.035); bingkai(g,M,T,D('#1A1550')); o=pelat(sabit(.56,.46,.26),E('#FFE9A8',.2),.14,.045,y=y,lok=(-.06,0)); o.rotation_euler=(pi/2,-.42,0); [pelat([(x+a,z+q2) for x,z in bintang(4,r,r*.36)],T,.05,.02,y=y) for a,q2,r in[(.30,.20,.20),(.42,-.16,.11),(.10,-.06,.08)]]
    if n=='biru': # secangkir istirahat
        pita('#5AA9FF','#FFFFFF'); g=bunga(8,1.0,.03); bingkai(g,M,T,D('#15406E')); pelat(halus([(-.40,.14),(.34,.14),(.30,-.30),(.12,-.46),(-.18,-.46),(-.36,-.30)],4),E('#FFFFFF',.18),.24,.05,y=y); tabung([(.32,.04),(.54,.04),(.56,-.18),(.30,-.24)],.05,E('#FFFFFF',.18),y=y); pelat(bulatk(.52,.045,.04),T,.24,.02,y=y,lok=(-.02,-.56)); pelat([(x*.62-.03,z*.62-.16) for x,z in hati(.30)],E('#FF6B7F'),.04,.02,y=y-.17); [tabung([(-.20+i*.18,.28),(-.26+i*.18,.38),(-.14+i*.18,.50),(-.20+i*.18,.60)],.028,E('#CFE8FF'),y=y) for i in range(3)]
    if n=='fokus': # helm selam: tenggelam dalam satu hal
        ruas(12,1.08,.86,['#FFB02E','#FF7A3D','#2BC4D8','#1E7BE8']); pelat(poli(64,.90),D('#062B45'),.06,.01,y=.05); pelat([poli(64,.88),poli(64,.80)[::-1]],T,.20,.02,y=-.06); bola((0,y+.06,.06),.50,M,(1,.62,1)); pelat(halus([(-.52,-.46),(-.42,-.28),(.42,-.28),(.52,-.46),(0,-.60)],5),M,.30,.05,y=y); pelat([poli(48,.33),poli(48,.24)[::-1]],T,.10,.035,y=y-.33,lok=(0,.08)); bola((0,y-.28,.08),.25,G('#12B8E8','#CFF7FF',.3),(1,.32,1)); [bola((sin(a)*.285,y-.42,.08+cos(a)*.285),.032,M) for a in [i*pi/3 for i in range(6)]]; [bola((x,y-.1,z),r,E('#BFF0FF',.1)) for x,z,r in[(.50,.42,.06),(.60,.24,.04),(-.56,.40,.045)]]
    if n=='bangkit': # api yang terbang lagi
        sayap(5,.92,bahan('bulumerah','#FF6A3D',.85,.2),bahan('buluemas','#FFC24A',1,.18),2,z0=-.10); bingkai(poli(64,.86),M,T,D('#3A0610')); [permata([(x*k,z*k+dz) for x,z in nyala(.50)[::3]],G(c,v,e),h=.16+q*.05,y=y-q*.10,meja=.6) for q,(k,dz,c,v,e) in enumerate([(1,-.02,'#FF3B1F','#FF9A3D',.3),(.62,-.14,'#FFB02E','#FFF0A8',.6)])]
    if n=='utuh': # lima kemampuan mengelilingi satu bintang
        sayap(6,1.04,M,bahan('bulu2','#FFFFFF',1,.16,film=470),2,z0=-.10); g=poli(10,.98); bingkai(g,M,T,D('#17102E')); pelat(bintang(5,.40,.18),bahan('krom','#FFFFFF',1,.06,film=520),.14,.05,y=y,res=6)
        for i,(c,v) in enumerate([('#FF5A46','#FFC7B8'),('#FFB02E','#FFF0B0'),('#22C97C','#C2FFDF'),('#2E8BFF','#C4E2FF'),('#A052FF','#E6CCFF')]): a=i*2*pi/5; permata(poli(8,.155),G(c,v,.25),h=.14,y=y-.02,meja=.5,lok=(sin(a)*.56,cos(a)*.56))
        mahkota(T,G('#FF3D8F','#FFD0E6',.3),z=1.08,s=.56)
    if n=='naga': # mata naga di tengah sisik
        g=poli(9,1.08); bingkai(g,M,T,D('#2A0608')); [permata([(sin(a)*.62+x*cos(a)+z*sin(a),cos(a)*.62-x*sin(a)+z*cos(a)) for x,z in [(0,.19),(.13,.02),(0,-.17),(-.13,.02)]],G(['#FF4A2A','#C81E1A'][i%2],'#FFC29A',.25),h=.13,y=y,meja=.42) for i,a in enumerate([k*2*pi/12 for k in range(12)])]; e=halus([(-.44,0),(-.20,.22),(.10,.24),(.44,.04),(.18,-.20),(-.14,-.20)],7); pelat(e,E('#FFC83A',.14),.14,.05,y=y-.05); pelat(halus([(0,.22),(.065,0),(0,-.20),(-.065,0)],6),bahan('celah','#1A0406',.2,.2,coat=1),.05,.015,y=y-.24); bola((-.10,y-.28,.10),.04,bahan('kilat','#FFFFFF',.1,.1,emi=2)); [ (lambda o:None)(tabung([(s*.16,.96),(s*.34,1.26),(s*.70,1.52)],.075,T,y=.02)) for s in S2]; [tabung([(s*.36,1.24),(s*.62,1.24)],.045,T,y=.02) for s in S2]
    if n=='phoenix': # bulu ekor dan dua sayap api
        sayap(6,1.02,bahan('buluapi','#FF7A2A',.8,.2),bahan('buluemas2','#FFD25A',1,.16),2,z0=-.08); bingkai(bunga(10,.92,.04),M,T,D('#3A0A1E')); [pelat([(x*k,z*k+dz) for x,z in halus([(0,.62),(.22,.20),(.26,-.14),(.0,-.60),(-.26,-.14),(-.22,.20)],6)],E(c,e),.07,.03,y=y-q*.07) for q,(k,dz,c,e) in enumerate([(1,0,'#FF3E1F',.2),(.70,-.03,'#FF9A2A',.2),(.42,-.06,'#FFE28A',.2)])]; tabung([(0,.40),(0,-.74)],.028,T,y=y-.26); permata(poli(8,.13),G('#5AE0FF','#E8FCFF',.5),h=.12,y=y-.22,meja=.5,lok=(0,-.06)); mahkota(T,G('#FFB02E','#FFF0A8',.3),z=1.04,s=.50)
    if n=='semesta': # planet bercincin di antara bintang
        ruas(16,1.10,.92,['#7A5AFF','#E05AC0','#4F9AFF','#FFB8F0']); pelat(poli(64,.94),D('#0C0830'),.06,.01,y=.05); pelat([poli(64,.93),poli(64,.86)[::-1]],T,.18,.02,y=-.06); bola((0,y-.05,0),.42,G('#8A4AF0','#F0C8FF',.25)); o=pelat([poli(64,.70),poli(64,.53)[::-1]],M,.02,.022,y=y-.05); o.rotation_euler=(pi/2-1.12,.30,0); [pelat([(x+a,z+q) for x,z in bintang(4,r,r*.34)],T,.05,.02,y=y) for a,q,r in ((.56,.50,.17),(-.58,-.48,.14),(-.52,.54,.10),(.60,-.40,.09))]
    if n=='waktu': # jam di dalam gir
        N=16; g=[(sin(a)*R,cos(a)*R) for i in range(N) for a,R in [((i+.08)*2*pi/N,1.12),((i+.46)*2*pi/N,1.12),((i+.56)*2*pi/N,.98),((i+.98)*2*pi/N,.98)]]; bingkai(g,M,T,D('#101C44'),.80,.72); [pelat([(sin(a)*.60-cos(a)*w,cos(a)*.60+sin(a)*w),(sin(a)*.60+cos(a)*w,cos(a)*.60-sin(a)*w),(sin(a)*L+cos(a)*w,cos(a)*L-sin(a)*w),(sin(a)*L-cos(a)*w,cos(a)*L+sin(a)*w)][::-1],T,.05,.012,y=y) for i in range(12) for a,L,w in [(i*pi/6,.44 if i%3==0 else .52,.030 if i%3==0 else .018)]]; tabung([(0,0),(-.24,.26)],.045,T,y=y-.10); tabung([(0,0),(.16,.50)],.030,T,y=y-.14); permata(poli(8,.12),G('#FF6AA8','#FFD6E8',.4),h=.12,y=y-.16,meja=.5); mahkota(T,G('#6FB4FF','#E0F0FF',.3),z=1.16,s=.44)
    if n=='ombak': # gelombang memeluk bulan purnama di dalam cakram berduri. Yang paling langka
        sayap(7,1.12,bahan('bulub','#2E6BFF',.95,.14,film=300),bahan('bulue','#FFE6A8',1,.12),2,z0=-.02); pelat(bintang(20,1.14,.93),T,.09,.035,y=.07); bingkai(poli(64,.96),bahan('krom2','#FFFFFF',1,.08,film=520),T,D('#080E36')); [permata(poli(6,.062),G('#3AD8FF','#EAFDFF',.6),h=.07,y=-.13,meja=.5,lok=(sin(a)*.865,cos(a)*.865)) for a in [i*2*pi/16+.196 for i in range(16)]]
        bola((.17,y+.02,.02),.27,E('#FFF0C4',.75),(1,.42,1)); [bola((.17+a,y-.09,.02+b),r,E('#EFCF92',.4),(1,.25,1)) for a,b,r in ((-.08,.08,.05),(.09,-.05,.06),(.03,.14,.03))]
        for q,(k,dx,dz,c,e) in enumerate([(1,0,0,'#0F3FC4',.10),(.86,.035,-.045,'#1E7CF2',.16),(.70,.06,-.10,'#4AC8FA',.24),(.50,.07,-.19,'#C8F8FF',.34)]):
            L=[(-.66,-.26),(-.64,.10),(-.48,.42),(-.16,.60),(.20,.58),(.47,.36),(.54,.06),(.44,-.02),(.38,.20),(.18,.38),(-.06,.34),(-.20,.14),(-.20,-.12),(-.02,-.32),(.30,-.40),(.64,-.32),(.56,-.52),(.24,-.66),(-.14,-.66),(-.46,-.52)]
            if q: L=[(-.66,-.26),(-.62,.08),(-.46,.36),(-.18,.52),(.10,.50),(-.02,.38),(-.16,.24),(-.24,.04),(-.20,-.16),(-.02,-.34),(.30,-.42),(.62,-.36),(.50,-.54),(.22,-.64),(-.14,-.64),(-.44,-.50)]
            pelat(halus([(x*k+dx-(1-k)*.30,z*k+dz-(1-k)*.10) for x,z in L],5),E(c,e),.09,.035,y=y+.03-q*.055)
        BU=E('#FFFFFF',.35); [bola((x,y-.10,z),r,BU,(1,.6,1)) for x,z,r in ((-.60,.26,.055),(-.50,.42,.07),(-.36,.54,.08),(-.20,.62,.075),(-.03,.66,.085),(.14,.65,.07),(.30,.58,.08),(.44,.45,.07),(.53,.30,.06),(.57,.14,.05),(.53,.0,.04))]; [pelat(halus([(x+a*k,z+b*k) for a,b in ((0,0),(.05,.10),(.02,.20),(.13,.16),(.12,.04))],5),BU,.06,.02,y=y-.08) for x,z,k in ((-.44,.50,.8),(-.12,.68,.9),(.22,.64,.9),(.50,.40,.8))]
        mahkota(T,G('#5AE8FF','#F4FFFF',.6),z=1.10,s=.66)
    if n=='tempa': # palu di atas landasan, dengan nyala di belakang
        salam(T,9,1.04,0,.30,2.2,.95); bingkai(poli(8,.98,pi/8),M,T,D('#1C1016')); pelat([(x,z+.02) for x,z in nyala(.60)],E('#FF5A1A',.2),.06,.03,y=y+.02); pelat([(x*.6,z*.6-.10) for x,z in nyala(.60)],E('#FFC24A',.2),.06,.03,y=y-.03); K2=bahan('baja','#C8D2E4',1,.16); pelat([(-.60,-.16),(.40,-.16),(.40,-.30),(.16,-.36),(.20,-.52),(.36,-.62),(-.36,-.62),(-.20,-.52),(-.16,-.36),(-.34,-.32)][::-1],K2,.20,.035,y=y-.12); o=pelat(bulatk(.27,.15,.04),K2,.26,.03,y=y-.22,lok=(.16,.42)); o.rotation_euler=(pi/2,.62,0); o=pelat(bulatk(.045,.36,.03),bahan('gagang','#A8643A',.2,.4,coat=.5),.08,.02,y=y-.20,lok=(-.02,.14)); o.rotation_euler=(pi/2,.62,0)
    if n=='otak': # otak bercahaya di atas buku terbuka
        salam(T,10,1.06,0,.26,2.45,1); g=poli(12,.98); bingkai(g,M,T,D('#1A1048'))
        for s in S2: h=halus([(s*x*.42,z*.42+.20) for x,z in [(.05,.92),(.40,1.02),(.70,.82),(.98,.60),(.94,.26),(1.10,-.06),(.94,-.40),(.66,-.60),(.46,-.80),(.05,-.80)]][::s],6); pelat(h,E('#FF6AB4',.2),.16,.07,y=y-.04); tabung(halus([(s*x*.42,z*.42+.20) for x,z in [(.30,.62),(.56,.48),(.52,.18),(.28,.10),(.40,-.16),(.66,-.18)]],5)[:26],.026,E('#FFD0E8',.2),y=y-.26); b=[(0,-.34),(s*.30,-.26),(s*.62,-.32),(s*.62,-.60),(s*.30,-.54),(0,-.64)]; pelat(b if s<0 else b[::-1],E('#FFF6E0',.25),.10,.025,y=y-.10)
        mahkota(T,G('#4FE0FF','#E8FCFF',.4),z=1.12,s=.48)
def sabit(R,r,d): # bulan sabit: lingkaran besar dikurangi lingkaran kecil yang bergeser ke kanan
    x=(R*R-r*r+d*d)/(2*d); a=math.acos(x/R); b=math.atan2(math.sqrt(max(0,R*R-x*x)),x-d); K=30
    return [(cos(a+(2*pi-2*a)*i/K)*R,sin(a+(2*pi-2*a)*i/K)*R) for i in range(K+1)]+[(d+cos(t)*r,sin(t)*r) for t in [-b-(2*pi-2*b)*i/K+0 for i in range(1,K)]]

def bulatk(w,h,r,k=6): # persegi bersudut bulat
    o=[]
    for cx,cz,a in[(w-r,h-r,0),(w-r,-h+r,pi/2),(-w+r,-h+r,pi),(-w+r,h-r,3*pi/2)]: o+=[(cx+sin(a+i/k*pi/2)*r,cz+cos(a+i/k*pi/2)*r) for i in range(k+1)]
    return o
def hati(R): return [(R*1.04*sin(t)**3*1.0,R*(.86*cos(t)-.33*cos(2*t)-.13*cos(3*t)-.06*cos(4*t))+.06) for t in [i/56*2*pi for i in range(56)]]
def ikon(n):
    C=bahan('krom','#F4F5FF',1,.07,film=470); H=bahan('gelap','#0E0A1C',.9,.12,film=380,coat=1)
    if n=='kerja': pelat([bulatk(1.0,.68,.22),bulatk(.82,.50,.12)[::-1]],C,.30,.10,lok=(0,-.16),res=7); pelat(bulatk(.80,.48,.12),H,.26,.05,y=.0,lok=(0,-.16)); tabung([(-.40,.50),(-.40,.86),(-.28,.98),(.28,.98),(.40,.86),(.40,.50)],.10,C); pelat(bulatk(.18,.16,.06),C,.24,.06,y=-.16,lok=(0,-.12),res=6); tabung([(-.8,-.10),(.8,-.10)],.05,C,y=-.16)
    if n=='tubuh': k=[(.34,1.10),(-.70,-.16),(-.10,-.12),(-.34,-1.10),(.70,.18),(.10,.14)]; tabung(k,.15,C,cyc=True); pelat(k,H,.12,.02)
    if n=='relasi': tabung(hati(1.0),.17,C,cyc=True); pelat(skala(hati(1.0),.94),H,.10,.02)
    if n=='karya':
        for g,m,y in [([(-.20,-.62),(-.20,.62),(.20,.62),(.20,-.62)][::1],C,0),([(-.20,-.66),(.20,-.66),(0,-1.10)][::-1],H,0),([(-.20,.70),(-.20,.98),(.20,.98),(.20,.70)],C,0)]: o=pelat(g,m,.22,.10,y=y,res=7); o.rotation_euler=(pi/2,pi*.22,0); a=pi*.22; 
        for s,t in [(.62,.72)]: pelat(bintang(4,.30,.08),C,.08,.04,lok=(-s,t),res=6)
    if n=='belajar':
        for s in S2: g=[(0,.62),(s*.34,.76),(s*.72,.76),(s*1.06,.64),(s*1.06,-.60),(s*.72,-.50),(s*.34,-.50),(0,-.66)]; g=halus(g,1) if False else g; g=g if s<0 else g; pelat([g,[(x*.80+s*.10,z*.76+.02) for x,z in g][::-1]],C,.16,.085,res=7).rotation_euler=(pi/2,0,-s*.16); pelat([(x*.82+s*.09,z*.78+.02) for x,z in g],H,.12,.03,y=.03).rotation_euler=(pi/2,0,-s*.16)
        tabung([(0,.66),(0,-.70)],.075,C,y=-.06)
    if n=='finansial':   # koin dengan panah naik
        lk=poli(48,1.06); pelat([lk,skala(lk,.80)[::-1]],C,.26,.09,res=7); pelat(skala(lk,.80),H,.18,.02,y=.02); tabung([(-.46,-.34),(-.14,.02),(.10,-.20),(.46,.34)],.075,C,y=-.14); tabung([(.16,.38),(.48,.38),(.48,.06)],.075,C,y=-.14)
    if n=='mental':      # otak: dua belahan bergelombang
        for s in S2: g=halus([(s*x,z) for x,z in [(.06,.92),(.40,1.02),(.70,.82),(.98,.60),(.94,.26),(1.10,-.06),(.94,-.40),(.66,-.60),(.46,-.92),(.10,-.92)]][::s],6); tabung(g,.10,C,cyc=True); pelat(skala(g,.97),H,.12,.03,y=.03); tabung(halus([(s*x,z) for x,z in [(.30,.62),(.56,.48),(.52,.18),(.28,.10),(.40,-.16),(.66,-.18)]],5)[:26],.055,C,y=-.10); tabung([(s*.30,-.40),(s*.44,-.56)],.055,C,y=-.10)
    if n=='spiritual':   # matahari terbit di atas garis cakrawala
        g=[(math.cos(t)*.56,math.sin(t)*.56-.30) for t in [i*pi/30 for i in range(31)]]; pelat(g[::-1],H,.16,.03); tabung(g,.10,C); tabung([(-1.04,-.34),(1.04,-.34)],.10,C); tabung([(-.62,-.70),(.62,-.70)],.085,C); tabung([(-.28,-1.02),(.28,-1.02)],.075,C); [tabung([(math.cos(t)*.86,math.sin(t)*.86-.30),(math.cos(t)*1.18,math.sin(t)*1.18-.30)],.085,C) for t in (pi*.12,pi*.31,pi*.5,pi*.69,pi*.88)]
    if n=='gembok': pelat([bulatk(.76,.60,.24),bulatk(.58,.42,.14)[::-1]],C,.34,.10,lok=(0,-.38),res=7); pelat(bulatk(.58,.42,.14),H,.28,.05,lok=(0,-.38)); tabung([(-.46,.16),(-.46,.60),(-.40,.92),(0,1.12),(.40,.92),(.46,.60),(.46,.16)],.12,C); bola((0,-.22,-.30),.12,C); pelat([(-.05,-.30),(.05,-.30),(.09,-.62),(-.09,-.62)][::-1],C,.10,.03,y=-.20)
    if n=='bintang': pelat(bintang(4,1.16,.34),C,.16,.12,res=8); pelat(bintang(4,.62,.2,pi/4),C,.12,.07,y=.05,res=7)
def panggung(film):
    s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.13,.12,.16,1) if not film else (.34,.34,.42,1); w.node_tree.nodes['Background'].inputs[1].default_value=1
    def lampu(l,uk,e,c,t=(0,0,0)):
        d=bpy.data.lights.new('l','AREA'); d.shape='RECTANGLE'; d.size,d.size_y=uk; d.energy=e; d.color=lin(c)[:3]; o=bpy.data.objects.new('l',d); bpy.context.collection.objects.link(o); o.location=l; from mathutils import Vector; o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler(); return o
    lampu((-3.2,-4.5,4.2),(3.2,2.2),420,'#FFF6EA'); lampu((3.8,-3.6,1.2),(1.2,4.2),150,'#DCE8FF'); lampu((0,-6.5,-3.6),(5,1.2),110,'#FFD9C2'); lampu((-4.2,1.2,-.6),(1.5,4),260,'#FF8FC0' if not film else '#FF5FD0'); lampu((4.4,1.6,2.2),(1.5,4),260,'#7FB8FF' if not film else '#4FD8FF'); lampu((0,2.6,4.4),(4,1.4),240,'#FFFFFF')
    lampu((-1.6,-13,3.4),(7,3.6),900,'#FFFFFF',(0,0,.3)); lampu((3.4,-13,-2.2),(2.4,4),240,'#FFE6D2' if not film else '#C9D6FF')
    d=bpy.data.cameras.new('k'); d.lens=85; k=bpy.data.objects.new('k',d); bpy.context.collection.objects.link(k); k.location=(0,-9.6,.95); k.rotation_euler=(pi/2-.092,0,0); s.camera=k; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=SM; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=5; s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=UK; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.exposure=.25
    return k
def jalankan(nm):
    global MAT; bersih(); MAT={}; ic=nm.startswith('i-')
    if ic: ikon(nm[2:]); k=panggung(1); k.data.lens=86 if nm=='i-bintang' else 92 if nm=='i-mental' else 104; k.location=(0,-9.6,.05); k.rotation_euler=(pi/2,0,0); bpy.context.scene.render.resolution_x=bpy.context.scene.render.resolution_y=min(UK,256)
    else: medali(nm[2:]); k=panggung(nm in('m-utuh','m-semesta','m-waktu','m-otak','m-ombak')); k.data.lens=92; k.location=(0,-9.6,.95)
    if ic: # ikon sedikit menoleh supaya ketebalannya terlihat
        for o in list(bpy.context.collection.objects):
            if o.type in('CURVE','MESH'): o.matrix_world=__import__('mathutils').Matrix.Rotation(.34,4,'Z')@__import__('mathutils').Matrix.Rotation(.10,4,'X')@(bpy.context.view_layer.update() or o.matrix_world)
    s=bpy.context.scene; f=f'/tmp/uji/len/{nm}.png'; s.render.filepath=f; bpy.ops.render.render(write_still=True)
    from PIL import Image; os.makedirs(A+'/img/medali',exist_ok=True); os.makedirs(A+'/img/ikon3d',exist_ok=True); im=Image.open(f); b=im.getbbox(); print(nm,b); (im.resize((160,160),Image.LANCZOS).save(f'{A}/img/ikon3d/{nm[2:]}.webp',quality=90) if ic else potong(im).save(f'{A}/img/medali/{nm[2:]}.webp',quality=90))
os.makedirs('/tmp/uji/len',exist_ok=True)
L=['m-'+x for x in('awal','hijau1','hijau7','hijau30','tugas100','kaki','air','tidur','bangkit','biru','fokus','utuh','naga','phoenix','semesta','waktu','tempa','otak','ombak')]+['i-'+x for x in('kerja','karya','tubuh','belajar','relasi','finansial','mental','spiritual','gembok','bintang')]
for nm in (L if PIL=='semua' else PIL.split(',')): jalankan(nm)
