# Memotret layar GIFARGO di browser. Pakai: python3 uji/foto.py nama lebar tinggi "js" [penuh] [tema]
import subprocess,time,sys,json
from playwright.sync_api import sync_playwright
def jalan(daftar, folder='/tmp/uji/f'):
    import os; os.makedirs(folder,exist_ok=True)
    s=subprocess.Popen(['python3','-m','http.server','8124','--bind','127.0.0.1'],cwd='/home/claude/gifargo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.8)
    try:
        with sync_playwright() as p:
            b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
            for n,w,h,js,penuh in daftar:
                c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.0 if w>700 else 2,locale='id-ID',timezone_id='Asia/Jakarta',has_touch=w<700)
                g=c.new_page(); er=[]; g.on('pageerror',lambda x:er.append(str(x))); g.on('console',lambda m: er.append(m.text) if m.type=='error' else None)
                g.goto('http://127.0.0.1:8124/index.html'); g.wait_for_timeout(700)
                for x in (js if isinstance(js,list) else [js]):
                    r=g.evaluate(x); g.wait_for_timeout(650)
                    if r is not None: print(n,json.dumps(r)[:600])
                g.wait_for_timeout(500); lb=g.evaluate('document.documentElement.scrollWidth'); 
                if lb>w: print(n,'MELEBAR',lb,'>',w)
                g.screenshot(path=f'{folder}/{n}.png',full_page=penuh); 
                if er: print(n,'GALAT',er[:4])
                c.close()
            b.close()
    finally: s.terminate()
if __name__=='__main__':
    C="void AKSI.contoh()"; ke=lambda k:[C,f"void AKSI.ke({{k:'{k}'}})"]
    jalan([('mulai',1360,850,'void 0',False),('hari',1360,850,C,True)])
