# Membuat tiga garis langit kota untuk mode malam: gaya Jakarta, New York, dan Tokyo. Bentuknya umum, dipahat sendiri, dan hanya dirender malam hari.
# Pakai: python3 alat/langit_kota.py [sampel]
import sys, os, math, random
_a=sys.argv[:]; sys.argv=['kota','x']; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kota as K, bpy, numpy as np
from kota import kotak, tabung, bola, mat, lin, BR
from PIL import Image
sys.argv=_a; SM=int(_a[1]) if len(_a)>1 else 40; pi=math.pi; LB,TG=1500,360
def jendela_mat(dasar,C,isi=.42,u=.115,v=.135,ln=.0,kuat=1.25):   # dinding penuh jendela: sebagian menyala, warnanya acak
    m=bpy.data.materials.new('j'); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links.new; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(dasar),1); b.inputs['Roughness'].default_value=.55
    g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],s.inputs[0]); M=lambda o,a,c=None:(lambda n:(setattr(n,'operation',o),[L(q,n.inputs[i]) if not isinstance(q,(int,float)) else setattr(n.inputs[i],'default_value',q) for i,q in enumerate((a,c)) if q is not None],n.outputs[0])[-1])(N.new('ShaderNodeMath'))
    h=M('ADD',s.outputs[0],M('MULTIPLY',s.outputs[1],1.0)); a=M('DIVIDE',h,u); c=M('DIVIDE',s.outputs[2],v); fa,fc=M('FRACT',a),M('FRACT',c); w=N.new('ShaderNodeTexWhiteNoise'); w.noise_dimensions='3D'; k=N.new('ShaderNodeCombineXYZ'); L(M('FLOOR',a),k.inputs[0]); L(M('FLOOR',c),k.inputs[1]); L(M('FLOOR',M('MULTIPLY',s.outputs[1],.7)),k.inputs[2]); L(k.outputs[0],w.inputs[0])
    kt=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',fa,.24),M('LESS_THAN',fa,.80)),M('MULTIPLY',M('GREATER_THAN',fc,.26),M('LESS_THAN',fc,.78))); ny=M('LESS_THAN',w.outputs[0],isi); r=N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; [r.color_ramp.elements.new(.2+i*.2) for i in range(len(C)-2)]; [setattr(r.color_ramp.elements[i],'color',(*lin(q),1)) or setattr(r.color_ramp.elements[i],'position',i/len(C)) for i,q in enumerate(C)]; sp=N.new('ShaderNodeSeparateColor'); L(w.outputs[1],sp.inputs[0]); L(sp.outputs[1],r.inputs[0]); L(r.outputs[0],b.inputs['Emission Color']); L(M('MULTIPLY',M('MULTIPLY',kt,ny),M('ADD',kuat*.45,M('MULTIPLY',sp.outputs[2],kuat))),b.inputs['Emission Strength']); return m
ny=lambda c,k=8:mat(c,.4,malam=(c,k,k))
def gedung(x,y,w,d,h,m,atap=None,l=None): 
    kotak((x,y,h/2),(w,d,h),m,.0)
    if l: kotak((x,y-d/2-.01,h+.02),(w+.02,.02,.045),l,0)
def menara_bintang(x,y,h,c='#D9332E'): tabung((x,y,h),.012,.5,'#5A6080',s=6,b=0); bola((x,y,h+.26),.035,ny(c,22),8)
def jakarta():
    r=random.Random(11); W=['#FFC46B','#FFB04A','#FFE2A8','#9FD4FF','#FFA63C']; M=[jendela_mat(c,W,i) for c,i in (('#34407E',.42),('#40387A',.38),('#2C4F84',.50),('#464080',.34))]
    for k in range(84): x=r.uniform(-9.2,9.2); y=r.uniform(1,5); h=r.uniform(.5,1.7)*(1.35-.35*abs(x)/9); gedung(x,y,r.uniform(.5,1.05),r.uniform(.4,.7),h,M[k%4])
    for x,h,w,t in ((-5.6,2.55,.62,0),(-4.4,3.0,.55,1),(-3.5,2.2,.70,2),(3.2,2.7,.60,3),(4.2,3.35,.62,1),(5.3,2.35,.72,0),(6.9,2.6,.58,2),(-7.6,2.1,.66,3)):   # gedung tinggi berpuncak beda-beda
        gedung(x,.6,w,.55,h,M[t]); 
        if t==0: tabung((x,.6,h+.18),w*.42,.36,'#33406E',.02,s=4); menara_bintang(x,.6,h+.42)
        elif t==1: kotak((x,.6,h+.10),(w*.6,.4,.20),'#2A3464',0); kotak((x,.36,h-.12),(w*.9,.03,.05),ny('#8FE8FF',9),0); menara_bintang(x,.6,h+.3)
        elif t==2: K.jaring([(x-w/2,.32,h),(x+w/2,.32,h),(x+w/2,.88,h),(x-w/2,.88,h),(x+w/2,.32,h+.45),(x+w/2,.88,h+.45)],[(0,1,4),(3,5,2),(0,4,5,3),(1,2,5,4)],'#2C3868'); kotak((x,.30,h+.02),(w,.02,.03),ny('#FFB45A',8),0)
        else: [kotak((x+s*w*.32,.34,h*.5),(.03,.03,h*.96),ny('#FF9A6A',4),0) for s in (-1,1)]; menara_bintang(x,.6,h)
    # tugu dengan pelataran dan lidah api emas
    K.jaring([(-.42,-.6,0),(.42,-.6,0),(.42,.2,0),(-.42,.2,0),(-.62,-.8,.34),(.62,-.8,.34),(.62,.4,.34),(-.62,.4,.34)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],mat('#E8E4F4',.5,malam=('#FFE6C0',.8,.8))); tabung((0,-.2,1.65),.135,2.7,mat('#F4F0FA',.5,malam=('#FFE0B8',.75,.75)),.065,s=4,b=0); kotak((0,-.2,3.04),(.34,.34,.10),mat('#F4F0FA',.5,malam=('#FFE9CC',1.2,1.2)),.01); bola((0,-.2,3.26),(.12,.12,.19),ny('#FFA82A',2.2),16); bola((.02,-.2,3.44),(.055,.055,.12),ny('#FFD27A',9),12)
    kotak((0,-1.3,.30),(18,.10,.05),'#3A4478',0); [bola((x*.36-9,-1.36,.36),.022,ny('#FFD27A',16),6) for x in range(51)]; [kotak((x*1.2-9,-1.3,.14),(.10,.10,.30),'#323C70',0) for x in range(16)]
def newyork():
    r=random.Random(7); W=['#FFD08A','#FFB956','#FFE6BC','#FFA844','#FFC774']; M=[jendela_mat(c,W,i,.100,.128) for c,i in (('#3A427C',.52),('#4E407A',.46),('#31497F',.58),('#564876',.44))]
    for k in range(96): x=r.uniform(-9.2,9.2); y=r.uniform(1,5); h=r.uniform(.7,2.2); gedung(x,y,r.uniform(.5,1.0),r.uniform(.4,.7),h,M[k%4])
    def undak(x,h,w,m,puncak): 
        for i,(q,z0,z1) in enumerate(((1,0,.55),(.78,.55,.78),(.56,.78,.92),(.36,.92,1.0))): kotak((x,.5,h*(z0+z1)/2),(w*q,.55*q+.1,h*(z1-z0)),m,0); kotak((x,.5-(.55*q+.1)/2-.01,h*z1),(w*q,.015,.03),ny('#FFC878',1.3),0)
        if puncak=='jarum': tabung((x,.5,h+.30),.09,.6,mat('#C9CEE8',.3,m=.6,malam=('#A8C4FF',.7,.7)),.012,s=8); tabung((x,.5,h+.85),.012,.6,'#8E96C0',s=6,b=0); bola((x,.5,h+1.16),.03,ny('#FF6A5A',24),8)
        if puncak=='kubah': [bola((x,.5,h+.05+.10*i),(.16-.035*i,)*2+(.10,),mat('#D9E2F8',.2,m=.5,malam=('#FFE2A8',.9,.9)),14) for i in range(4)]; tabung((x,.5,h+.65),.014,.6,'#C9CEE8',.003,s=6,b=0)
        if puncak=='atap': tabung((x,.5,h+.16),w*.20,.34,'#4FA08E',.01,s=4,b=0)
    undak(-1.6,3.0,1.0,M[0],'jarum'); undak(1.0,2.65,.82,M[2],'kubah'); undak(-4.4,2.3,.85,M[1],'atap'); undak(3.4,2.4,.80,M[3],'atap'); undak(-6.9,2.1,.78,M[2],'kubah')
    kotak((5.0,.5,1.6),(.62,.5,3.2),M[2],0); K.jaring([(4.69,.25,3.2),(5.31,.25,3.2),(5.31,.75,3.2),(4.69,.75,3.2),(5.0,.5,3.62)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],mat('#8FB4E8',.2,malam=('#6FB0FF',.8,.8))); menara_bintang(5.0,.5,3.6)
    # jembatan gantung di depan
    for x in (-6.0,6.4): [kotak((x+s*.13,-1.4,.72),(.07,.12,1.44),'#5A6296',0) for s in (-1,1)]; [kotak((x,-1.4,z),(.33,.12,.06),'#5A6296',0) for z in (.62,1.05,1.42)]; bola((x,-1.4,1.52),.03,ny('#FF6A5A',20),8)
    kotak((0,-1.4,.30),(18.5,.14,.05),'#48508A',0); kab=lambda x:.42+1.0*min(1,((x-.2)/6.2)**2) if abs(x-.2)<6.2 else max(.36,1.42-.42*(abs(x-.2)-6.2)); [bola((x,-1.46,kab(x)),.022,ny('#FFE2A8',14),6) for x in [-9+.24*i for i in range(76)]]; [tabung((x,-1.4,(kab(x)+.3)/2),.005,max(.05,kab(x)-.3),'#6A72A8',s=4,b=0) for x in [-9+.48*i for i in range(38)]]
def tokyo():
    r=random.Random(23); W=['#FFC878','#8FD0FF','#FF8FC0','#FFE9C4','#7FE8D4']; M=[jendela_mat(c,W,i,.108,.132) for c,i in (('#3B3B80',.48),('#493A80',.44),('#2C4A84',.54),('#523C78',.42))]; NE=['#FF5FA2','#5FE0FF','#C98AFF','#FFD25A','#6AF0B4','#FF7A5A']
    for k in range(112):
        x=r.uniform(-9.2,9.2); y=r.uniform(1,5); h=r.uniform(.5,1.9); w=r.uniform(.45,.9); gedung(x,y,w,r.uniform(.4,.6),h,M[k%4])
    for k in range(26): x=-8.8+k*.70+r.uniform(-.12,.12); h=r.uniform(.6,1.5); w=r.uniform(.42,.62); 
    for k in range(26):   # deretan depan dengan papan neon tegak
        x=-8.8+k*.70+r.uniform(-.12,.12); h=r.uniform(.55,1.45); w=r.uniform(.42,.62)
        if abs(x-1.2)<.75: continue
        gedung(x,-.2,w,.5,h,M[k%4]); c=NE[k%6]
        if k%2==0: kotak((x+w*.40,-.50,h*.62),(.10,.05,h*.56),ny(c,1.5),.01); [kotak((x+w*.40,-.535,h*.40+j*.10),(.055,.01,.045),ny('#FFFFFF',2),0) for j in range(int(h*4))]
        elif k%3==0: kotak((x,-.47,h-.10),(w*.86,.03,.15),ny(c,1.3),.01)
        else: kotak((x,-.47,h+.03),(w,.02,.03),ny(c,7),0)
    # menara kisi oranye putih
    O=mat('#FF7A4A',.4,malam=('#FF6A2A',1.15,1.15)); O2=mat('#FFF3E6',.4,malam=('#FFDCB4',1.0,1.0)); lb=lambda t:.62*(1-t)**1.9+.045
    for s in (-1,1):
        for y in (-1,1):
            P=[(1.2+s*lb(t),.3+y*lb(t)*.8,t*3.3) for t in [i/12 for i in range(13)]]
            for i,(a,b) in enumerate(zip(P,P[1:])): d=K.Vector(b)-K.Vector(a); o=tabung(tuple((K.Vector(a)+K.Vector(b))/2),.032-.0014*i,d.length*1.03,O if (i//2)%2==0 else O2,s=6,b=0); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    for i in range(12):
        t=i/12; z=t*3.3; t2=(i+1)/12; kotak((1.2,.3-lb(t)*.8,z),(2*lb(t),.025,.03),O if (i//2)%2==0 else O2,0)
        for s in (-1,1): a=K.Vector((1.2+s*lb(t),.3-lb(t)*.8,z)); b=K.Vector((1.2-s*lb(t2),.3-lb(t2)*.8,t2*3.3)); d=b-a; o=tabung(tuple((a+b)/2),.013,d.length,O if (i//2)%2==0 else O2,s=5,b=0); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    kotak((1.2,.3,1.32),(.62,.5,.16),O2,.02); kotak((1.2,.3,2.46),(.26,.22,.12),O2,.02); tabung((1.2,.3,3.62),.022,.7,O2,.006,s=6,b=0); bola((1.2,.3,3.98),.04,ny('#FF5A4A',24),8)
    # menara siar ramping dan gunung bersalju jauh di belakang
    tabung((-4.7,1.2,1.7),.17,3.4,mat('#C9D4F4',.4,malam=('#7FA4FF',.55,.55)),.07,s=12,b=0); [tabung((-4.7,1.2,z),q,.12,mat('#DCE6FF',.4,malam=('#A8D0FF',1.4,1.4)),s=20) for z,q in ((2.5,.22),(2.95,.17))]; tabung((-4.7,1.2,3.75),.03,.8,'#C9D4F4',.006,s=6,b=0); bola((-4.7,1.2,4.12),.03,ny('#8FE8FF',20),8)
    kotak((0,-1.35,.28),(18.5,.12,.06),'#4A4480',0); [kotak((-7.6+q*.52,-1.35,.40),(.48,.12,.17),mat('#DCE4F8',.4,malam=('#FFD8A0',.55,.55)),.03) for q in range(6)]; [kotak((x*1.15-9,-1.35,.13),(.09,.10,.28),'#3C376E',0) for x in range(17)]
def potret(nama):
    s=K.sc; s.render.resolution_x,s.render.resolution_y=LB,TG; K.cam.data.type='ORTHO'; K.cam.data.ortho_scale=18; K.cam.rotation_euler=(pi/2-math.radians(3),0,0); K.cam.location=(0,-30,2.05+1.6); s.cycles.samples=SM; K.sun.data.energy=.35; K.sun.data.color=(.55,.62,1); K.isi.data.energy=.25; K.isi.data.color=(1,.6,.7); K.BG.inputs[0].default_value=(.20,.24,.60,1); K.BG.inputs[1].default_value=.85
    for b,e,_ in K.NYALA: b.inputs['Emission Strength'].default_value=e*.55
    s.view_settings.view_transform='Standard'; s.render.filepath=f'/tmp/uji/langit-{nama}.png'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; bpy.ops.render.render(write_still=True); K.hapus()
    import cv2; a=cv2.imread(f'/tmp/uji/langit-{nama}.png',-1).astype(np.float32); al=a[...,3:]/255; c=a[...,:3]*al; t=np.clip(c-150,0,None); g=cv2.GaussianBlur(t,(0,0),4)*.9+cv2.GaussianBlur(t,(0,0),14)*1.3; out=c+g; ga=np.clip(g.max(-1,keepdims=True)/150,0,1); A=np.clip(al+(1-al)*ga,0,1); H=np.arange(TG)[:,None,None]; kb=np.clip((H-90)/250,0,1)**1.6*.62; c2=np.array([150,96,150],np.float32)*1.0; out=out*(1-kb*.55)+c2*al*kb*.55; A=A*np.clip((TG-H)/26,0,1); o=np.where(A>0,out/np.maximum(A,1e-3),0); os.makedirs(K.A+'/img/kota',exist_ok=True); Image.fromarray(cv2.cvtColor(np.clip(np.dstack([o,A*255]),0,255).astype(np.uint8),cv2.COLOR_BGRA2RGBA)).save(f'{K.A}/img/kota/langit-{nama}.webp',quality=84,method=6,alpha_quality=88); print(nama,flush=True)
for f in (jakarta,newyork,tokyo):
    if len(_a)<3 or f.__name__ in _a[2]: K.GS[:]=[K.Matrix()]; f(); potret(f.__name__)
