import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — lunes 30-nov-2026 (rutina diaria 05:2x ECU). Calendario: fantacalcio.it + sport-flash.com + laliga.com + gidstats + depor.com/resultados/2026-11-30; ECU: elmercurio.com.ec (fecha 8 hexagonal descenso). SportyTrader no accesible desde la rutina
 ('12:30','ITA','Lecce','Atalanta'),
 ('14:45','ITA','Cagliari','AC Milan'),
 ('15:00','ESP','Espanyol','Getafe'),
 ('15:15','POR','Benfica','Famalicao'),
 ('15:15','POR','Casa Pia','Sporting Braga'),
 ('15:30','ECU','Mushuc Runa','Técnico Universitario'),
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
