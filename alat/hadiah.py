# Merender ikon hadiah: kubus mimpi, surat, koin semanggi emas dan hijau, lalu menyusun booster pack dan punggung kartu.
# Pakai: python3 alat/hadiah.py ikon|pak [gambar Gifargo.png]
import sys, os, math, random
_a=sys.argv[:]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.argv=['kartu','-']
import kartu as Q, kota as K, bpy, numpy as np, cv2
from kartu import *
sys.argv=_a; IK=A+'/img/hadiah'; os.makedirs(IK,exist_ok=True)
def bintang4(x,y,z,s,c,e=2.2): pelat([(x+sin(k*pi/4)*(s if k%2==0 else s*.26),z+cos(k*pi/4)*(s if k%2==0 else s*.26)) for k in range(8)],mat(c,.3,malam=(c,e)),.02,.02,y=y)
def kubus():   # kubus bening berisi serpih warna
    grup((0,0,0),(.0,0,pi/4)); grup((0,0,0),(0,0,0)); F=['#FF5FA8','#8A5BFF','#3FA8FF','#5FF0E4','#FFD45A','#FF8ACF','#5A6BFF','#8FF6D8']; r=random.Random(12)
    for ax in range(3):   # tiap sisi: mosaik segitiga
        for sg in (-1,1):
            pts=[(-1,-1),(1,-1),(1,1),(-1,1),(r.uniform(-.5,.1),r.uniform(-.4,.5)),(r.uniform(.1,.6),r.uniform(-.5,.4))]; tri=[(0,1,5),(1,2,5),(2,3,4),(3,0,4),(0,5,4),(2,4,5)]
            for i,(a,b,c) in enumerate(tri):
                v=[]
                for j in (a,b,c): p,q=[u*.92 for u in pts[j]]; v.append((sg*.93,p,q) if ax==0 else (p,sg*.93,q) if ax==1 else (p,q,sg*.93))
                w=F[(i+ax*2+(sg>0)*3)%8]; jaring(v,[(0,1,2)],mat(w,.12,cc=1,malam=(w,.34)))
    W1=mat('#FFFFFF',.15,cc=1,malam=('#F4EEFF',.55)); [kotak((x*.95,y*.95,0),(.14,.14,2.04),W1,.05) for x in (-1,1) for y in (-1,1)]; [kotak((x*.95,0,z*.95),(.14,2.04,.14),W1,.05) for x in (-1,1) for z in (-1,1)]; [kotak((0,y*.95,z*.95),(2.04,.14,.14),W1,.05) for y in (-1,1) for z in (-1,1)]; GS.pop(); GS.pop(); bintang4(-.75,-2.2,1.05,.30,'#FFFFFF'); bintang4(1.15,-2.2,-.55,.20,'#FFFFFF')
def surat():   # amplop krem, lis hijau, segel lilin berlambang G
    grup((0,0,0),(0,-.16,.16)); C=mat('#FFF4DC',.7); kotak((0,0,0),(3.3,.16,2.2),C,.10); jaring([(-1.62,-.10,1.06),(1.62,-.10,1.06),(0,-.16,-.18)],[(0,1,2)],mat('#FBE6BC',.7),.03); [tali([(s*1.62,-.12,1.04),(0,-.18,-.20)],.028,G()) for s in (-1,1)]; [tali([(s*1.62,-.10,-1.04),(s*.42,-.12,.10)],.018,mat('#E0C68E',.7)) for s in (-1,1)]
    for i in range(11): kotak((-1.5+.30*i,-.085,-1.02),(.15,.02,.10),['#0C5A40','#E9B23A'][i%2],.01)
    bola((0,-.20,-.16),(.46,.12,.46),mat('#C2362B',.28,cc=.6),32); cincin((0,-.28,-.16),.33,.035,mat('#D9503F',.3,cc=.6),(pi/2,0,0)); P=[(155,697),(102,699),(72,740),(98,774),(142,772),(158,736),(118,736),(110,751),(134,751),(130,758),(106,758),(93,739),(111,715),(146,713)]; pelat([((x-115)*.0052,(736-y)*.0052-.16) for x,y in P],mat('#FFD98A',.25,m=1,malam=('#E0941C',.3)),.02,.015,y=-.33); GS.pop()
    tali([(-1.9,.2,.9),(-1.2,-.35,1.35),(-.4,-.1,1.55)],.09,G('#F2B84A')); bintang4(1.65,-.6,1.25,.42,'#FFF0B8')
def koin(w1='#F7C23C',w2='#FFE79A',w3='#E8861E'):
    grup((0,0,0),(0,0,-.55)); M=mat(w1,.24,m=.85,malam=(w3,.30)); T=mat(w2,.2,m=.8,malam=(w1,.40)); tabung((0,.0,0),1.52,.46,M,s=72,rot=(pi/2,0,0),b=.07); [kotak((sin(a)*1.53,0,cos(a)*1.53),(.07,.34,.05),mat(w3,.35,m=.7,malam=(w3,.2)),.01,(0,a,0)) for a in [k*2*pi/44 for k in range(44)]]; cincin((0,-.24,0),1.27,.075,T,(pi/2,0,0)); tabung((0,-.20,0),1.22,.05,mat(w3,.35,m=.7,malam=(w3,.35)),s=72,rot=(pi/2,0,0),b=0)
    h=[(.44*sin(t)**3,(.42*cos(t)-.16*cos(2*t)-.06*cos(3*t)-.03*cos(4*t))) for t in [i/40*2*pi for i in range(40)]]
    for a in [pi/4+k*pi/2 for k in range(4)]: pelat([((x*cos(a)+(z+.46)*sin(a))*1.02,(-x*sin(a)+(z+.46)*cos(a))*1.02+.08) for x,z in h],T,.05,.05,y=-.30); tali([(sin(a)*.10,-.40,cos(a)*.10+.08),(sin(a)*.62,-.40,cos(a)*.62+.08)],.018,mat(w3,.4,malam=(w3,.3)))
    tali([(0,-.32,.0),(.05,-.33,-.50),(.24,-.33,-.92)],.075,T,[.8,1,1.2]); GS.pop(); bintang4(1.45,-1.0,1.35,.32,w2); bintang4(-1.5,-1.0,-1.15,.22,w2)
def koin_hijau(): koin('#5CD63A','#D6FF7A','#1E9A3A')
def ikon():
    for f,k in ((kubus,1.0),(surat,1.0),(koin,1.0),(koin_hijau,1.0)):
        K.GS[:]=[Matrix()]; f(); s=K.sc; s.render.resolution_x=s.render.resolution_y=320; K.cam.data.type='PERSP'; K.cam.data.lens=100; tl=f is kubus; K.cam.location=(0,-12.4,7.2) if tl else (0,-13.4,1.2); K.cam.rotation_euler=(Vector((0,0,0))-K.cam.location).to_track_quat('-Z','Y').to_euler(); s.cycles.samples=96; K.BG.inputs[0].default_value=(.9,.9,1,1); K.BG.inputs[1].default_value=.75; K.sun.data.energy=2.6; K.sun.data.color=(1,.96,.9); K.sun.rotation_euler=(math.radians(50),0,math.radians(-34)); K.isi.data.energy=1.2; K.isi.data.color=(.8,.86,1); K.isi.rotation_euler=(math.radians(95),0,math.radians(120))
        for b,e,z in K.NYALA: b.inputs['Emission Strength'].default_value=e
        nm=f.__name__; s.render.filepath=f'/tmp/{nm}.png'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; bpy.ops.render.render(write_still=True); K.hapus(); im=Image.open(f'/tmp/{nm}.png'); b=im.getbbox(); im=im.crop(b); u=max(im.size); o=Image.new('RGBA',(u,u)); o.paste(im,((u-im.width)//2,(u-im.height)//2)); o.resize((192,192),Image.LANCZOS).save(f'{IK}/{nm}.webp',quality=90); print(nm,flush=True)
def pak(sumber):
    k=2; w,h=460,700; yy,xx=np.mgrid[:h*k,:w*k].astype(np.float32); u,v=xx/(w*k),yy/(h*k); E1=(240,206,134)
    a,b,c=[np.array(rgb(q),np.float32) for q in ('#0E5A40','#063322','#021A12')]; d=np.hypot((u-.5)*1.2,(v-.46)*1.1)*1.7; im=a+(b-a)*np.clip(d*1.4,0,1)[...,None]; im=im+(c-im)*np.clip(d*1.5-.8,0,1)[...,None]
    an=np.arctan2(v-.47,(u-.5)*w/h); sinar=(np.sin(an*18)>0).astype(np.float32); sinar=cv2.GaussianBlur(sinar,(0,0),3); im+=np.array([60,70,20],np.float32)*(sinar*np.clip(1-d*1.05,0,1))[...,None]; im+=np.array([255,190,70],np.float32)*np.clip(.55-d,0,1)[...,None]**1.4*.9
    P=Image.fromarray(np.clip(im,0,255).astype(np.uint8)).convert('RGBA'); g=Image.open(sumber).convert('RGBA'); al=np.array(g); al[...,3]=np.where(al[...,3]<40,0,al[...,3]); n,lb,st,_=cv2.connectedComponentsWithStats((al[...,3]>0).astype(np.uint8)); kecil=np.isin(lb,[i for i in range(1,n) if st[i,4]<900]); al[...,3][kecil]=0; g=Image.fromarray(al); g=g.crop(g.getbbox()); gw=int(w*k*.80); g=g.resize((gw,int(g.height*gw/g.width)),Image.LANCZOS); px,py=(w*k-gw)//2,int(h*k*.49-g.height/2); sh=Image.new('RGBA',g.size,(0,20,10,255)); sh.putalpha(g.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda q:int(q*.6))); P.alpha_composite(sh,(px+6,py+18)); P.alpha_composite(g,(px,py))
    d=ImageDraw.Draw(P); f=lambda u,n: ImageFont.truetype(huruf(n),u*k); d.text((w*k/2,h*k*.155),'GIFARGO',font=f(46,'tebal'),fill=(255,236,190),anchor='mm',stroke_width=3,stroke_fill=(6,40,28)); d.text((w*k/2,h*k*.868),'Kartu Hari Ini',font=f(27,'tebal'),fill=(255,236,190),anchor='mm'); d.text((w*k/2,h*k*.905),'1 kartu dari 21',font=f(16,'sedang'),fill=E1,anchor='mm')
    for y in (.095,.930): d.line([(26*k,h*k*y),((w-26)*k,h*k*y)],fill=E1,width=3)
    o=np.array(P).astype(np.float32); kr=(np.sin(u*w*.62)*.5+.5); jep=np.clip((.062-v)/.012,0,1)+np.clip((v-.938)/.012,0,1); o[...,:3]=o[...,:3]*(1-jep[...,None]*.0)+jep[...,None]*(np.array([214,170,92])*(.55+.55*kr[...,None])-o[...,:3])*.92   # lipatan logam atas dan bawah
    r=np.random.RandomState(3); ker=sum(np.sin((u*r.uniform(2,9)+v*r.uniform(-7,7))*6.28+r.uniform(0,6))*r.uniform(.3,1) for _ in range(9))/5; ker=cv2.GaussianBlur(ker.astype(np.float32),(0,0),6); kl=np.exp(-((u-.17-.06*np.sin(v*5))/.035)**2)*.30+np.exp(-((u-.88+.03*np.sin(v*4))/.022)**2)*.22; o[...,:3]=np.clip(o[...,:3]*(1+ker[...,None]*.09)+255*kl[...,None]*.45-40*np.clip(np.abs(u-.5)*2-.86,0,1)[...,None]*4,0,255)
    gz=6*k*np.abs(((u*w/11)%1)*2-1); m=((yy>gz+2)&(yy<h*k-gz-2)&(xx>4*k)&(xx<(w-4)*k)).astype(np.float32); o[...,3]=cv2.GaussianBlur(m,(0,0),1.2)*255; P=Image.fromarray(o.astype(np.uint8)).resize((w,h),Image.LANCZOS); t=int(h*.115); P.crop((0,0,w,t)).save(IK+'/pak-atas.webp',quality=90); q=Image.new('RGBA',(w,h)); q.paste(P.crop((0,t,w,h)),(0,t)); q.save(IK+'/pak-badan.webp',quality=90); P.save('/tmp/uji/pak.png')
    # punggung kartu
    P=Image.new('RGB',(W*k,H*k),rgb('#063322')); yy,xx=np.mgrid[:H*k,:W*k].astype(np.float32); d0=np.hypot((xx/k-W/2)/W,(yy/k-H/2)/H*1.2); o=np.array(rgb('#0F5E44'),np.float32)*(1-np.clip(d0*1.5,0,1))[...,None]+np.array(rgb('#031C13'),np.float32)*np.clip(d0*1.5,0,1)[...,None]; P=Image.fromarray(o.astype(np.uint8)); d=ImageDraw.Draw(P); E2=(176,126,62)
    for i in range(-20,34):
        for s in (1,-1): x=i*46*k; d.line([(x,0),(x+s*H*k*.6,H*k)],fill=(20,84,62),width=k)
    d.rounded_rectangle((16*k,16*k,(W-16)*k,(H-16)*k),26*k,outline=E1,width=3*k); d.rounded_rectangle((30*k,30*k,(W-30)*k,(H-30)*k),18*k,outline=E2,width=k); cx,cy=W/2*k,H/2*k
    for i in range(16): a=i*pi/8; R=(250 if i%2==0 else 205)*k; z=.055; d.polygon([(cx+sin(a)*R,cy-cos(a)*R),(cx+sin(a+z)*150*k,cy-cos(a+z)*150*k),(cx+sin(a-z)*150*k,cy-cos(a-z)*150*k)],fill=E1 if i%2==0 else E2)
    d.ellipse((cx-168*k,cy-168*k,cx+168*k,cy+168*k),fill=(6,46,32),outline=E1,width=4*k); d.ellipse((cx-152*k,cy-152*k,cx+152*k,cy+152*k),outline=E2,width=k); Gp=[(155,697),(102,699),(72,740),(98,774),(142,772),(158,736),(118,736),(110,751),(134,751),(130,758),(106,758),(93,739),(111,715),(146,713)]; d.polygon([(cx+(x-115)*2.35*k,cy+(y-736)*2.35*k) for x,y in Gp],fill=(244,196,92))
    for sx in (-1,1):
        for sy in (-1,1): X,Y=cx+sx*232*k,cy+sy*410*k; R=20*k; d.polygon([(X,Y-R),(X+R*.35,Y),(X,Y+R),(X-R*.35,Y)],fill=E1); d.polygon([(X-R,Y),(X,Y-R*.35),(X+R,Y),(X,Y+R*.35)],fill=E1)
    mk=Image.new('L',(W*k,H*k),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,W*k-1,H*k-1),64,fill=255); P.putalpha(mk); P.resize((W,H),Image.LANCZOS).save(IK+'/punggung.webp',quality=86)
if __name__=='__main__':
    if sys.argv[1]=='ikon': ikon()
    else: pak(sys.argv[2])
