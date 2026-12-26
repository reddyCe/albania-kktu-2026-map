import json,glob,base64,os
W='/tmp/claude-0/s/844822485739/scratchpad/'
im=json.load(open(W+'imgs.json'))
for f in glob.glob(W+'hero/*.webp'): im['h'+os.path.basename(f)[:-5]]=base64.b64encode(open(f,'rb').read()).decode()
d=json.dumps(json.load(open(W+'app.json')),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
h=open(W+'page.html').read().replace('/*DATA*/',d).replace('/*IMGS*/',json.dumps(im,separators=(',',':')))
open('/home/user/KKTU_approvals_map_2026.html','w').write(h); print(len(h)/1e6,'MB')
