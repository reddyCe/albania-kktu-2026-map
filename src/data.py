import json,re,glob,base64,math
from pyproj import Transformer
W='/tmp/claude-0/s/844822485739/scratchpad/'
T=Transformer.from_crs("+proj=tmerc +lat_0=0 +lon_0=20 +k=1 +x_0=500000 +y_0=0 +ellps=GRS80","EPSG:4326",always_xy=True)
def g(p): return [[round(c,6) for c in T.transform(*q)] for q in p]
C,D,P,X,V,R_,B='Construction permit','Development permit','Project change','Deadline extension','Developer change','Revised permit conditions','Beach service structures'
H,O,N,U,I='home','tour','energy','public','ind'
# id, cat, title, place, developer, permit, precision, lat, lon, radius m, how placed, {facts}
L=[
('0330-2',U,'Tirana International Airport expansion','Rinas, Krujë','Tirana International Airport',R_,'S',41.4147,19.7206,1300,'Airport site',dict(zone='3183, 3096')),
('0330-3',U,'Airport runway, taxiways and parking for Code E aircraft','Rinas, Krujë','Tirana International Airport',X,'S',41.4147,19.7206,1300,'Airport site',{}),
('0330-6',U,'Access road to Substation No. 3','Tirana municipality','Transmission System Operator (OST)',C,'E',0,0,0,'Start and end points printed on the plan',dict(zone='3517, 2947',length='1,332 m',pts=[(485407.257,4570570.774),(486226.559,4570188.635)])),
('0330-9',U,'“Dua të luaj” sports and children’s play area, phase 2','Kukës','Albanian Development Fund',C,'A',42.0769,20.4190,1400,'Town only: parcel number still to be looked up',dict(zone='2315',parcels='25/178',site='44,463 m²',gfa='140 m²',height='5.15 m')),
('0330-22',U,'Bylis archaeological park: visitor centre, parking and fencing','Hekal, Mallakastër','AICS Tirana',C,'S',40.5430,19.7378,700,'Bylis archaeological site',dict(zone='1945 (Bylis), 2160 (Klos)')),
('0330-23',U,'New building for Korçë regional hospital','Korçë','Korçë Hospital Service Directorate',C,'S',40.6111,20.7865,250,'Korçë hospital',dict(zone='8562',parcels='3/250',site='19,390 m²',gfa='12,000 m² above ground',floors='1–7 + 1 below')),
('0330-24',U,'Kukës prison complex','Bicaj, Kukës','General Directorate of Prisons',C,'A',41.9934,20.4106,1600,'Village of Bicaj, named on the plan',dict(zone='2839',parcels='727/3',site='29,462 m²',gfa='4,008 m² above ground',floors='2 + 1 below',height='8.4 m')),
('0330-27',U,'Faculty of Civil Engineering building','Rruga Muhamet Gjollesha, Tirana','Polytechnic University of Tirana',X,'S',41.32837,19.80176,150,'Faculty of Civil Engineering',dict(floors='1–7 + 1 below')),
('0330-28',U,'Faculty of Geology and Mining rebuild and Geology Museum','Rruga e Elbasanit, Tirana','Polytechnic University of Tirana',X,'S',41.31643,19.82865,150,'Faculty of Geology and Mining',{}),
('0330-31',U,'Offices and link bridge for the Special Prosecution (SPAK)','Tirana','SPAK',X+' and project change','S',41.33594,19.81290,300,'SPAK headquarters; the decision names no street',{}),
('0330-32',U,'Tirana landfill and incinerator, phase 1','Sharrë, Tirana','Integrated Energy BV SPV',X,'S',41.29406,19.76195,700,'Sharrë landfill',{}),
('0330-35',O,'Hotel Bamboo','Rruga Butrinti, Sarandë','Not stated in the agenda',V,'S',39.86716,20.01605,900,'Street named on the later plan for the same hotel',dict(floors='1, 6–7 + 2–4 below')),
('0330-36',O,'Delta Gardens residential and tourist complex','Palasë, Himarë','Not stated in the agenda',V,'A',40.1668,19.6240,1600,'Village of Palasë',dict(floors='1–4 + 2 below')),
('0330-37',H,'Wind Tower','Rruga Dritan Hoxha, Tirana','Not stated in the agenda',V,'S',41.33773,19.79068,450,'Street given for the tower in an earlier agenda',dict(floors='22 + 4 below')),
('0330-38',I,'Farm produce collection and processing complex','Lushnjë municipality','Not stated in the agenda',V,'A',40.9422,19.7060,7000,'Municipality only: the decision names no place',dict(floors='1')),
('0330-44',H,'Surf & Turf Tower','Rruga e Vilave, Shëngjin','Alessio Konstruksion',C,'S',41.80459,19.61303,900,'Street named on the plan',dict(zone='1987',parcels='13/18',site='738 m²',gfa='6,926 m²',floors='16 and 24 + 3 below',height='77.5 m')),
('0330-62',O,'Four-storey hotel','Rruga Kala, Krujë','Ardian Dedja and Roland Dedja',C,'S',41.5085,19.7947,400,'Castle road, named on the plan',dict(zone='8621',parcels='9/84, 9/55',site='1,147 m²',gfa='5,139 m²',floors='4 + 2 below',height='15.7 m')),
('0330-76',O,'Medical tourism, services and hotel building','Rruga e Fierit, Lushnjë','UPTC',C,'S',40.92941,19.70929,900,'Street named on the plan',dict(zone='8571',parcels='28/88',site='5,960 m²',gfa='10,614 m²',floors='8 + 1 below',height='30.2 m')),
('0330-84',I,'Birra Peja industrial and office complex','Vorë','Birra Peja Albania',C,'A',41.3914,19.6567,3500,'Town only: parcel number still to be looked up',dict(zone='1006',parcels='295/18, 294/17',site='66,200 m²',gfa='30,026 m² above ground',floors='1–3',height='14.1 m')),
('0330-88',N,'220 kV line for the EZ-5 solar park','Fier','EZ-5 Energy',C,'E',0,0,0,'13 pylon positions printed on the plan',dict(zone='1451, 3038',length='4.3 km',line=[(449152.631,4511777.148),(449214.556,4511530.577),(449605.360,4511509.672),(449799.155,4511326.009),(449799.008,4510874.405),(449798.845,4510357.482),(449798.517,4509880.857),(449797.957,4509374.296),(450045.216,4509094.162),(450365.560,4509071.703),(450538.915,4509061.354),(450716.754,4508872.476),(450814.695,4508768.453)])),
('0330-91',N,'110 kV line for the Gjorica solar park','Gjoricë–Shupenzë, Bulqizë','Info-Telecom Albsolar',C,'E',0,0,0,'21 pylon positions printed on the plan',dict(zone='1763, 1764, 1372, 3444',length='4.25 km',line=[(538746.967,4600057.094),(538699.199,4599938.376),(538669.816,4599795.978),(538588.689,4599663.728),(538450.051,4599495.071),(538330.159,4599349.221),(538201.577,4599192.799),(538063.132,4599024.379),(537918.752,4598823.476),(537787.786,4598697.449),(537673.091,4598656.06),(537484.96,4598657.834),(537340.861,4598659.194),(537111.107,4598692.735),(536759.489,4598744.236),(536500.932,4598782.105),(536174.306,4598829.944),(535989.281,4598857.043),(535868.627,4598874.715),(535608.431,4598978.246),(535381.45,4599126.888)])),
('0330-94',N,'35 kV line for the Power Energy solar park','Povelçë–Darëzezë, Fier','Power Energy',C,'E',0,0,0,'6 pylon positions printed on the plan',dict(zone='3038, 1451',length='1.61 km',line=[(450679.271,4511454.669),(450479.945,4511568.960),(450244.350,4511521.300),(450008.304,4511520.971),(449684.110,4511516.912),(449110.109,4511571.749)])),
('0330-98',H,'Residential and services building, 9–10 floors','Rruga Sul Elezi, Kukës','Ramallari',C,'S',42.07366,20.42309,250,'Street named on the plan',dict(zone='2315',parcels='34/74, 34/72',site='2,314 m²',gfa='13,283 m²',floors='9–10 + 2 below',height='39.7 m')),
('0417-1',N,'20 kV network and transformer cabins for Orikum','Orikum, Vlorë','Distribution System Operator (OSSH)',C,'E',0,0,0,'Positions of five new cabins printed on the plan',dict(zone='2832',length='6.36 km',pts=[(455490.0,4466274.0),(455697.1,4465912.7),(455490.8,4465778.7),(455290.5,4465918.9),(455229.9,4465591.6)])),
('0417-3',H,'Durrës Marina, Zone 15 residential building','Durrës Yachts & Marina','Durrës Marina',C,'S',41.3128,19.4636,500,'Marina development site',dict(zone='8514',parcels='18/25',site='5,508 m²',gfa='33,917 m²',floors='1–9 + 1 below',height='33 m')),
('0417-22',O,'Grand Hyatt Palasë resort and casino','Palasë, Himarë','White Roads Hotel',C,'A',40.1668,19.6240,1600,'Village of Palasë: parcel number still to be looked up',dict(zone='1739',parcels='68/119/1',site='3,273 m²',gfa='13,758 m²',floors='1–2 + 2–8 below',height='7.2 m')),
('0417-23',H,'Rolling Hills by the Lake, two-storey houses','Farkë, Tirana','Rolling Hills By The Lake',C,'A',41.3024,19.8748,2000,'Village of Farkë: parcel number still to be looked up',dict(zone='3550',parcels='151/32',floors='2')),
('0417-24',H,'Extension to a private house','Petrelë, Tirana','Private individuals',C,'A',41.2543,19.8565,2800,'Administrative unit of Petrelë',dict(zone='2735',gfa='2,433 m²',floors='1–3 + 1 below')),
('0417-29',H,'Residential and services complex, up to 15 floors','Rruga Selaniku and Bulevardi Blu, Kamëz','Sai Company',C,'S',41.3851,19.7606,300,'Next to Kamëz town hall, as drawn on the plan',dict(zone='2066',site='4,412 m²',gfa='29,031 m²',floors='2–4 and 15 + 2 below',height='53.6 m')),
('0417-34',H,'Amber','Rruga Ali Kolonja and Rruga Muhamet Gjollesha, Tirana','Inkoli',C,'S',41.3329,19.8037,150,'Street corner drawn on the plan',dict(zone='8210',parcels='3/112',site='664 m²',gfa='4,532 m²',floors='13–14 + 2 below',height='50.4 m')),
('0417-46',O,'Single-storey service building','Radhimë coast road, Vlorë','Festim Gjimaraj',C,'A',40.3699,19.4950,1800,'Radhimë: the plan shows the national road there',dict(zone='3140',parcels='1/1/11, 1/1/12, 1/1/13',site='670 m²',gfa='796 m²',floors='1 + 1 below',height='5.1 m')),
('0417-48',O,'Agritourism and sheep farm','Çajup, Libohovë','Pëllumb Koko',C,'A',40.1534,20.1582,7000,'Çajup road: the exact spot is uncertain',dict(zone='2482',parcels='409/24')),
('0417-51',O,'Hotel ETER extension','Golem, Kavajë','ETER',R_,'S',41.24128,19.5178,100,'Existing Hotel ETER, drawn next door on the plan',dict(zone='1791',parcels='101/120, 101/123',site='828 m²',gfa='6,691 m²',floors='1 and 9 + 3 below',height='32.5 m')),
('0417-52',O,'Hotel and tourist residences','Radhimë, Vlorë','Regina Group-Construction',R_,'A',40.3699,19.4950,1800,'Village of Radhimë: parcel number still to be looked up',dict(zone='3140',parcels='205/3')),
('0417-58',N,'Hydrosolar Energy solar plant, 2 MW','Povelçë, Fier','Hydrosolar Energy',D,'E',0,0,0,'Parcel corners printed on the plan',dict(zone='3038',parcels='99/3',site='20,800 m²',power='2 MW',poly=[(450892.165,4509136.014),(450981.35,4509210.76),(451090.501,4509075.49),(451000.688,4509001.716)])),
('0417-60',N,'Teksoen solar plant, 8.8 MW','Povelçë, Fier','IDI 2025',D,'A',40.7305,19.4208,3000,'Village of Povelçë: parcel numbers still to be looked up',dict(zone='3038',parcels='38/9, 37/3, 37/2, 37/1',power='8.8 MW')),
('0417-61',N,'Murati solar park, 10 MW','Vlashaj, Shupenzë, Bulqizë','Gerti',C,'A',41.5316,20.4056,2000,'Village of Vlashaj, named on the plan',dict(zone='3795',site='110,000 m²',power='10 MW')),
('0417-63',O,'Residential and hotel complex, 1–5 floors','Palasë, Himarë','Transferred to Palasa Hill',V,'A',40.1668,19.6240,1600,'Village of Palasë',dict(floors='1–5 + 1–3 below')),
('0417-64',O,'Green Coast beach service structures','Palasë–Dhërmi, Himarë','Green Coast',B,'E',0,0,0,'Boundary points printed on the plan',dict(pts=[(464264.309,4448729.419)])),
('0424-27',U,'Rebuild of the Martyrs’ Mausoleum','Rruga Aleksandër Goga, Durrës','Durrës municipality',C,'S',41.32681,19.4454,1300,'Street named in the decision: position along it is a guess',dict(zone='8512',parcels='16/89, 16/78, 16/84, 16/85',site='8,125 m²',gfa='939 m²',floors='1–2')),
('0424-28',U,'Police storage building','Tirana municipality','General Directorate of State Police',C,'A',41.2543,19.8565,2800,'Same cadastral zone as the Petrelë house approval',dict(zone='2735',gfa='596 m²',floors='2',height='9.7 m')),
('0424-32',H,'Durrës Marina, Zone 22 residential building','Durrës Yachts & Marina','Durrës Marina',C,'S',41.3128,19.4636,500,'Marina development site',dict(zone='8514',parcels='18/23',site='5,024 m²',gfa='26,606 m² above ground',floors='1–15 + 2 below',height='53.1 m')),
('0424-34',H,'Apartments and apart-hotel, 1–16 floors','Kavajë municipality','Arb & Trans-2010',C,'A',41.1856,19.5569,9000,'Municipality only: parcel numbers still to be looked up',dict(zone='3101',site='11,504 m²',gfa='69,401 m²',floors='1–16 + 2 below',height='55 m')),
('0424-35',H,'Lagje Vertikale (Vertical Neighbourhood)','Rruga Babë Rexha and Rruga Stavri Themeli, Tirana','G&P',C,'S',41.3275,19.7933,300,'Between the two streets drawn on the plan',dict(zone='8220',parcels='7/16, 7/254, 7/299, 7/650, 7/651',site='1,642 m²',gfa='16,321 m²',floors='15 + 3 below',height='56.7 m')),
('0424-42',H,'Residential tower, up to 20 floors','Rruga Gëzim Erebara, Tirana','T.R.E & Co',C,'S',41.3466,19.8456,150,'Street bend drawn on the plan',dict(zone='8130',parcels='4/208, 4/124, 4/125, 4/90, 4/93, 4/126',site='1,687 m²',gfa='16,393 m²',floors='1, 17, 19, 20 + 4 below',height='68.7 m')),
('0424-47',I,'KAYO textile factory','Kamëz municipality','KAYO',P,'A',41.3835,19.7604,4000,'Municipality only: parcel number still to be looked up',dict(zone='1066',parcels='1441/79',site='33,748 m²',gfa='14,172 m²',floors='3–4 + 1 below',height='20.5 m')),
('0424-48',N,'Hydrosolar Energy solar plant, 2 MW','Povelçë, Fier','Hydrosolar Energy',C,'E',0,0,0,'Parcel corners printed on the plan',dict(zone='3038',parcels='99/3',site='20,800 m²',power='2 MW',poly=[(450892.165,4509136.014),(450981.35,4509210.76),(451090.501,4509075.49),(451000.688,4509001.716)])),
('0429-1',N,'New section of 110 kV line at Akërni substation','Akërni, Vlorë','Transmission System Operator (OST)',C,'E',0,0,0,'3 pylon positions printed on the plan',dict(zone='3467',length='462 m',line=[(455296,4494455),(455067,4494509),(454841,4494473)])),
('0429-2',U,'Ulza Lake Nature Park','Ulëz, Mat','Ministry of Environment',P,'E',0,0,0,'5 positions printed on the plan',dict(pts=[(491307.5,4616460.6),(491090.9,4616258.1),(490919.4,4616443.4),(487919.6,4615286.3),(487609.4,4615928.4)])),
('0429-4',U,'Court of Appeal reconstruction and extra floor','Bulevardi Zhan d’Ark, Tirana','Court of Appeal of General Jurisdiction',C,'S',41.32714,19.82649,120,'Court of Appeal, on the boulevard drawn on the plan',dict(zone='8150',parcels='6/522, 6/522-N',site='2,226 m²',floors='2',height='7.9 m')),
('0429-48',I,'Vertigo Free Zone – Durrës Industrial Park','Xhafzotaj, Shijak','Vertigo',C,'A',41.3348,19.5214,2200,'Xhafzotaj: the plan shows it beside the Tirana–Durrës motorway',dict(zone='3852',site='135,215 m²',gfa='79,959 m²',floors='1–2 + 1 below',height='11.4 m')),
('0429-49',H,'Residential tower, 17 floors','Sarandë','N94',D,'A',39.8752,20.0065,1600,'Town only: parcel number still to be looked up',dict(zone='8641',parcels='23/269',site='1,000 m²',gfa='6,860 m²',floors='17 + 3 below',height='57.1 m')),
('0429-52',O,'Apartments and hotel, 2–8 floors','SH8 road, Radhimë, Vlorë','Sergio 1',C,'A',40.3699,19.4950,1800,'Village of Radhimë: parcel number still to be looked up',dict(zone='3140',parcels='209/6',site='1,600 m²',gfa='5,797 m²',floors='2–8 + 2 below',height='29.3 m')),
('0429-66',O,'Thymus tourist complex','Dhërmi, Himarë','Chaonian, Drimadhe I & I and Kostaq Duni',X,'A',40.1512,19.6414,2200,'Village of Dhërmi',{}),
('0717-3',U,'Vlorë regional landfill, phase 1','Sherishtë, Vlorë','Vlorë municipality',X,'A',40.4608,19.5439,1800,'Village given in press reports: the decision says only “Vlorë”',{}),
('0717-7',U,'Road transport directorate (DPSHTRR) headquarters','Tirana','General Directorate of Road Transport Services',X,'S',41.3220,19.7988,350,'Existing DPSHTRR offices',dict(floors='5 + 2 below')),
('0717-35',N,'3X Energy solar park, 70 MW','Savër, Lushnjë','3X Energy',C,'A',40.9075,19.6950,3500,'Village of Savër, named on the plan',dict(zone='3268',site='569,745 m²',power='70 MW')),
('0717-36',N,'Veko Energy solar plant, 2 MW','Darëzezë, Fier','Transferred from Veko to IS Energy',V,'A',40.7167,19.3795,2800,'Village of Darëzezë e Re',dict(power='2 MW')),
('0717-37',N,'Kryevidh wind farm, 12 turbines','Kryevidh, Rrogozhinë','Verbund Green Power Albania Wind',C,'E',0,0,0,'12 turbine positions printed on the plan',dict(power='72.6 MW',height='249 m',pts=[(459374,4548642),(459372,4549205),(460024,4549198),(460582,4549690),(460835,4549011),(460692,4548484),(460411,4548033),(461666,4548635),(461619,4549182),(461418,4549761),(461802,4550723),(461038,4549778)])),
('0717-53',O,'Hotel Bamboo, enlarged to 10–11 floors','Rruga Butrinti, Sarandë','Gerilda Hadëri',D+' change','S',39.86716,20.01605,900,'Street named on the plan: position along it is a guess',dict(zone='8642',parcels='15/238',site='356 m²',gfa='3,348 m²',floors='1, 10–11 + 3–5 below',height='43.5 m')),
('0717-56',O,'Dukagjini Resort, hotel and casino phase','Rana e Hedhun, Shëngjin','Dukagjini Group',D+' change','A',41.8300,19.5470,2200,'Beach area given in press reports',dict(zone='2568',parcels='1017/5, 1017/8',site='9,194 m²',gfa='36,542 m²',floors='2–7 + 2 below',height='27.5 m')),
('0717-79',H,'Residential and services building, 2–9 floors','Hajro Çakërri neighbourhood, Vlorë','Triumf HD',X,'A',40.4708,19.4913,1800,'City only: the neighbourhood is not on the base map',dict(floors='2–9 + 1 below')),
('0717-80',H,'Residential and services building, 5–7 floors','Rruga Murat Sefa, Durrës','Lisus-2001',X,'S',41.3209,19.4413,250,'Street named in the decision',dict(floors='5–7 + 1 below')),
('0717-84',O,'Beach service structures in ten municipalities','Coast and Lake Ohrid','Various beach operators',B,'A',0,0,0,'One dot per municipality on the published sheets, not per beach',dict(geo=[('Divjakë',19.455,40.955),('Durrës',19.503,41.296),('Himarë',19.735,40.103),('Kavajë',19.514,41.236),('Lezhë',19.595,41.795),('Pogradec',20.657,40.905),('Rrogozhinë',19.462,41.085),('Sarandë',20.000,39.868),('Shkodër',19.425,41.862),('Vlorë',19.480,40.430)])),
('0730-97',N,'Euron Solar photovoltaic plant, 100 MW','Povelçë, Fier','Euron Solar - PV',D,'E',0,0,0,'6 pylon positions printed on the plan: panels lie to the south-west',dict(zone='3038, 1655',site='1,029,449 m²',power='100 MW',line=[(453745.39,4511604.48),(453980.68,4511878.83),(454216.02,4512153.16),(454247.52,4512505.49),(454283.56,4512863.02),(454348.3,4513187.91)])),
('0813-18',O,'“Natyra e Qetë” eco-lodge and agritourism','SH25 road, Vau i Dejës','Dritan Canaj',D,'E',0,0,0,'Plot corners printed on the plan',dict(zone='1575',parcels='616-S1',site='15,000 m²',gfa='1,460 m²',floors='1–2',height='8 m',poly=[(472394.41,4655457.97),(472494.05,4655580.28),(472580.75,4655529.30),(472548.52,4655474.18),(472507.80,4655427.62)])),
('0813-63',O,'Beach service structures in eight municipalities','Adriatic and Ionian coast','Various beach operators',B,'A',0,0,0,'One dot per municipality on the published sheets, not per beach',dict(geo=[('Durrës',19.503,41.296),('Himarë',19.735,40.103),('Kavajë',19.514,41.236),('Lezhë',19.595,41.795),('Rrogozhinë',19.462,41.085),('Sarandë',20.000,39.868),('Shkodër',19.425,41.862),('Vlorë',19.480,40.430)])),
]
same=[('0330-35','0717-53'),('0330-2','0330-3'),('0417-58','0424-48')]
R=json.load(open(W+'rul.json')); AG={(r['date'],int(r['n'])):r['text'] for r in json.load(open(W+'items.json'))}
IX={}
for u,v in json.load(open(W+'decidx.json')).items(): IX.setdefault((v['date'],v['nr']),[]).append((u,v['pdfs']))
out=[];imgs={};seen={}
for i,cat,ti,pl,dev,per,pr,la,lo,r,how,f in L:
    d='2026-'+i[:2]+'-'+i[2:4]; n=int(i[5:]); s=R[f'{d}|{n}']; assert s['status'].startswith('Approved')
    e=dict(id=i,cat=cat,t=ti,pl=pl,dev=dev,per=per,pr=pr,how=how,r=r,date=d,n=n,cond='cond' in s['status'],ag=re.split(r'\s*Njoftim an',AG[(d,n)])[0].replace('- ','')[:600])
    geo=f.pop('geo',None)
    for k in('line','pts','poly'):
        if k in f: e['k']=k; e['c']=g(f.pop(k))
    if geo: e['k']='multi'; e['c']=[[a,b] for _,a,b in geo]; e['names']=[x for x,_,_ in geo]
    if 'c' in e: 
        c=e['c']; e['at']=c[len(c)//2] if e['k']=='line' else [round(sum(q[z] for q in c)/len(c),6) for z in(0,1)]
        if i=='0730-97': e['at']=c[0]
        if e['k']=='pts' and i in('0330-6','0429-2','0417-1'): e['at']=c[0]
    else: e['at']=[lo,la]
    key=tuple(e['at']); m=seen.get(key,0); seen[key]=m+1
    if m and e.get('k')!='multi':
        o={'E':35,'S':60,'A':260}[pr]; an=m*2.1; e['at']=[round(e['at'][0]+o*math.cos(an)/84000,6),round(e['at'][1]+o*math.sin(an)/111000,6)]
    e['f']=f; e['same']=[y for q in same if i in q for y in q if y!=i]
    ks=f'{d}_{n:03d}'; docs=[]
    for kind,nm in(('m','Site plan'),('d','Decision')):
        fs=sorted(glob.glob(W+f'w2/{ks}_{kind}*.webp'),key=lambda p:int(re.search(r'_[md](\d+)',p)[1]))
        if fs:
            docs.append([nm,[re.search(r'([^/]+)\.webp',p)[1] for p in fs]])
            for p in fs: imgs[re.search(r'([^/]+)\.webp',p)[1]]=base64.b64encode(open(p,'rb').read()).decode()
    e['docs']=docs; u,pd=IX[(d,n)][0]; pd=sorted(set(x for _,q in IX[(d,n)] for x in q))
    ds=[x for x in pd if not re.search('HARTA|PLANVEND|RREGULLOR',x.upper())]; mp=[x for x in pd if re.search('HARTA|PLANVEND',x.upper())]; rg=[x for x in pd if 'RREGULLOR' in x.upper()]
    e['url']=u; e['pdf']=[['Decision PDF',x] for x in ds]+[['Site plan PDF'+(f' {j+1}' if len(mp)>1 else ''),x] for j,x in enumerate(mp)]+[['Regulation PDF',x] for x in rg]
    out.append(e)
json.dump(out,open(W+'app.json','w'),ensure_ascii=False); json.dump(imgs,open(W+'imgs.json','w'))
from collections import Counter
print(len(out),Counter(e['pr'] for e in out),Counter(e['cat'] for e in out),Counter(e['cond'] for e in out),len(imgs),sum(map(len,imgs.values()))/1e6)
want={k for k,v in R.items() if v['status'].startswith('Approved')}; got={f"{e['date']}|{e['n']}" for e in out}; print(want^got, [e['id'] for e in out if not any(x[0]=='Decision' for x in e['docs']) or len(e['pdf'])<1])
print([ (e['id'],e['at']) for e in out if e['pr']=='E'])
