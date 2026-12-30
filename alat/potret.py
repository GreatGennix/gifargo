# Memotret semua skin dari mesin 3D aplikasi ke img/skin/<id>.webp. Pakai: python3 alat/potret.py
import subprocess,time,base64,os,sys
from playwright.sync_api import sync_playwright
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); KE=sys.argv[1] if len(sys.argv)>1 else A+'/img/skin'; W=int(sys.argv[2]) if len(sys.argv)>2 else 480; os.makedirs(KE,exist_ok=True)
s=subprocess.Popen(['python3','-m','http.server','8126','--bind','127.0.0.1'],cwd=A,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.8)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':820,'height':820}); g.on('console',lambda m:print(m.type,m.text[:300]) if m.type in('error','warning') else None); g.on('pageerror',lambda e:print('GALAT',e))
        g.goto('http://127.0.0.1:8126/uji3d.html'); g.wait_for_function('window.TOKOH&&TOKOH.siap',timeout=60000)
        L=g.evaluate('SKIN.map(x=>x.id)')
        for i,k in enumerate(L):
            d=g.evaluate(f"TOKOH.potret(gayaPakai({{skin:'{k}'}},0),'#FFA9B0',{W},{int(W*1.1)},'',{[0,1,2,0,3,0][i%6]})"); open(f'{KE}/{k}.webp','wb').write(base64.b64decode(d.split(',')[1]))
        H=g.evaluate('Object.fromEntries(Object.entries(HIAS).map(([k,v])=>[k,v.x.map(x=>x[0])]))'); os.makedirs(A+'/img/hias',exist_ok=True); n=0
        for k,L2 in H.items():
            if k=='k': continue   # kursor digambar aplikasinya sendiri
            for i in L2:
                if i=='-': continue
                d=g.evaluate(f"TOKOH.potret(gayaPakai({{skin:'perintis','{k}':'{i}'}},0),'#FFA9B0',200,200,'{ {'r':'dada','h':'dada'}.get(k,'') }',0{',2.65' if k=='b' and i!='b_ransel' else ',2.3' if k=='b' else ''})"); open(f'{A}/img/hias/{k}-{i}.webp','wb').write(base64.b64decode(d.split(',')[1])); n+=1
        # ikon aplikasi: wajah Gifargo di atas gradasi burgundy
        import io,numpy as np; from PIL import Image
        d=g.evaluate("TOKOH.potret(gayaPakai({},0),'#FFA9B0',1024,1024,'dada',1,-.12)"); o=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA'); y,x=np.mgrid[0:1024,0:1024]/1023; k=np.clip(((x-.78)**2+(y-1.02)**2)**.5/1.15,0,1)[...,None]; lt=np.array([232,112,90])*(1-k)**1.6+np.array([110,26,54])*(1-(1-k)**1.6); lt=lt*(1-.45*np.clip(1-y,0,1)[...,None]**2); K=Image.fromarray(lt.astype(np.uint8)).convert('RGBA'); o=o.resize((880,880),Image.LANCZOS); K.alpha_composite(o,(72,150)); [K.convert('RGB').resize((q,q),Image.LANCZOS).save(f'{A}/img/ikon-{q}.png') for q in (512,192)]
        print(len(L),'skin dan',n,'hiasan dipotret'); b.close()
finally: s.terminate()
