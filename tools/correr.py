import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — sábado 26-dic-2026, Boxing Day (rutina diaria 05:2x ECU). Premier League jornada 17 (7 partidos). Calendario: 101greatgoals (25-dic-2026, horas GMT) + SI (calendario navideño 2026-27) + SportyTrader actualidad (22-dic-2026: 7 partidos de la J17 el 26). SportyTrader pronósticos no accesible desde la rutina. ECU = GMT-5.
 ('07:30','ENG','Aston Villa','Leeds United'),
 ('10:00','ENG','Everton','Sunderland'),
 ('10:00','ENG','Fulham','Brighton'),
 ('10:00','ENG','Ipswich Town','Brentford'),
 ('10:00','ENG','Tottenham','Bournemouth'),
 ('12:30','ENG','Hull City','Liverpool'),
 ('15:00','ENG','Newcastle','Manchester City'),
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
