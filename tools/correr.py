import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — martes 22-dic-2026 (rutina diaria). Calendario: scoutingstats.ai/es/fixtures/2026-12-22 + Sports Mole y futbol24 (18:45 y 20:45 hora de Lisboa, UTC+0) + SportyTrader (Braga–Viseu 22/12 13:45). Premier League, LaLiga, Serie A, Bundesliga, Ligue 1 y Eredivisie sin partidos de liga hoy; ligas de América terminadas.
# Verificación con la tabla de futbol24 (J15): Braga 14 PJ 19-17, Viseu 14 PJ 18-19, Sporting 14 PJ 31-15, Estoril 13 PJ 8-23 = base.
 ('13:45','POR','Sporting Braga','Academico Viseu'),
 ('15:45','POR','Sporting CP','Estoril'),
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
