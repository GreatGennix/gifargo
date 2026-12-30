# Tulisan yang sedang diketik tidak boleh hilang walau layar digambar ulang dan kartu di sekitarnya berubah.
import os,sys,http.server,threading
from playwright.sync_api import sync_playwright
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=A,**k)
    def log_message(s,*a): pass
v=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=v.serve_forever,daemon=True).start(); gagal=[]
def cek(n,ok,x=''):
    print(('lolos ' if ok else 'GAGAL ')+n,x if not ok else ''); gagal.append(n) if not ok else None
SIAP="""(async()=>{S.mulai=null;S.profil.siap=true;S.profil.nama='Dina';S.hari[tglKini()]={mulai:true,dengar:true,kartu:0,tugas:[{id:'z',n:'Rapat',kat:'kerja',jam:'',menit:20},{id:'y',n:'Baca',kat:'ilmu',jam:'23:50',menit:20}]};S.gacha=null;S.dlg=null;gambar();await new Promise(r=>setTimeout(r,300))})()"""
ACAK="""async(benih)=>{let q=benih;const R=n=>{q=(q*1103515245+12345)&0x7fffffff;return q%n},T=tglKini(),km=geser(T,-1),jeda=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))),hasil=[];
const ubah=[()=>{const h=S.hari[T];if(h.kartu===undefined)h.kartu=0;else delete h.kartu;S.nantiKartu=T},()=>{if(S.hari[km])delete S.hari[km];else S.hari[km]={mulai:true,tugas:[{id:'k'+R(99),n:'Tertinggal',kat:'kerja',jam:'',menit:15,ok:false}]}},()=>{S.versiBaru=!S.versiBaru},()=>{S.atur=!S.atur},()=>{S.hari[T].tugas.push({id:'n'+R(9999),n:'Baru '+R(99),kat:'kerja',jam:R(2)?'09:00':'',menit:R(9)*60+15})},()=>{S.hari[T].tugas.splice(R(S.hari[T].tugas.length||1),1)},()=>{S.hari[T].tugas.forEach(x=>x.ok=!x.ok)},()=>{S.hari[T].air=R(9)},()=>{S.kabar=S.kabar?'':'Halo'},()=>{S.hari[T].istirahat=!S.hari[T].istirahat},()=>{S.profil.bonus=(S.profil.bonus||[]).length?[]:[{min:3,dari:'tempa'}]}];
const rangka=(n)=>n.nodeType!==1?'':(n.classList.contains('kota')||n.classList.contains('p3d')||n.tagName==='svg')?n.tagName+'.':n.tagName+'.'+(n.className.baseVal??n.className).split(' ')[0]+'#'+n.id+'('+[...n.children].filter(c=>!/^(rik|ptk|klt)/.test(c.className)).map(rangka).join(',')+')';
let i=document.getElementById('masuk');i.focus();i.value='rapat besok jam 3';i.setSelectionRange(5,5);let ganti=0;
for(let n=0;n<160;n++){const u=R(ubah.length);ubah[u]();if(R(3)===0)ubah[R(ubah.length)]();S.raya=null;S.dlg=null;S.gacha=null;S.pling=null;gambar();await jeda();const j=document.getElementById('masuk');if(!j){hasil.push('kolom hilang '+u);break}if(j!==i){ganti++;i=j}if(j.value!=='rapat besok jam 3')hasil.push('isi '+u+' '+j.value);if(document.activeElement!==j)hasil.push('fokus '+u);if(j.selectionStart!==5)hasil.push('kursor '+u);
const t=document.createElement('div');t.innerHTML=halaman();const a=rangka(document.querySelector('#app main')),b=rangka(t.querySelector('main'));if(a!==b){let z=0;while(a[z]===b[z])z++;hasil.push('susunan '+u+' '+a.slice(Math.max(0,z-60),z+60)+' <> '+b.slice(Math.max(0,z-60),z+60))}if(hasil.length>4)break}
return {hasil,ganti}}"""
with sync_playwright() as p:
    b=p.chromium.launch(); er=[]
    for nama,w,h in (('HP',390,844),('laptop',1366,850)):
        c=b.new_context(viewport={'width':w,'height':h},locale='id-ID',timezone_id='Asia/Jakarta'); g=c.new_page(); g.on('pageerror',lambda e:er.append(str(e)[:200])); g.goto(f'http://127.0.0.1:{v.server_port}/index.html'); g.wait_for_timeout(900); g.evaluate(SIAP)
        for benih in (7,91,2027):
            r=g.evaluate(ACAK,benih); cek(f'{nama}: tulisan, kursor, dan susunan bertahan ({benih})',not r['hasil'],r); cek(f'{nama}: kolomnya tidak diganti ({benih})',r['ganti']==0,r['ganti'])
        # pop-up kartu harian menunggu sampai selesai mengetik
        g.evaluate("S.atur=false;S.versiBaru=false;S.hari[tglKini()]={mulai:true,dengar:true,tugas:[]};S.nantiKartu='';document.getElementById('masuk').value='';gambar()"); g.wait_for_timeout(200); g.click('#masuk'); g.keyboard.type('beli '); g.evaluate('tawarKartu(100)'); g.wait_for_timeout(500); cek(f'{nama}: pop-up kartu menunggu',g.evaluate('!S.gacha') and g.input_value('#masuk')=='beli '); g.keyboard.type('kopi'); g.keyboard.press('Enter'); g.wait_for_timeout(500); cek(f'{nama}: tugas tersimpan',g.evaluate("JSON.parse(localStorage.gifargo)['h-'+tglKini()].tugas.some(x=>x.n==='Beli kopi')")); cek(f'{nama}: kolom kosong lagi',g.input_value('#masuk')=='')
        c.close()
    b.close()
cek('tanpa galat',not er,er[:3]); print('SEMUA LOLOS' if not gagal else f'{len(gagal)} GAGAL: {gagal}'); sys.exit(bool(gagal))
