import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — lunes 21-dic-2026 (rutina diaria). SportyTrader no accesible desde la rutina. Calendario: sport-flash.com (calendario 2026-12-21: mx UTC-6, es UTC+1, pt UTC+0) + footballwebpages.co.uk (Liga Portugal, diciembre) + depor.com. Resto de ligas sin partidos hoy (Serie A, Bundesliga, Eredivisie y Ligue 1 en parón o sin fecha; ligas de América terminadas).
# SIN PRONÓSTICO: Liga Portugal Famalicão–FC Porto (15:45 ECU): en la base Famalicão lleva 13 PJ tras la J14 (falta un partido por verificar).
 ('13:45','POR','Rio Ave','Benfica'),
 ('15:00','ENG','Chelsea','Aston Villa'),
 ('15:00','ESP','Athletic Club','Real Betis'),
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
