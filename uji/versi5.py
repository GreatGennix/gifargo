# Alur baru versi 5: campaign, buku, kartu tingkat tinggi, target langkah, hologram, suasana kota, tema dan lagu terkunci, dua bahasa.
import subprocess,time,datetime,sys
from playwright.sync_api import sync_playwright
import os; A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F='/tmp/uji/f/'; os.makedirs(F,exist_ok=True)
s=subprocess.Popen(['python3','-m','http.server','8128','--bind','127.0.0.1'],cwd=A,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.8); U='http://127.0.0.1:8128/index.html'; gagal=[]
def cek(n,ok,x=''):
    print(('lolos ' if ok else 'GAGAL ')+n, x if not ok else '')
    if not ok: gagal.append(n)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    def halaman(w,h,t):
        c=b.new_context(viewport={'width':w,'height':h},locale='id-ID',timezone_id='Asia/Jakarta',has_touch=w<760); c.route('**/model/**',lambda r:r.abort()); g=c.new_page(); g.er=[]; g.on('pageerror',lambda e:g.er.append((e.stack or str(e))[:300])); g.clock.install(time=t); g.goto(U); g.wait_for_timeout(700); return g
    def waktu(y,m,d,j,mn=0): return datetime.datetime(y,m,d,j,mn,tzinfo=datetime.timezone(datetime.timedelta(hours=7)))
    def mulai(g): g.evaluate("(()=>{S.mulai=null;S.profil={...AWAL,siap:true,nama:'Raka',berat:60,tinggi:168,umur:30,rutin:[],mulai:tglKini()};S.hari={};mulaiHari();S.hari[tglKini()].kartu=0;catatProfil()})()"); g.wait_for_timeout(300)
    def tutup(g):
        for _ in range(9):
            g.wait_for_timeout(700)
            if not g.locator('.raya').count(): return
            g.evaluate("lanjutRaya()")
    T="S.hari[tglKini()].tugas"
    g=halaman(1360,850,waktu(2027,1,1,8)); mulai(g)
    # campaign: tidak bisa diterima tanpa membaca syarat, lalu questnya langsung masuk
    g.evaluate("S.hari[tglKini()].dengar=true;gambar()"); g.wait_for_timeout(200); cek('campaign ditawarkan di beranda',g.locator('.bilah >> text=Campaign baru').count()==1); g.click('.sisi >> text=Tujuan'); g.wait_for_timeout(500); g.click('.spd.s-tempa'); g.wait_for_timeout(500); g.click('.cmL >> text=Pemula'); g.click('text=Terima tantangan'); g.wait_for_timeout(300); cek('syarat wajib dicentang',g.locator('#dlg.dcm').count()==1 and g.evaluate(T+".length")==0)
    g.click('.cmC'); g.wait_for_timeout(200); g.click('text=Terima tantangan'); g.wait_for_timeout(700); cek('empat quest masuk hari ini',g.evaluate(T+".filter(x=>x.camp==='tempa').map(x=>x.n).join('|')")=='Push-up 10 kali|Sit-up 10 kali|Squat 10 kali|Lari atau jalan cepat 1 km',g.evaluate(T+".map(x=>x.n).join('|')")); cek('pindah ke beranda dan ada barisnya',g.locator('.cmB.s-tempa').count()==1 and g.locator('.jl').count()==4)
    n=g.evaluate(T+".length"); g.evaluate("AKSI.hapus({t:tglKini(),id:"+T+"[0].id})"); g.wait_for_timeout(200); cek('quest tidak bisa dihapus satu per satu',g.evaluate(T+".length")==n)
    # menyentuh kotak: cahaya terbang ke kota
    g.click('.jl >> nth=0'); g.wait_for_timeout(120); cek('cahaya terbang dan riak muncul',g.locator('.klt').count()==1 and g.locator('.rik').count()>=1,[g.locator('.klt').count(),g.locator('.rik').count()]); g.wait_for_timeout(900); cek('cahayanya hilang sendiri',g.locator('.klt').count()==0)
    for i in range(1,4): g.evaluate("(()=>{const x="+T+f"[{i}];AKSI.centang({{t:tglKini(),id:x.id}},document.body)}})()"); g.wait_for_timeout(150)
    tutup(g); cek('hari pertama ditempa',g.evaluate('tempaKu().hari')==1)
    # hari kosong memakan nyawa, dan hari-hari berikutnya sampai tamat
    g.evaluate("""(()=>{for(let i=1;i<29;i++){const t=geser('2027-01-01',i);if(i===5)continue;S.hari[t]={mulai:true,kartu:i%16,tugas:questTempa(1,'pemula').map((q,k)=>({id:t+k,n:q.n,kat:'tubuh',jam:'',menit:q.menit,ok:true,camp:'tempa',q:q.q,hr:i}))}}})()"""); g.clock.set_system_time(waktu(2027,1,30,9)); g.evaluate('mulaiHari();gambar()'); tutup(g); r=g.evaluate('tempaKu()'); cek('satu hari terlewat, nyawa tinggal dua',r['nyawa']==2 and r['hari']==28,r)
    g.evaluate("(()=>{"+T+".forEach(x=>{x.ok=true});catat()})()"); tutup(g); g.clock.set_system_time(waktu(2027,1,31,9)); g.evaluate('mulaiHari();gambar()'); g.wait_for_timeout(300); g.evaluate("(()=>{const L="+T+";for(const x of L)x.ok=true;S.hari[tglKini()].raya=true;catat();cekNaik()})()"); ad=[]
    for _ in range(12):
        g.wait_for_timeout(700)
        if not g.locator('.raya').count(): break
        ad.append(g.inner_text('.raya h2')); (g.screenshot(path=F+'tamat.png') if 'ditempa' in ad[-1] else None); g.evaluate('lanjutRaya()')
    cek('tamat dirayakan sekali',ad.count('Kamu sudah ditempa')==1,ad); q=g.evaluate("({m:S.profil.monumen,g:S.profil.gelar,b:(S.profil.bonus||[]).map(x=>x.min),k:kunciKu().skin({camp:'tempa'}),md:S.profil.medali.includes('tempa'),h:kunciKu().hias({camp:'tempa'})})"); cek('monumen, gelar, medali, skin, dan kartu Beyond',q['m']==['mon_tempa'] and q['g']=='Yang Ditempa' and 7 in q['b'] and q['k'] and q['md'] and q['h'],q)
    # kartu hadiah: tiga bungkus, yang terakhir Beyond
    g.evaluate("S.hari[tglKini()].kartu=1;catat()"); K=[]
    for _ in range(3):
        if not g.evaluate("!!bonusMenunggu()"): break
        g.evaluate("AKSI.bukaBonus()"); g.wait_for_timeout(500); K.append(g.evaluate("KARTU[S.gacha.i].tk")); g.evaluate("AKSI.sobek()"); g.wait_for_timeout(1500); g.click('.krt'); g.wait_for_timeout(900); (g.screenshot(path=F+'beyond.png') if K[-1]==7 else None); g.evaluate("AKSI.kartuSimpan({},document.querySelector('.krt'))"); g.wait_for_timeout(900)
    cek('kartu campaign menepati tingkatnya',len(K)==3 and max(K)==7,K); cek('kartu campaign tercatat',g.evaluate("S.hari[tglKini()].kartu2.length")==3); tutup(g)
    g.evaluate("AKSI.pakaiCamp({id:'penempa'})"); g.wait_for_timeout(400); cek('skin Penempa Diri dipakai beserta kursornya',g.evaluate("[gayaKu().id,gayaKu().k].join()")=='penempa,tempa' and g.locator('.ksr').count()==1,g.evaluate("[gayaKu().id,gayaKu().k].join()"))
    # Big Brain Time
    g.evaluate("AKSI.campaign({k:'otak'})"); g.wait_for_timeout(300); g.click('.cmC'); g.click('text=Terima tantangan'); g.wait_for_timeout(600); cek('tugas membaca masuk',g.evaluate(T+".some(x=>x.camp==='otak')"))
    g.evaluate("AKSI.campaign({k:'otak'})"); g.wait_for_timeout(300); g.click('text=Catat buku yang selesai'); g.wait_for_timeout(300); g.click('text=Nyalakan satu titik'); g.wait_for_timeout(200); cek('buku tanpa judul ditolak',g.locator('.slh').count()==1 and g.evaluate('bukuKu().length')==0)
    g.fill('#bk-j','Laut Bercerita'); g.fill('#bk-p','Leila S. Chudori'); g.fill('#bk-h','379'); g.fill('#bk-r','Ceritanya tentang kehilangan. Aku menempel di bagian keluarganya. Aku setuju bahwa mengingat itu penting.'); g.wait_for_timeout(200); g.click('text=Nyalakan satu titik'); g.wait_for_timeout(700); cek('buku pertama menyala',g.evaluate('bukuKu().length')==1,g.inner_text('#dlg') if g.locator('#dlg').count() else ''); g.screenshot(path=F+'buku.png')
    g.evaluate("(()=>{const B=campKu('otak').buku;for(let i=0;i<23;i++)B.push({id:'q'+i,j:'Judul '+i,p:'Penulis',t:'buku',h:150,m:0,r:'a',tgl:'2027-01-0'+(1+i%9)});S.dlg=null;catatProfil()})()"); g.evaluate("AKSI.bukuTulis({})"); g.wait_for_timeout(200); g.fill('#bk-j','Kedua puluh lima'); g.fill('#bk-p','Aku'); g.fill('#bk-h','200'); g.fill('#bk-r','Ini buku bagus sekali. Tokohnya kuat dan lucu. Aku mau baca lagi nanti.'); g.click('text=Nyalakan satu titik'); g.wait_for_timeout(500); cek('buku ke-25 memberi kartu Epic',g.evaluate("(S.profil.bonus||[]).some(x=>x.min===4)"),g.evaluate("JSON.stringify([bukuKu().length,S.profil.bonus,S.profil.diberi])")); g.evaluate("S.dlg=null;gambar()"); tutup(g)
    # target langkah, hologram, suasana
    g.click('.sisi >> text=Badan'); g.wait_for_timeout(500); g.click('.lab [data-k=langkah]'); g.wait_for_timeout(300); g.click('.lab [data-a=targetLangkah]'); g.wait_for_timeout(300); g.click('.trP >> text=7.000'); g.wait_for_timeout(300); cek('target langkah berubah',g.evaluate('S.profil.langkah')==7000 and 'Target 7.000' in g.inner_text('.lab')); g.click('.lab [data-k=air]'); g.wait_for_timeout(300); cek('sepuluh otot, empat dampak langkah, empat dampak air',g.evaluate("[Object.keys(OTOT).length,Object.keys(LANGKAH_D).length,Object.keys(AIR_D).length].join()")=='10,4,4'); cek('setiap klaim punya sumber',g.evaluate("[...Object.values(OTOT),...Object.values(AIR_D)].every(x=>SUM[x.s])"))
    for (y,m,d,j,ac,nm) in [(2027,8,17,9,'parade','Hari Kemerdekaan'),(2027,2,17,20,'pasar','Pasar Malam'),(2027,2,20,9,'balon','Festival Balon Udara'),(2027,2,21,10,'bunga','Karnaval Bunga')]:
        g.clock.set_system_time(waktu(y,m,d,j)); g.evaluate("S.hari[tglKini()]={mulai:true,kartu:1,tugas:[]};S.gacha=null;AKSI.ke({k:'hari'})"); g.wait_for_timeout(500); cek(f'suasana {nm}',g.evaluate('suaKini().acara')==ac and nm in g.inner_text('.suC'),[g.evaluate('suaKini()'),g.inner_text('.suC')])
    g.click('.suC'); g.wait_for_timeout(300); g.click('.dsu >> text=Malam Tokyo'); g.wait_for_timeout(500); cek('mencoba suasana lain',g.evaluate('suaKini().langit')=='tokyo' and g.locator('.suC.coba').count()==1); g.click('.suC.coba'); g.wait_for_timeout(300); cek('kembali ke jam sekarang',g.evaluate('!S.suaCoba'))
    # tema dan lagu terkunci sampai kartunya ada
    g.evaluate("for(const t in S.hari){delete S.hari[t].kartu2;S.hari[t].kartu=0}AKSI.ke({k:'setelan'});AKSI.setB({k:'tema'})"); g.wait_for_timeout(300); cek('empat tema bergerak terkunci',g.locator('.tms button:disabled').count()==4); g.evaluate("S.hari[tglKini()].kartu=43;gambar()"); g.wait_for_timeout(300); g.click('.tms >> text=Tirai Aurora'); g.wait_for_timeout(700); cek('tema dari kartu bisa dipakai',g.evaluate("document.documentElement.dataset.tema")=='aurora' and g.locator('canvas.ltr').count()==1); g.evaluate("AKSI.setB({k:'kota'})"); g.wait_for_timeout(200); cek('empat bentuk rumah terkunci',g.locator('.rmP button:disabled').count()==4)
    # bahasa
    g.evaluate("S.dlg=null;gambar()"); g.wait_for_timeout(200); g.click('.stl >> text=Bahasa'); g.wait_for_timeout(300); g.click('.bhP >> text=English'); g.wait_for_timeout(500); cek('menu berbahasa Inggris',g.locator('.sisi >> text=Goals').count()==1 and g.locator('h1 >> text=Settings').count()==1); g.evaluate("S.dlg=null;AKSI.ke({k:'hari'})"); g.wait_for_timeout(400); g.fill('#masuk','call mom tomorrow at 7 pm'); g.keyboard.press('Enter'); g.wait_for_timeout(400); cek('menulis tugas dalam bahasa Inggris',g.evaluate("(S.hari[geser(tglKini(),1)].tugas||[]).some(x=>x.n==='Call mom'&&x.jam==='19:00'&&x.kat==='relasi')"),g.evaluate("JSON.stringify(S.hari[geser(tglKini(),1)])")); cek('pesannya berbahasa Inggris','added to' in (g.inner_text('.kbr') if g.locator('.kbr').count() else ''),g.inner_text('.kbr') if g.locator('.kbr').count() else ''); g.reload(); g.wait_for_timeout(1000); cek('bahasa diingat',g.locator('.sisi >> text=Goals').count()==1 and g.evaluate("document.documentElement.lang")=='en')
    # lagu baru
    g.evaluate("(async()=>{await MUSIK.putar('kidung')})()"); g.wait_for_timeout(2500); cek('lagu Kidung Kecapi berjalan',g.evaluate('MUSIK.main'),g.er)
    cek('tanpa galat',not g.er,g.er[:3])
    # HP: tidak ada yang melebihi lebar layar di semua tab, dua bahasa
    h=halaman(360,740,waktu(2027,3,10,20)); lebar=[]
    for bh in ('id','en'):
        h.evaluate(f"S.profil.bahasa='{bh}';AKSI.contoh();S.jamC=+new Date(2027,4,27,20,30);TERJEMAH.lupa();gambar()"); h.wait_for_timeout(500)
        for k in ('hari','tujuan','kalender','badan','tahun','karakter','bersih','setelan'):
            h.evaluate(f"AKSI.ke({{k:'{k}'}})"); h.wait_for_timeout(300); w=h.evaluate("document.documentElement.scrollWidth"); lebar.append((bh,k,w)) if w>360 else None
            po=h.evaluate("[...document.querySelectorAll('main button, main h1, main h2, nav.bawah span, main .cp')].filter(e=>{const c=e.closest('.gsI,.hlm,.hlI,[id^=h-]');if(c)return false;const r=e.getBoundingClientRect();return r.width&&(r.right>362||r.left<-2)}).map(e=>e.textContent.slice(0,30)).slice(0,3)"); lebar.append((bh,k,po)) if po else None
    cek('HP 360 px: tidak ada yang keluar layar',not lebar,lebar[:6]); cek('HP tanpa galat',not h.er,h.er[:3])
    b.close()
finally: s.terminate()
print('GAGAL: '+', '.join(gagal) if gagal else 'SEMUA LOLOS')
