# Merender bongkahan es yang mencair, 0 (utuh) sampai 27 (tinggal genangan). Pakai: python3 alat/es.py [sampel]
import bpy, sys, math, os, numpy as np
from skimage.measure import marching_cubes
from mathutils import Vector
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); KE=A+'/alat/mentah/es'; os.makedirs(KE,exist_ok=True); SM=int(sys.argv[1]) if len(sys.argv)>1 else 96; N=28; UK=480; L=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(N)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.samples=SM; sc.cycles.max_bounces=12; sc.cycles.transmission_bounces=10; sc.cycles.transparent_max_bounces=12; sc.cycles.caustics_refractive=False; sc.render.film_transparent=True; sc.cycles.film_transparent_glass=False; sc.cycles.film_transparent_roughness=.12; sc.render.resolution_x=sc.render.resolution_y=UK; sc.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; bg=t.nodes['Background']; gr=t.nodes.new('ShaderNodeTexGradient'); mp=t.nodes.new('ShaderNodeMapping'); tc=t.nodes.new('ShaderNodeTexCoord'); rp=t.nodes.new('ShaderNodeValToRGB'); mp.inputs['Rotation'].default_value=(0,math.pi/2,0); mp.inputs['Location'].default_value=(.5,0,0); mp.inputs['Scale'].default_value=(.5,.5,.5); t.links.new(tc.outputs['Generated'],mp.inputs[0]); t.links.new(mp.outputs[0],gr.inputs[0]); t.links.new(gr.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],bg.inputs[0]); e=rp.color_ramp.elements; e[0].color=(.02,.15,.36,1); e[1].color=(.80,.95,1,1); q=rp.color_ramp.elements.new(.5); q.color=(.20,.54,.80,1); bg.inputs[1].default_value=.9
def area(l,uk,en,c,kilap=True):
    d=bpy.data.lights.new('l','AREA'); d.shape='RECTANGLE'; d.size,d.size_y=uk; d.energy=en; d.color=c; o=bpy.data.objects.new('l',d); sc.collection.objects.link(o); o.location=l; o.rotation_euler=(Vector((0,0,.8))-Vector(l)).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=kilap; o.visible_transmission=kilap
area((-3.4,-3.2,4.6),(2.4,1.2),420,(1,.98,.95),False); area((-3.4,-3.2,4.6),(1.1,.6),160,(1,.98,.95)); area((3.8,-1.6,2.6),(1,3.4),260,(.75,.9,1)); area((.2,4.2,2.2),(4,2.2),420,(.65,.88,1),False); area((-1.4,3.4,3.4),(.9,.5),70,(1,1,1)); area((0,-4.5,.6),(3,.5),60,(1,1,1))
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c; c.data.lens=77; c.location=(0,-8.4,3.1); c.rotation_euler=(Vector((0,0,.72))-c.location).to_track_quat('-Z','Y').to_euler()
def kaca(n,warna,kasar,ior,serap):
    m=bpy.data.materials.new(n); m.use_nodes=True; T=m.node_tree; b=T.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*warna,1); b.inputs['Roughness'].default_value=kasar; b.inputs['IOR'].default_value=ior; b.inputs['Transmission Weight'].default_value=.90 if serap else .90; b.inputs['Coat Weight'].default_value=.4
    if serap: ns=T.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=2.6; ns.inputs['Detail'].default_value=5; bp=T.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; T.links.new(ns.outputs[0],bp.inputs['Height']); T.links.new(bp.outputs[0],b.inputs['Normal']); r=T.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.04,)*3+(1,); r.color_ramp.elements[1].color=(.28,)*3+(1,); r.color_ramp.elements[0].position=.45; r.color_ramp.elements[1].position=.72; T.links.new(ns.outputs[0],r.inputs[0]); T.links.new(r.outputs[0],b.inputs['Roughness'])
    return m
ES=kaca('es',(.74,.91,1),.06,1.31,1); AIR=kaca('air',(.42,.76,.95),.05,1.33,0); GL=bpy.data.materials.new('g'); GL.use_nodes=True; g=GL.node_tree.nodes['Principled BSDF']; g.inputs['Base Color'].default_value=(.92,.98,1,1); g.inputs['Roughness'].default_value=.5; g.inputs['Alpha'].default_value=.7; g.inputs['Emission Color'].default_value=(1,1,1,1); g.inputs['Emission Strength'].default_value=.55
rng=np.random.RandomState(4); ph=rng.uniform(0,6.28,(3,3)); BIB=[(rng.uniform(-.55,.55),rng.uniform(-.55,.55),rng.uniform(.25,1.35),rng.uniform(.012,.040)) for _ in range(46)]
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def ns(P,f): return (np.sin(P[...,0]*f+ph[0,0]+1.3*np.sin(P[...,1]*f*.7+ph[0,1]))+np.sin(P[...,1]*f*1.1+ph[1,0]+1.2*np.sin(P[...,2]*f*.8+ph[1,1]))+np.sin(P[...,2]*f*.9+ph[2,0]+1.1*np.sin(P[...,0]*f*.6+ph[2,1])))/3
def es(P,t):   # t: 0 utuh, 1 habis
    u=t**.92; tg=1.62*(1-u)**.80; a=.80*(1-u)**.50; r=.13+.30*min(1,t*2.0)*(1-u)**.3; hx=np.array([a,a,max(tg/2,.001)]); r=min(r,hx.min()*.95); th=.50; x=P[...,0]*math.cos(th)-P[...,1]*math.sin(th); y=P[...,0]*math.sin(th)+P[...,1]*math.cos(th); z=P[...,2]-tg/2-.015
    lr=1+.22*t*np.clip(1-P[...,2]/max(tg,.05),0,1); q=np.stack([np.abs(x)/lr,np.abs(y)/lr,np.abs(z)],-1)-(hx-r); d=np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r; return d-.050*ns(P,3.1)*(.5+t)*(1-u)**.4-.018*ns(P,8.3)
def genang(P,t):
    R=.34+1.18*min(1,t*1.25)**.6; h=.030+.050*min(1,t*2.2); a=np.arctan2(P[...,1],P[...,0]); rr=np.hypot(P[...,0],P[...,1]*1.0)/(R*(1+.10*np.sin(3*a+1)+.07*np.sin(5*a+2.2)+.04*np.sin(8*a))); return np.maximum(np.maximum(rr-1,0)*R*.6+np.abs(P[...,2])-h*np.sqrt(np.clip(1-np.minimum(rr,1)**3.2,0,1)),-1)
def jala(f,kt,lg,m,maks=60000):
    X,Y,Z=[np.arange(a,b+lg,lg) for a,b in kt]; P=np.stack(np.meshgrid(X,Y,Z,indexing='ij'),-1).astype(np.float32); V=f(P)
    if V.min()>0: return
    v,F,_,_=marching_cubes(V,0,spacing=(lg,)*3); v+=np.array([X[0],Y[0],Z[0]]); me=bpy.data.meshes.new('m'); me.from_pydata(v.tolist(),[],F[:,::-1].tolist()); o=bpy.data.objects.new('m',me); sc.collection.objects.link(o); s=o.modifiers.new('s','SMOOTH'); s.iterations=5; me.materials.append(m); [setattr(p,'use_smooth',True) for p in me.polygons]
for i in L:
    for o in [o for o in sc.objects if o.type=='MESH']: bpy.data.objects.remove(o)
    t=i/(N-1)
    if i<N-1: jala(lambda P:es(P,t),((-1.35,1.35),(-1.35,1.35),(-.02,1.85)),.030,ES)
    if t>.03: jala(lambda P:genang(P,t),((-1.95,1.95),(-1.95,1.95),(-.02,.16)),.030 if t<.5 else .032,AIR)
    for x,y,z,r in BIB:
        P=np.array([[[ [x,y,z*(1-t)+.02] ]]]) if False else np.array([x*(1-t*.6),y*(1-t*.6),z*(1-t)**.85]).reshape(1,1,1,3)
        if i<N-1 and es(P,t).item()<-.09: bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=r,location=P.ravel()); o=bpy.context.object; o.data.materials.append(GL); [setattr(p,'use_smooth',True) for p in o.data.polygons]
    sc.render.filepath=f'/tmp/es{i}.png'; sc.render.image_settings.color_mode='RGBA'; bpy.ops.render.render(write_still=True)
    from PIL import Image; Image.open(f'/tmp/es{i}.png').save(f'{KE}/{i}.webp',quality=86,method=6,alpha_quality=92); print('es',i,flush=True)
