# RANK: merender sembilan lambang rank, F sampai BEYOND. Dipakai untuk keuangan dan delapan bidang. Alat bentuknya dari alat/lencana.py.
# Pakai: python3 alat/rank.py [semua|0,4,8] [ukuran] [sampel]
import os,sys
_d=os.path.dirname(os.path.abspath(__file__)); _t=open(_d+'/lencana.py').read(); exec(compile(_t[:_t.index("os.makedirs('/tmp/uji/len'")],_d+'/lencana.py','exec'))
HF='/tmp/uji/huruf-rank.ttf'
if not os.path.exists(HF): # huruf Archivo tebal dan lebar, dibekukan dari font aplikasi
    from fontTools.ttLib import TTFont; from fontTools.varLib.instancer import instantiateVariableFont
    f=TTFont(A+'/font/archivo.woff2'); f.flavor=None; instantiateVariableFont(f,{'wght':820,'wdth':112},inplace=True); f.save(HF)
def teks(t,m,uk,y,z=0,tebal=.07,bev=.022):
    c=bpy.data.curves.new('h','FONT'); c.body=t; c.font=bpy.data.fonts.load(HF); c.size=uk; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=tebal; c.bevel_depth=bev; c.bevel_resolution=4; c.space_character=.94; return objek(c,m,(0,y,z),(pi/2,0,0))
#   logam, terang, dasar, permata, krom pelangi
W=[('#6E6068','#A08F98','#2A2026','#8A6A74',0),('#8E5A34','#D79A62','#2E1A10','#C9824A',0),('#B4623A','#FFB184','#4A1E12','#FF8A5A',0),('#93A7BE','#EDF5FF','#22344E','#7FB4E8',0),('#5FB4D8','#D8F8FF','#0E3A58','#4FE0FF',0),('#F0A61E','#FFE39A','#5A2A06','#FFC83A',0),('#FF8A2A','#FFE0A0','#6A1808','#FF5A2A',0),('#A06AF0','#F0DCFF','#2A1056','#D08AFF',310),('#F2F2FA','#FFFFFF','#160E34','#FF9AF0',430)]
def lambang(i):
    l1,l2,l3,l4,f=W[i]; M=bahan('logam',l1,1,.40 if i==0 else .24 if i<3 else .16,film=f); T=bahan('terang',l2,1,.13 if i>1 else .3,film=f*1.1); D=bahan('dasar',l3,.55,.32,coat=.6); P=bahan('permata',l4,.3,.08,coat=.5,emi=.25,var='#FFFFFF')
    if i==8: # lingkaran dan bintang di belakang
        for r,b in ((1.62,.035),(1.44,.022)): tabung([(sin(t)*r,cos(t)*r) for t in [q/80*2*pi for q in range(80)]],b,T,y=.36,cyc=True)
        pelat(bintang(8,1.72,.86,0),M,.05,.03,y=.30); pelat(bintang(8,1.36,.80,pi/8),T,.05,.02,y=.24)
    if i==7: pelat(bintang(12,1.42,1.06,0),T,.05,.02,y=.30)
    if i==6: [pelat([(x*1.02+s*.0,z) for x,z in skala(nyala(1.30),1.0)],bahan('api','#FF6A1A',.2,.3,emi=.7),.06,.04,y=.32) for s in (0,)]
    if i>=6: sayap(6 if i<8 else 7,1.28 if i<8 else 1.46,M,T,2 if i>6 else 1,z0=.12,naik=1.0)
    elif i==5: dahan(T,6)
    elif i==4: [pelat(skala([(0,0),(.62,.34),(.50,.10),(.70,-.02),(.44,-.12),(.52,-.34),(0,-.30)],1.0)[::1],M,.06,.03,y=.12,lok=(.72,.20)),pelat([(-x,z) for x,z in [(0,0),(.62,.34),(.50,.10),(.70,-.02),(.44,-.12),(.52,-.34),(0,-.30)]][::-1],M,.06,.03,y=.12,lok=(-.72,.20))]
    w,h=(1.0,1.16); g=perisai(w,h) if i else [(-.86,.72),(-.30,.86),(.06,.70),(.52,.88),(.90,.60),(.80,.10),(.92,-.34),(.42,-.80),(.06,-1.02),(-.40,-.82),(-.88,-.30),(-.76,.14)]
    if i==0: pelat(g,M,.24,.05); pelat(skala(g,.82),D,.10,.02,y=-.12); tabung([(-.10,.80),(.02,.44),(-.14,.18)],.022,bahan('retak','#150E12',0,.9),y=-.16); tabung([(.70,-.30),(.40,-.42),(.34,-.64)],.020,bahan('retak','#150E12',0,.9),y=-.16)
    else: bingkai(g,M,T,D)
    if i in(2,3): [bola((x,-.16,z),.075,T) for x,z in ((-.70,.62),(.70,.62),(0,-.86))]
    if i==3: pelat([(-.52,-.50),(0,-.74),(.52,-.50),(.52,-.38),(0,-.62),(-.52,-.38)],T,.06,.02,y=-.14)
    if i>=4: permata(poli(6,.17),P,y=-.16,lok=(0,-.80)); 
    if i in(4,): permata(poli(4,.17),P,y=-.16,lok=(0,.86))
    if i>=5: mahkota(T,P,z=1.10 if i<8 else 1.16,s=.72 if i<7 else .86)
    if i==8: # tanpa huruf: tanda tak hingga dari dua lingkaran yang menyatu
        n=90; tabung([(.56*cos(t)/(1+sin(t)**2)*1.12,.62*sin(t)*cos(t)/(1+sin(t)**2)*1.45+.06) for t in [q/n*2*pi for q in range(n)]],.098,T,y=-.24,cyc=True); permata(bintang(4,.26,.09),P,y=-.36,lok=(0,.06))
    else: teks(['F','E','D','C','B','A','S','SS'][i],T,1.12 if i<7 else .86,-.19,z=.06)
N=['f','e','d','c','b','a','s','ss','beyond']; os.makedirs(A+'/img/rank',exist_ok=True)
for i in (range(9) if PIL=='semua' else map(int,PIL.split(','))):
    bersih(); MAT.clear(); lambang(i); k=panggung(i>6); k.data.lens=70 if i>5 else 84; k.location=(0,-9.6,.95); s=bpy.context.scene; f=f'/tmp/uji/rank{i}.png'; s.render.filepath=f; bpy.ops.render.render(write_still=True); from PIL import Image; potong(Image.open(f),320).save(f'{A}/img/rank/{N[i]}.webp',quality=88); print(N[i],flush=True)
