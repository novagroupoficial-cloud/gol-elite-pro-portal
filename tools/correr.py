import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — domingo 13-dic-2026 (rutina diaria 05:2x ECU). SportyTrader no accesible desde la rutina (permiso no respondido). Calendario: Sky Sports (ENG), eldesmarque (ESP), nationaldailypress.it (ITA), fussballdaten (GER), sportnewsafrica + Sky (FRA), eredivisieprogramma + dongqiudi (NED), programmefoot (POR), teleamazonas/El Mercurio (ECU), publimetro.co (COL, final ida), TUDN/UnoTV (MEX, final vuelta en el Akron).
 ('06:15','NED','PSV','Telstar'),
 ('06:30','ITA','Lazio','Roma'),
 ('08:00','ESP','Atlético de Madrid','Valencia'),
 ('08:30','NED','Willem II','ADO Den Haag'),
 ('08:30','NED','Groningen','Feyenoord'),
 ('09:00','ENG','Arsenal','Bournemouth'),
 ('09:00','ENG','Brighton','Everton'),
 ('09:00','ENG','Sunderland','Nottingham Forest'),
 ('09:00','ITA','Inter','Torino'),
 ('09:00','FRA','Lorient','Lille'),
 ('09:30','GER','Mainz','Freiburg'),
 ('10:15','ESP','Deportivo La Coruña','Athletic Club'),
 ('10:45','NED','AZ','NEC'),
 ('11:15','FRA','Rennes','Monaco'),
 ('11:30','ENG','Coventry City','Aston Villa'),
 ('11:30','GER','Hoffenheim','Bayern Munich'),
 ('12:00','ITA','Parma','Fiorentina'),
 ('12:30','ESP','Real Sociedad','Getafe'),
 ('13:30','GER','Werder Bremen','Bayer Leverkusen'),
 ('14:00','ENG','Crystal Palace','Manchester United'),
 ('14:00','NED','Ajax','Cambuur'),
 ('14:00','ECU','Independiente del Valle','Barcelona SC'),
 ('14:45','ITA','Napoli','AC Milan'),
 ('14:45','FRA','Lyon','Marseille'),
 ('15:00','ESP','Real Madrid','Osasuna'),
 ('15:30','POR','FC Porto','Estrela Amadora'),
 ('16:30','ECU','Universidad Católica','LDU Quito'),
 ('16:30','ECU','Macará','Aucas'),
 ('18:30','COL','Santa Fe','Bucaramanga'),
 ('21:07','MEX','Guadalajara','Cruz Azul'),
]
out=[]
for h,lg,a,b in P:
    d=L.get(lg)
    if not d or a not in d['casa'] or b not in d['fuera']:
        out.append(dict(hora=h,liga=lg,local=a,visita=b,sin=True)); continue
    ca,fu=d['casa'][a],d['fuera'][b]
    r=pronostico(d['HG'],d['AG'],Equipo(*ca),Equipo(*fu))
    out.append(dict(hora=h,liga=lg,local=a,visita=b,casa=ca,fuera=fu,HG=round(d['HG'],2),AG=round(d['AG'],2),**r))
    print(f"{h} {lg} {a} {ca} – {b} {fu}: O1.5 {r['over15']} O2.5 {r['over25']} {r['marcador']} xG {r['goles_esperados']} {r['categoria']}")
json.dump(out,open('pron.json','w'),ensure_ascii=False,indent=1)
