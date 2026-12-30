# Memeriksa lencana rank, roda bidang, kemampuan rahasia, Full Unlocked, dan rapinya tab Karakter di HP dan laptop.
import sys,threading,http.server,os
from playwright.sync_api import sync_playwright
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=A,**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); GAGAL=[]
def cek(n,ok,x=''):
    print('  ' if ok else '!!',n,'' if ok else x)
    if not ok: GAGAL.append(n)
SIAP="AKSI.contoh();S.tahanRaya=[];S.gacha=null;S.raya=null;S.pling=null;S.lihat='karakter';gambar();void 0"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in [(360,740),(390,844),(820,1180),(1180,800),(1366,768),(1920,1080)]:
        c=b.new_context(viewport={'width':w,'height':h},has_touch=w<760,is_mobile=w<760,locale='id-ID',timezone_id='Asia/Jakarta'); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300]))
        g.goto(f'http://127.0.0.1:{srv.server_port}/index.html'); g.wait_for_timeout(1000); g.evaluate(SIAP); g.wait_for_timeout(900); print(w)
        for bh in ['id','en']:
            g.evaluate(f"S.profil.bahasa='{bh}';TERJEMAH.lupa();gambar();void 0"); g.wait_for_timeout(200)
            L=g.evaluate("""async()=>{const o=[];for(const k of Object.keys(BIDANG)){S.sifat=k;gambar();await new Promise(r=>setTimeout(r,60));const c=document.querySelector('.rl2').getBoundingClientRect(),R=c.width/2,x0=c.left+R,y0=c.top+R;for(const s of ['b','small']){const n=document.querySelector('.rdP '+s),r=document.createRange();r.selectNodeContents(n);for(const q of r.getClientRects())for(const x of [q.left,q.right])for(const y of [q.top+3,q.bottom-3]){const d=Math.hypot(x-x0,y-y0);if(d>R-4)o.push(k+' '+s+' '+(d-R).toFixed(1));}}}return o}"""); cek(f'nama bidang di dalam lingkaran, {bh}',not L,L)
        g.evaluate("S.profil.bahasa='id';TERJEMAH.lupa();S.sifat='spiritual';gambar();void 0"); g.wait_for_timeout(250)
        cek('tidak ada yang melebar ke samping',g.evaluate("document.documentElement.scrollWidth<=innerWidth+1"))
        cek('kemampuan berikutnya rahasia',g.evaluate("(()=>{const t=document.querySelector('#h-kar').textContent,i=rankB(karakter(S.hari,S.profil).b.spiritual),n=MAMPU.spiritual[TAHAP_B[i]+1];return !!document.querySelector('.jnM .rhs')&&!t.includes(n)})()"))
        H={}
        for t in ['Bidang','Lemari','Medali','Kartu']:
            g.click(f'#h-kar .tabH >> text={t}'); g.wait_for_timeout(1000); H[t]=g.evaluate("(()=>{const h=document.querySelector('#h-kar .hlI'),P=h.children[+h.dataset.n];return Math.abs(h.offsetHeight-P.offsetHeight)<3&&P.dataset.k===S.hlm.kar})()")
        cek('tinggi tiap tab pas dengan isinya',all(H.values()),H)
        g.click('#h-kar .tabH >> text=Bidang'); g.wait_for_timeout(900); g.click('.jnL'); g.wait_for_timeout(500); cek('lencana terbuka dari dekat',g.locator('.dlk .lc3').count()==1 and g.evaluate("(()=>{const r=document.querySelector('#dlg').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight+1})()"))
        n0=g.evaluate('S.dlg.i'); g.click('.dlk [data-a=lencanaGeser][data-n="1"]'); g.wait_for_timeout(300); cek('geser ke rank berikutnya, gelap dan rahasia',g.evaluate('S.dlg.i')==n0+1 and g.locator('.dlk.dkGl .rhs').count()==1); g.click('.dlk [data-a=tutup]'); g.wait_for_timeout(400)
        # Full Unlocked: semua terbuka, data asli sama
        sama="JSON.stringify([S.profil.medali,S.profil.monumen,S.profil.mimpi,S.profil.buka,koleksi(S.hari),karakter(S.hari,S.profil).lv])"; a=g.evaluate(sama); g.click('.fuS'); g.wait_for_timeout(500)
        cek('Full Unlocked membuka semuanya',g.evaluate("bolehJelajah()&&SKIN.every(s=>kunciKu().skin(s.s))&&KARTU.every((k,i)=>punyaKartu(i))&&isiKotaKini().bangunan.length===24&&!document.querySelector('.mdK.kunci,.lmk.kunci,.kkt.kunci,.tgR.blm,.jnM .rhs')")); cek('progres asli tidak berubah',g.evaluate(sama)==a)
        g.evaluate("S.profil.tema='kabin';S.profil.rumah='jamur';gambar();void 0"); g.click('.fuS'); g.wait_for_timeout(500); cek('dimatikan, kembali ke progres asli',g.evaluate("!bolehJelajah()&&!!document.querySelector('.tgR.blm')&&(sudahCamp({camp:'tempa',penuh:1})||S.profil.tema==='burgundy')&&(punyaKartu(nomorHadiah('rumah','jamur'))||S.profil.rumah==='')") and g.evaluate(sama)==a)
        cek('tanpa galat',not er,er); c.close()
    b.close()
print('SEMUA LOLOS' if not GAGAL else f'GAGAL: {GAGAL}'); sys.exit(1 if GAGAL else 0)
