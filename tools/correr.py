import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — martes 29-dic-2026 (rutina diaria 05:2x ECU). Premier League J18 (3 partidos del martes) + Liga Portugal J16 (Benfica–Sporting). Calendario: footballwebpages 20261229 + SI (horas GMT, UK = UTC+0 → ECU −5 h) + futboltotal 2026-12-29 + T13; Liga Portugal: dnoticias/Lusa 26-dic (hora de Portugal UTC+0). SportyTrader no accesible desde la rutina. ECU = UTC-5.
 ('14:30','ENG','Hull City','Leeds United'),
 ('14:30','ENG','Tottenham','Brighton'),
 ('15:15','ENG','Everton','Manchester City'),
 ('15:45','POR','Benfica','Sporting CP'),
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
