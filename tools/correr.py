import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — domingo 27-dic-2026 (rutina diaria 05:2x ECU). Premier League J17 (3 partidos restantes) + Liga Portugal J16 (Santa Clara–Estrela). Calendario: El Espectador (25-dic, hora colombiana UTC-5) + RPP y Libero (26-dic, hora Perú UTC-5) + sport-flash (hora Portugal UTC+0) + footballwebpages. SportyTrader pronósticos no accesible desde la rutina. ECU = UTC-5.
 ('09:00','ENG','Coventry City','Chelsea'),
 ('10:30','POR','Santa Clara','Estrela Amadora'),
 ('11:30','ENG','Manchester United','Nottingham Forest'),
 ('14:00','ENG','Crystal Palace','Arsenal'),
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
