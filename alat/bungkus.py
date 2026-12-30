# Membungkus model/tokoh.glb jadi modul JavaScript, supaya bisa dimuat di semua tempat halaman ini dibuka.
import base64,os
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); b=open(A+'/model/tokoh.glb','rb').read()
open(A+'/model/tokoh.js','w').write('// Dibuat dari model/tokoh.glb: python3 alat/bungkus.py\nexport default "'+base64.b64encode(b).decode()+'";\n')
