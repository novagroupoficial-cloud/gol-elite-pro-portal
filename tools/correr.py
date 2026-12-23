import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — miércoles 23-dic-2026 (rutina diaria 05:2x ECU). SIN PARTIDOS DE LIGA hoy en las ligas que sigue el portal (ver data/2026-12-23/sin-pronosticos.json). SportyTrader no accesible desde la rutina. Calendario revisado: footballwebpages.co.uk/20261223 y sport-news.co.uk (solo ligas escocesas y Essex Senior League), OddAlerts (Escocia y Liga Portugal 2: Portimonense–Lusitânia Lourosa) y canchallena (Super League de Grecia: Olympiacos–AEK). Liga Portugal cerró la J15 el martes 22; Premier vuelve el fin de semana del 26-27.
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
