import json,glob,base64,os
W='/tmp/claude-0/s/844822485739/scratchpad/'
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
im=json.load(open(W+'imgs.json'))
for f in glob.glob(W+'hero/*.webp'): im['h'+os.path.basename(f)[:-5]]=b(f)
_a=json.load(open(W+'app.json'))+json.load(open(W+'pend.json'))
d=json.dumps(_a,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
font='@font-face{font-family:Jakarta;font-weight:200 800;font-display:swap;src:url(data:font/woff2;base64,'+b(W+'v2/j-latin.woff2')+') format("woff2")}'
h=open(W+'page2.html').read().replace('/*FONT*/',font).replace('/*DATA*/',d).replace('/*IMGS*/',json.dumps(im,separators=(',',':')))
open('/home/user/KKTU_approvals_map_2026_glass.html','w').write(h); print(len(h)/1e6,'MB')
