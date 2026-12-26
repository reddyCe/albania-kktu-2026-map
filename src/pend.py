import json,re,unicodedata
items=json.load(open('items.json')); app=json.load(open('app.json'))
def strip(s): return unicodedata.normalize('NFD',s).encode('ascii','ignore').decode()
def norm(s): return re.sub(r'[^a-z0-9 ]',' ',strip(s).lower())
def key(s): return re.sub(r'[^a-z]','',strip(s).lower())

# ---- municipality centroids (approx, town level), lon,lat ----
MUNI={
'tirane':(19.818,41.328),'durres':(19.445,41.323),'vlore':(19.489,40.466),'shkoder':(19.512,42.068),
'elbasan':(20.082,41.112),'fier':(19.556,40.724),'korce':(20.780,40.617),'berat':(19.951,40.705),
'lushnje':(19.705,40.942),'kavaje':(19.557,41.185),'pogradec':(20.652,40.902),'sarande':(19.998,39.875),
'gjirokaster':(20.139,40.075),'lezhe':(19.643,41.785),'kukes':(20.422,42.077),'kamez':(19.767,41.382),
'kruje':(19.793,41.509),'kucove':(19.914,40.801),'patos':(19.618,40.683),'mat':(20.009,41.610),
'diber':(20.427,41.685),'librazhd':(20.316,41.182),'gramsh':(20.185,40.868),'permet':(20.352,40.236),
'tepelene':(20.019,40.296),'himare':(19.745,40.100),'konispol':(20.181,39.660),'delvine':(20.096,39.949),
'mallakaster':(19.735,40.600),'roskovec':(19.700,40.738),'divjake':(19.533,40.995),'belsh':(19.886,40.989),
'cerrik':(19.978,41.032),'peqin':(19.750,41.046),'rrogozhine':(19.671,41.077),'vore':(19.653,41.391),
'shijak':(19.567,41.345),'kurbin':(19.712,41.636),'mirdite':(19.878,41.767),'puke':(19.896,42.047),
'vau i dejes':(19.645,42.011),'vaudejes':(19.645,42.011),'malesi e madhe':(19.436,42.206),'has':(20.414,42.195),
'tropoje':(20.077,42.359),'klos':(20.096,41.507),'bulqize':(20.223,41.496),'prrenjas':(20.545,41.067),
'maliq':(20.700,40.709),'devoll':(20.993,40.625),'kolonje':(20.677,40.335),'pustec':(20.750,40.800),
'finiq':(20.057,39.905),'dropull':(20.230,39.950),'memaliaj':(19.996,40.351),'selenice':(19.633,40.532),
'ura vajgurore':(19.877,40.767),'uravajgurore':(19.877,40.767),'polican':(20.097,40.613),'skrapar':(20.223,40.511),
'fushe arrez':(20.036,42.064),'fushearrez':(20.036,42.064),'peshkopi':(20.427,41.685),'burrel':(20.009,41.610),
'kuçove':(19.914,40.801),'maliqi':(20.700,40.709),
}
# anchor from approvals where possible (more accurate, guaranteed in-country)
def muni_of(t):
    t=' '+re.sub(r'\s+',' ',t)+' '
    m=re.search(r'[Bb]ashki(?:n[eë]|a|t[eë])?\s+["“]?([A-ZËÇ][\w\.\-ëçÿ]*(?:\s+(?:i|e|së|madhe|vajgurore|Dejës|Arrëz)\b)?)',t)
    if not m: m=re.search(r'vendndodhje\s+(?:n[eë]\s+)?([A-ZËÇ][\w\-ëç]+)',t)
    return m.group(1).strip(' .,"”') if m else ''
anc={}
for a in app:
    mk=key(muni_of(a['ag']))
    if mk: anc.setdefault(mk,[]).append(a['at'])
for mk,v in anc.items():
    MUNI[mk]=(sum(c[0] for c in v)/len(v),sum(c[1] for c in v)/len(v))

# ---- approval matching (to exclude already-approved) ----
def quoted(t):
    m=re.findall(r'[“"]([^”"]{4,})[”"]',t); return norm(max(m,key=len)) if m else ''
def dev(t):
    m=re.search(r'zhvillues[e]?\s+["“]?([^”"\n,\.]{3,40})',t,re.I); return key(m.group(1)) if m else ''
asig=[(quoted(a['ag']),dev(a['ag'])) for a in app]
def approved(t):
    q=quoted(t); qt=set(q.split()); d=dev(t)
    for aq,ad in asig:
        if q and aq and (q==aq or (len(qt)>2 and len(qt&set(aq.split()))>=max(3,.7*len(qt)))): return True
        if d and ad and d==ad and q and aq and len(qt&set(aq.split()))>=2: return True
    return False

CAT=[('energy',r'\bk[vw]\b|\bmw\b|solar|fotovoltaik|energji|n.?stacion|nenstacion|transmetim|hidrocentral|gjenerim|panel|\bere\b|gazsjelles|tap\b'),
     ('tour',r'hotel|turist|turizem|resort|pushim|plazh|yje|guest|villa e turizm'),
     ('ind',r'industrial|fabrik|uzin|magazin|\bdepo\b|logjistik|perpunim|prodhim|park tregtar|rafineri|inert|asfalto|betoni'),
     ('public',r'rrug|\bure\b|\bura\b|shkoll|spital|shendet|ujesjell|kanalizim|publik|shesh|muze|stadium|varrez|aeroport|\bport\b|rehabilitim|kopesht|universitet|qender|pallat sporti|sheshi|mauzole|kishe|xhami|objekt kulti'),
     ('home',r'.')]
def cat(t):
    n=norm(t)
    for c,rx in CAT:
        if re.search(rx,n): return c
    return 'home'

AG={x['date']:x['file'] for x in items if x['date'].startswith('2026')}
def agurl(f):
    return 'https://azht.gov.al/wp-content/uploads/'+re.sub(r'^(\d{4})_(\d{2})_',r'\1/\2/',f)

def kind(t):
    if re.search(r'shfuqiz',t,re.I): return 'revoke'
    if re.search(r'ndryshime? n[eë] vendimin|ndryshimin e vendimit|rishikim',t,re.I): return 'amend'
    if re.match(r'\s*Leje',t): return 'permit'
    return 'other'
def objname(t):
    m=re.findall(r'[“"]([^”"]{4,})[”"]',t)
    return re.sub(r'\s+',' ',max(m,key=len)).strip() if m else re.sub(r'^\s*Leje\s+\w+\s+(?:Infrastrukture\s+)?p[eë]r objektin:?\s*','',t,flags=re.I)[:90]

out=[]; miss={}
it26=[x for x in items if x['date'].startswith('2026')]
for x in it26:
    t=x['text']
    if kind(t)!='permit' or approved(t): continue
    mk=key(muni_of(t))
    if mk not in MUNI:
        miss[mk]=miss.get(mk,0)+1; continue
    out.append((x['date'],x['n'],mk,cat(t),objname(t)))
from collections import Counter
print('pending permits placed:',len(out))
print('by category:',dict(Counter(c for *_,c,_ in out)))
print('by meeting:',dict(sorted(Counter(d for d,*_ in out).items())))
print('MISSING municipality (count):',dict(sorted(miss.items(),key=lambda x:-x[1])[:25]))
print('missing total items:',sum(miss.values()))
print('\n--- samples ---')
for r in out[:6]: print(r[0],r[2],'|',r[3],'|',r[4][:80])
