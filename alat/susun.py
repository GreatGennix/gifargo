# Menyusun semua gambar kota menjadi satu lembar siang dan satu lembar malam, dan 28 tahap es menjadi satu lembar.
# Jalankan sesudah alat/kota.py atau alat/es.py: python3 alat/susun.py
import os,json,shutil
from PIL import Image
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M=A+'/alat/mentah'; K=A+'/img/kota'; os.makedirs(K,exist_ok=True)
s=open(A+'/kota-data.js').read(); i=s.index('{'); j=s.index('};')+1; J=json.loads(s[i:j]); J.pop('lembar',None)
def lembar(nama,L,W):   # satu lembar siang dan satu lembar malam untuk sekelompok benda
    L=sorted(L,key=lambda n:-J['benda'][n]['h']); x=y=2; t=0
    for n in L:
        b=J['benda'][n]; w,h=b['w'],b['h']
        if x+w+2>W: x=2; y+=t+3; t=0
        b['a']=[x,y]; x+=w+3; t=max(t,h)
        if nama!='benda': b['l']=nama
    H=y+t+2
    for m in ('','-m'):
        q=Image.new('RGBA',(W,H))
        for n in L: i=Image.open(f'{M}/kota/{n}{m}.webp').convert('RGBA'); assert i.size==(J['benda'][n]['w'],J['benda'][n]['h']),(n,i.size); q.paste(i,tuple(J['benda'][n]['a']))
        q.save(f'{K}/{nama}{m}.webp',quality=86,method=6,alpha_quality=92)
    J.setdefault('ukuran',{})[nama]=[W,H]; J['lembar']=J['ukuran'].get('benda',[W,H])
    print(nama,W,H,[os.path.getsize(f'{K}/{nama}{m}.webp')//1024 for m in ('','-m')])
import re; k=open(A+'/alat/kota.py').read(); PESTA=eval(re.search(r'^PESTA=(\[.*\])',k,re.M).group(1)); RUMAH=[f'{g}_{c}' for g in ('jamur','kastil','kapal','teko') for c in 'abc']+['mon_tempa','mon_otak','mon_ombak']
lembar('benda',[n for n in J['benda'] if n not in PESTA+RUMAH],1600); lembar('pesta',PESTA,1500); lembar('rumah',RUMAH,1200)
for m in ('','-m'): shutil.copy(f'{M}/kota/dasar{m}.webp',f'{K}/dasar{m}.webp')
open(A+'/kota-data.js','w').write(s[:i]+json.dumps(J,separators=(',',':'))+s[j:])
if '--es' in __import__('sys').argv:
    S=440; q=Image.new('RGBA',(S*6,S*5)); [q.paste(Image.open(f'{M}/es/{k}.webp').convert('RGBA').resize((S,S),Image.LANCZOS),((k%6)*S,(k//6)*S)) for k in range(28)]; q.save(A+'/img/es.webp',quality=88,method=6,alpha_quality=92); print(os.path.getsize(A+'/img/es.webp')//1024)
