# Membuat gambar pratinjau link (1200x630) dan cuplikan layar untuk layar pemasangan. Jalankan: python3 alat/bagikan.py
import os,threading,http.server
from playwright.sync_api import sync_playwright
from PIL import Image
import io
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=A,**k)
    def log_message(s,*a): pass
v=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=v.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{v.server_port}/index.html'
def simpan(b,p,uk=None,q=86):
    i=Image.open(io.BytesIO(b)).convert('RGB'); i=i.resize(uk,Image.LANCZOS) if uk else i; i.save(os.path.join(A,p),quality=q,optimize=True,progressive=True); print(p,i.size,os.path.getsize(os.path.join(A,p))//1024,'KB')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':1200,'height':630},device_scale_factor=2,locale='id-ID',timezone_id='Asia/Jakarta'); g=c.new_page(); g.goto(U); g.wait_for_timeout(900)
    g.evaluate("AKSI.contoh();S.jamC=+new Date(2027,4,27,16,40);AKSI.ke({k:'tujuan'})"); g.wait_for_timeout(5200)
    # halaman khusus: kota memenuhi gambar, Gifargo di kiri, nama dan satu kalimat di kanan
    k=g.evaluate("(()=>{const c=[...document.querySelectorAll('.kota canvas')].sort((a,b)=>b.width*b.height-a.width*a.height)[0];return c.toDataURL('image/png')})()")
    g.add_style_tag(content="""#app{display:none!important} body{overflow:hidden!important} #og>img:first-child{left:0;top:0;bottom:auto;width:100%;height:100%;object-fit:cover;filter:none}
      #og{position:fixed;inset:0;z-index:80;background:linear-gradient(90deg,transparent,transparent)} #og::before{content:'';position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(38,8,20,.04) 0 30%,rgba(38,8,20,.66) 60%,rgba(38,8,20,.88))} #og img{position:absolute} #og>img+img{z-index:2;left:6px;bottom:-46px;height:590px;filter:drop-shadow(0 18px 30px rgba(30,4,14,.45))}
      #og div{position:absolute;z-index:3;left:560px;right:56px;top:50%;transform:translateY(-52%);color:#FFF6EE} #og b{display:block;font-size:96px;line-height:1;font-weight:760;font-stretch:122%;letter-spacing:-.025em} #og p{font-size:39px;line-height:1.24;margin:22px 0 0;font-weight:560} #og small{display:inline-block;margin-top:28px;padding:12px 26px;border-radius:99px;background:#FFB0AE;color:#3A0A18;font-size:26px;font-weight:660}""")
    f=g.evaluate("TOKOH.potret(gayaPakai({},0),'#FFA9B0',900,1000,'',1,.16)")
    g.evaluate("([k,f])=>{const d=document.createElement('div');d.id='og';d.innerHTML=`<img src=\"${k}\"><img src=\"${f||'img/skin/perintis.webp'}\"><div><b>GIFARGO</b><p>Satu tugas setiap kali.<br>Kotamu ikut tumbuh.</p><small>Gratis, bisa dipasang di HP</small></div>`;document.body.append(d);}",[k,f]); g.wait_for_timeout(900); simpan(g.screenshot(),'img/bagikan.jpg',(1200,630),84); c.close()
    c=b.new_context(viewport={'width':412,'height':824},device_scale_factor=2.1,has_touch=True,is_mobile=True,locale='id-ID',timezone_id='Asia/Jakarta'); g=c.new_page(); g.goto(U); g.wait_for_timeout(900); g.evaluate("AKSI.contoh()"); g.add_style_tag(content='.cth{display:none!important}')
    for i,(k,jam,js) in enumerate([('hari','2027,4,27,9,20',''),('tujuan','2027,4,27,20,30',''),('badan','2027,4,27,9,20','S.lab="otot";S.otot="paha";gambar()'),('karakter','2027,4,27,9,20','')],1):
        g.evaluate(f"S.jamC=+new Date({jam});AKSI.ke({{k:'{k}'}});{js}"); g.wait_for_timeout(7000 if k=='badan' else 4200); simpan(g.screenshot(),f'img/layar/{i}.jpg',(864,1728),80)
    b.close()
