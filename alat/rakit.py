# Menulis sw.js: daftar berkas beserta sidik jarinya, supaya aplikasi jalan tanpa internet dan pembaruan hanya mengunduh yang berubah.
# Jalankan setiap kali ada berkas yang berubah: python3 alat/rakit.py
import os,hashlib,json
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def kirim(r): return not (r.startswith(('alat/','uji/','.','img/layar/')) or '__pycache__' in r or r in ('README.md','LISENSI.md','uji3d.html','sw.js','model/tokoh.glb','img/bagikan.jpg','img/ikon3d/gembok.webp','img/ikon3d/bintang.webp','img/kartu/e_x.webp'))
B={}
for d,_,F in os.walk(A):
    for f in F:
        r=os.path.relpath(os.path.join(d,f),A).replace(os.sep,'/')
        if kirim(r): B[r]=hashlib.sha256(open(os.path.join(A,r),'rb').read()).hexdigest()[:10]
lap={k[:-7] for k in B if k.startswith('img/kartu/') and k.endswith('-l.webp')}; B={k:v for k,v in sorted(B.items()) if not (k.startswith('img/kartu/') and k[:-5] in lap)}
inti=[k for k in B if (k.endswith(('.js','.css','.html','.webmanifest','.woff2')) and k!='model/tubuh.js') or k in ('img/ikon-192.png','img/kartu/kecil.webp') or k.startswith(('img/kota/','img/hadiah/','img/ikon3d/')) or k in ('img/skin/perintis.webp',)]
lain=[k for k in B if k not in inti and not k.startswith('musik/')]
isi=open(os.path.join(A,'alat','sw-pola.js')).read().replace('/*BERKAS*/{}',json.dumps(B,separators=(',',':'))).replace('/*INTI*/[]',json.dumps(inti,separators=(',',':'))).replace('/*LAIN*/[]',json.dumps(lain,separators=(',',':')))
open(os.path.join(A,'sw.js'),'w').write(isi); mb=lambda L:round(sum(os.path.getsize(os.path.join(A,x)) for x in L)/1e6,1)
print(len(B),'berkas. Inti',len(inti),mb(inti),'MB. Sisanya',len(lain),mb(lain),'MB. Musik',mb([k for k in B if k.startswith('musik/')]),'MB')
