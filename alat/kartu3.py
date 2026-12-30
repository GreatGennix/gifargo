# KARTU GAYA CERITA: merender 40 kartu baru dari alat/kartu3/*.js lewat Chrome, lalu menyimpannya sebagai webp. Yang berlapis disimpan per lapisan.
# Pakai: python3 alat/kartu3.py [semua|id,id] ; python3 alat/kartu3.py atlas
import sys,os,io
from PIL import Image,ImageDraw,ImageChops
import numpy as np
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); IK=A+'/img/kartu'; W,H=600,960
def sudut(im,q=33): m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W*2-1,H*2-1),q*2,fill=255); m=m.resize((W,H),Image.LANCZOS); im=im.convert('RGBA'); im.putalpha(ImageChops.multiply(im.getchannel('A'),m)); return im
def butir(im,k=5): # butir halus seperti kertas cetak
    a=np.array(im).astype(np.float32); n=np.random.RandomState(4).normal(0,k,(H,W,1)); a[...,:3]=np.clip(a[...,:3]+n*(a[...,3:]>0),0,255); return Image.fromarray(a.astype(np.uint8))
def render(L):
    from playwright.sync_api import sync_playwright
    js=open(A+'/alat/kartu3/alat.js').read()+'\n'+open(A+'/alat/kartu3/gambar.js').read()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':W,'height':H}); g.set_content('<style>*{margin:0}svg{display:block}body{background:transparent}</style><div id=x></div>'); g.add_script_tag(content=js+'\nwindow.gambar=gambar;window.KRT=KRT'); L=L or g.evaluate('Object.keys(KRT)'); O={}
        for i in L:
            G=g.evaluate('(i)=>{window._g=gambar(i);return Object.keys(_g)}',i); O[i]={}
            for k in G: g.evaluate('(k)=>{document.getElementById("x").innerHTML=_g[k]}',k); O[i][k]=Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA')
            print(i,flush=True)
        b.close()
    return O
def simpan(O):
    for i,G in O.items():
        n=len(G); G={k:sudut(butir(v)) for k,v in G.items()}
        if n==1: G['l'].save(f'{IK}/{i}.webp',quality=76); continue
        for k,v in G.items(): v.save(f'{IK}/{i}-{k}.webp',quality=76)
def atlas(): # lembar kecil 10 x 9, urutannya diambil dari kartu.js
    import re,math
    N=re.findall(r"\['([a-z_]+)', '[IVXL]*', '",open(A+'/kartu.js').read()); q=Image.new('RGBA',(2000,320*math.ceil(len(N)/10)))
    def utuh(n):
        if os.path.exists(f'{IK}/{n}.webp'): return Image.open(f'{IK}/{n}.webp').convert('RGBA')
        a=Image.open(f'{IK}/{n}-l.webp').convert('RGBA')
        for k in 'msdb':
            if os.path.exists(f'{IK}/{n}-{k}.webp'): a=Image.alpha_composite(a,Image.open(f'{IK}/{n}-{k}.webp').convert('RGBA'))
        return a
    for i,n in enumerate(N): q.paste(utuh(n).resize((194,310),Image.LANCZOS),(i%10*200+3,i//10*320+5))
    q.save(IK+'/kecil.webp',quality=80); print(len(N),q.size)
if __name__=='__main__':
    if sys.argv[1:]==['atlas']: atlas(); sys.exit()
    q=sys.argv[1] if len(sys.argv)>1 else 'semua'; O=render(None if q=='semua' else q.split(',')); simpan(O) if len(sys.argv)<3 else None
    if len(sys.argv)>2: # lembar contoh saja
        S=Image.new('RGB',(len(O)*306+6,490),'#1c1c22')
        for n,(i,G) in enumerate(O.items()):
            a=G['l']
            for k in ('m','s','d','b'):
                if k in G: a=Image.alpha_composite(a,G[k])
            a=sudut(butir(a)).resize((300,480),Image.LANCZOS); S.paste(a,(n*306+6,5),a)
        S.save(sys.argv[2])
