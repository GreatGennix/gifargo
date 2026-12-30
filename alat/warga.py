# Memotret empat pose sorak untuk semua skin ke satu gambar: img/kota/warga.webp. Baris: kaget, tangan di atas, goyang kiri, goyang kanan. Kolom: urutan SKIN.
# Pakai: python3 alat/warga.py   (langkahnya sama dengan alat/potret.py)
import subprocess,time,base64,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W,H=120,132; POSE=[('kaget',.42,-.1),('lompat',.72,0),('menari',.25,-.12),('menari',.66,.12)]
s=subprocess.Popen(['python3','-m','http.server','8126','--bind','127.0.0.1'],cwd=A,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.8)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':820,'height':820}); g.on('pageerror',lambda e:print('GALAT',e))
        g.goto('http://127.0.0.1:8126/uji3d.html'); g.wait_for_function('window.TOKOH&&TOKOH.siap',timeout=60000); L=g.evaluate('SKIN.map(x=>x.id)'); O=Image.new('RGBA',(W*len(L),H*len(POSE)))
        for i,k in enumerate(L):
            for j,(a,t,h) in enumerate(POSE):
                d=g.evaluate(f"(()=>{{const q=TOKOH.pinjaman;if(q&&q.bayang)q.bayang.visible=false;return TOKOH.potret(gayaPakai({{skin:'{k}'}},0),'#FFA9B0',{W*3},{H*3},'',0,{h},'{a}',{t})}})()"); O.paste(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA').resize((W,H),Image.LANCZOS),(i*W,j*H))
        O.save(A+'/img/kota/warga.webp',quality=76,method=6,alpha_quality=82); print(O.size,len(L)); b.close()
finally: s.terminate()
