import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — domingo 20-dic-2026 (rutina diaria). SportyTrader no accesible desde la rutina. Calendario: sport-flash.com (páginas por liga del 2026-12-20, temporada 2026-2027) + footballwebpages.co.uk (Bundesliga, Eredivisie, Liga Portugal, hora UK = ECU+5) + futboltotal (LaLiga J17), Sisal (Serie A J16), Sports Mole (Arsenal–Man Utd). Ligue 1 en parón; ligas de América terminadas.
# SIN PRONÓSTICO: Liga Portugal Nacional–Moreirense y Santa Clara–Vitória de Guimarães (en la base Nacional, Moreirense y Guimarães llevan 13 PJ tras la J14: falta un partido por verificar). Feyenoord–Twente se evalúa aparte (Twente 15 PJ en la base).
 ('06:15','NED','NEC','ADO Den Haag'),
 ('06:30','ITA','Fiorentina','Bologna'),
 ('08:00','ESP','Rayo Vallecano','Málaga'),
 ('08:30','NED','Cambuur','Groningen'),
 ('09:00','ENG','Nottingham Forest','Everton'),
 ('09:00','ENG','Brighton','Ipswich Town'),
 ('09:00','ENG','Sunderland','Crystal Palace'),
 ('09:00','ITA','Venezia','Monza'),
 ('09:00','ITA','Torino','Cagliari'),
 ('09:30','GER','Freiburg','VfB Stuttgart'),
 ('10:15','ESP','Celta de Vigo','Atlético de Madrid'),
 ('10:45','NED','Go Ahead Eagles','Ajax'),
 ('11:30','ENG','Arsenal','Manchester United'),
 ('11:30','GER','Union Berlin','Hoffenheim'),
 ('12:00','ITA','Genoa','Udinese'),
 ('12:30','ESP','Alavés','Elche'),
 ('12:30','ESP','Getafe','Levante'),
 ('13:00','POR','Estrela Amadora','Maritimo'),
 ('13:30','GER','Schalke 04','Borussia Monchengladbach'),
 ('14:00','NED','PSV','PEC Zwolle'),
 ('14:45','ITA','Atalanta','Napoli'),
 ('15:00','ESP','Deportivo La Coruña','Real Madrid'),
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
