# Membuat dua poster persegi campaign: 30 Hari Ditempa dan Big Brain Time. Figurnya dari hologram dan Gifargo milik aplikasi, garisnya digambar di sini.
# Pakai: python3 alat/poster.py
import subprocess,time,base64,io,os,math
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFilter
from playwright.sync_api import sync_playwright
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); KE=A+'/img/camp'; os.makedirs(KE,exist_ok=True); S=1000
HT='/tmp/uji/poster.html'; open(A+'/.poster.html','w').write('<!DOCTYPE html><html style="--x:#FFB070"><meta charset=utf-8><body style="margin:0"><div><div class="p3d tbh" style="width:600px;height:600px"></div></div><script src="skin.js"></script><script type="module" src="tokoh.js"></script><script src="tubuh3d.js"></script>')
s=subprocess.Popen(['python3','-m','http.server','8127','--bind','127.0.0.1'],cwd=A,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.8)
def gb(d): return Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA')
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':1000,'height':1000}); g.goto('http://127.0.0.1:8127/.poster.html'); g.wait_for_function('window.TOKOH&&TOKOH.siap',timeout=60000); g.evaluate('TUBUH3.muat()'); g.wait_for_function('TUBUH3.siap',timeout=30000)
        P=lambda n,u,o: gb(g.evaluate(f"TUBUH3.potret('{n}',{u},1000,1000,{o})"))
        F={'dada':P('dada',.55,'{tanpa:1,y:.34,d:3.5,a:-.98}'),'perut':P('perut',1,'{tanpa:1,y:.46,d:3.5,a:-1.18}'),'paha':P('paha',1,'{tanpa:1,y:.80,d:3.6,a:-.88}'),'lari':P('jalan',.34,'{tanpa:1,y:.92,d:3.9,a:-1.05}'),'otak':P('air',0,"{tanpa:1,z:{organ:'otak',air:0},a:-.72,dekat:[[0,1.62,1.35],[0,1.60,0]]}")}
        g.goto('http://127.0.0.1:8127/uji3d.html'); g.wait_for_function('window.TOKOH&&TOKOH.siap',timeout=60000); T=lambda k,aksi,saat,ar=-.25,ps=1: gb(g.evaluate(f"TOKOH.potret(gayaPakai({{skin:'{k}'}},0),'#FFB070',1000,1100,'',{ps},{ar},'{aksi}',{saat})")); G1=T('penempa','tinju',.5,-.42); G2=T('cendekia','',0,-.30,1); b.close()
finally: s.terminate(); os.remove(A+'/.poster.html')
yy,xx=np.mgrid[:S,:S].astype(np.float32); h=lambda c:np.array([int(c[i:i+2],16) for i in (1,3,5)],np.float32); K=math.tan(math.radians(17))
def ganda(im,D,M,L):   # hologram menjadi dua warna: gelap, tengah, terang
    a=np.array(im).astype(np.float32); al=a[...,3:]/255; l=np.clip((a[...,:3].max(-1,keepdims=True)/255)*al*1.5,0,1); t=l; c=np.where(t<.5,h(D)+(h(M)-h(D))*t*2,h(M)+(h(L)-h(M))*(t*2-1)); return c,np.clip(l*1.25,0,1)
def kecepatan(n,cx,cy,sd,mulai=.35):   # garis kecepatan memancar
    r=np.random.RandomState(sd); a=np.arctan2(yy-cy,xx-cx); q=np.hypot(xx-cx,yy-cy)/S; o=np.zeros((S,S),np.float32)
    for _ in range(n): a0=r.uniform(-np.pi,np.pi); w=r.uniform(.004,.022); m=mulai*r.uniform(.7,1.5); d=np.abs((a-a0+np.pi)%(2*np.pi)-np.pi); o=np.maximum(o,np.clip(1-d/w,0,1)*np.clip((q-m)/.12,0,1))
    return o
def panel(o,i,n,bg,fig,skala,dx,dy,W3,sd):   # panel miring: batasnya garis diagonal
    t=(yy+(xx-S/2)*K+S*.155)/(S*1.31); lo,hi=i/n,(i+1)/n; m=np.clip((t-lo)*S*1.31/1.6,0,1)*np.clip((hi-t)*S*1.31/1.6,0,1); c=h(bg[0])+(h(bg[1])-h(bg[0]))*np.clip((t-lo)/(hi-lo),0,1)[...,None]; sp=kecepatan(70,S*(.5+dx),S*((lo+hi)/2*1.31-.155-dx*K),sd,.16); c=c+(h(bg[2])-c)*sp[...,None]*.55; w=int(S*skala); f=fig.resize((w,w),Image.LANCZOS); q=Image.new('RGBA',(S,S)); q.paste(f,(int(S*(.5+dx)-w/2),int(S*((lo+hi)/2*1.31-.155-dx*K+dy)-w/2))); fc,fa=ganda(q,*W3); by=cv2.GaussianBlur(fa[...,0],(0,0),16)[...,None]; c=c*(1-by*.55); c=c*(1-fa)+fc*fa; gl=cv2.GaussianBlur((fc*fa).astype(np.float32),(0,0),12); c=c+gl*.55; o[:]=o*(1-m[...,None])+c*m[...,None]
def garis(o,n,w,c): 
    for i in range(1,n): t=(yy+(xx-S/2)*K+S*.155)-S*1.31*i/n; m=np.clip(w-np.abs(t),0,1)[...,None]; o[:]=o*(1-m)+h(c)*m; m2=np.clip(1-np.abs(t-w-5)/2.4,0,1)[...,None]*.7; o[:]=o*(1-m2)+h('#FFE2A8')*m2
def tokoh(o,g,w,x,y,rim):
    f=g.resize((w,int(w*1.1)),Image.LANCZOS); q=Image.new('RGBA',(S,S)); q.paste(f,(x,y),f); a=np.array(q).astype(np.float32); al=a[...,3]/255; s=cv2.GaussianBlur(al,(0,0),26)[...,None]; o[:]=o*(1-s*.62); n,L,St,_=cv2.connectedComponentsWithStats((al>.4).astype(np.uint8)); bs=(L==1+St[1:,4].argmax()).astype(np.float32); tepi=np.clip(cv2.dilate(bs,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))-al,0,1); tepi=cv2.GaussianBlur(tepi,(0,0),1.2)[...,None]; o[:]=o*(1-tepi)+h(rim)*tepi; o[:]=o*(1-al[...,None])+a[...,:3]*al[...,None]
def akhir(o,n,gelap): v=np.clip(1.10-np.hypot((xx-S/2)/S,(yy-S/2)/S)*.62,0,1.05)[...,None]; b=np.clip((yy/S-.60)/.40,0,1)[...,None]**1.3; o=o*v; o=o*(1-b*.86)+h(gelap)*b*.86; o+=np.random.RandomState(1).normal(0,4,(S,S,1)); Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(f'{KE}/{n}.webp',quality=86,method=6); print(n,os.path.getsize(f'{KE}/{n}.webp')//1024)
o=np.zeros((S,S,3),np.float32)
for i,(k,sk,dx,dy,bg) in enumerate((('lari',.36,-.24,.075,('#0E1A3E','#1C3C8E','#5A8AF0')),('dada',.648,-.21,-.010,('#7A1008','#D8361A','#FFB04A')),('paha',.42,-.26,-.010,('#1A0A10','#4A1420','#F0502A')),('perut',.648,-.27,-.045,('#C2480E','#F28A1E','#FFE28A')))): panel(o,i,4,bg,F[k],sk,dx,dy,('#1A0A08','#FFC06A','#FFFDF4') if i!=3 else ('#3A0A04','#FFF0C8','#FFFFFF'),i+3)
garis(o,4,9,'#120608'); tokoh(o,G1,720,330,150,'#FFF2D0'); akhir(o,'tempa','#0E0508')
o=np.zeros((S,S,3),np.float32); kosong=Image.new('RGBA',(1000,1000))
for i,bg in enumerate((('#1A0E4A','#3A1E8E','#8A6AF0'),('#4A1470','#A02A9A','#FF9AE0'),('#0E1A5A','#2A4AC0','#8FD0FF'))): panel(o,i,3,bg,kosong,.5,.1,0,('#000000','#FFFFFF','#FFFFFF'),i+11)
f=F['otak'].resize((900,900),Image.LANCZOS); q=Image.new('RGBA',(S,S)); q.paste(f,(-130,10)); a=np.array(q).astype(np.float32); al=np.clip(a[...,3:]/255*1.5,0,1)*np.clip((840-yy)/200,0,1)[...,None]; gl=cv2.GaussianBlur((a[...,:3]*al).astype(np.float32),(0,0),22); o=o*(1-al*.70)+a[...,:3]*al*.86+gl*.34; garis(o,3,9,'#0C0620')
r=np.random.RandomState(4); lp=Image.new('RGBA',(S,S)); D=ImageDraw.Draw(lp)
for i in range(16): # buku terbang bergaya lipatan kertas
    x,y=r.randint(30,S-30),r.randint(20,int(S*.62)); u=r.uniform(16,34); w=['#FFD25A','#FF7A9A','#6FE0F0','#FFFFFF','#9BF0B4'][i%5]; an=r.uniform(-.6,.6); R=lambda px,py:(x+px*math.cos(an)-py*math.sin(an),y+px*math.sin(an)+py*math.cos(an)); D.polygon([R(0,-u*.5),R(-u,-u*.72),R(-u,u*.52),R(0,u*.72)],fill=w+'EE'); D.polygon([R(0,-u*.5),R(u,-u*.72),R(u,u*.52),R(0,u*.72)],fill=w+'B8')
l=np.array(lp).astype(np.float32); al=l[...,3:]/255; o=o*(1-al)+l[...,:3]*al; tokoh(o,G2,660,350,250,'#FFE6F8'); akhir(o,'otak','#0A0620')
