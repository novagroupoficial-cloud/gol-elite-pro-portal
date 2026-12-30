import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — miércoles 30-dic-2026 (rutina diaria 05:2x ECU). Premier League J18 (7 partidos del miércoles) + Liga Portugal J16 (Estoril–Alverca, sin pronóstico: Alverca fuera incompleto en la base). Calendario: footballwebpages premier-league/20261230 + Betfred fixtures 30-12-2026 + SI (horas GMT, UK = UTC+0 → ECU −5 h) + web oficial del Newcastle (19:30). SportyTrader no accesible desde la rutina. ECU = UTC-5.
 ('14:30','ENG','Coventry City','Brentford'),
 ('14:30','ENG','Crystal Palace','Bournemouth'),
 ('14:30','ENG','Fulham','Arsenal'),
 ('14:30','ENG','Manchester United','Sunderland'),
 ('14:30','ENG','Newcastle','Nottingham Forest'),
 ('15:15','ENG','Aston Villa','Liverpool'),
 ('15:15','ENG','Ipswich Town','Chelsea'),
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
