import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — miércoles 16-dic-2026 (rutina diaria 05:2x ECU). Único partido de liga de las ligas que sigue el portal: final de vuelta de la Liga BetPlay 2026-II (ida: Santa Fe 0-2 Bucaramanga). Hora 19:30 Colombia = 19:30 ECU (Publimetro, Minuto60, Claro Sports, Líbero, Olé/Noticias de Bariloche 21:30 ARG). SportyTrader no accesible desde la rutina. Resto del día: copas (Copa del Rey, Coppa Italia, Carabao Cup, Taça de Portugal, KNVB Beker, Intercontinental) y Bolivia (Mineros–ABB, sin tablas verificadas).
 ('19:30','COL','Bucaramanga','Santa Fe'),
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
