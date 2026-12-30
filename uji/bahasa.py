# Memeriksa bahasa Inggris: membuka semua layar dan melaporkan kalimat yang masih berbahasa Indonesia.
import sys,threading,http.server,json,os
from playwright.sync_api import sync_playwright
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=A,**k)
    def log_message(s,*a): pass
v=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=v.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--blink-settings=imagesEnabled=false']); c=b.new_context(viewport={'width':1360,'height':850},locale='id-ID',timezone_id='Asia/Jakarta'); g=c.new_page(); g.on('pageerror',lambda e:print('GALAT',str(e)[:300])); g.on('console',lambda m:print(m.text[:300]) if 'JELAJAH' in m.text else None)
    g.goto(f'http://127.0.0.1:{v.server_port}/index.html'); g.wait_for_timeout(900); g.add_script_tag(path=A+'/uji/jelajah.js'); L=g.evaluate('JELAJAH().catch(e=>["GALAT "+e.stack])'); b.close()
    json.dump(L,open('/tmp/uji/kosong.json','w'),ensure_ascii=False,indent=0); print(len(L),'kalimat belum diterjemahkan')
    if len(L)<80 or '-v' in sys.argv: print('\n'.join(L))
sys.exit(1 if L else 0)
