import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — martes 1-dic-2026 (rutina diaria 05:2x ECU). Calendario: futboltotal.futbol/2026-12-01 + libero.pe (hora Perú = ECU) + diarioneuquino.com.ar. SportyTrader no accesible desde la rutina. Copas (DFB-Pokal, Copa del Rey, Coppa Italia, Copa del Rey saudí) y Mundial Sub-17: sin pronóstico (KAIZEN "modo copas" abierto)
 ('15:00','ENG','Coventry City','Ipswich Town'),
 ('18:20','COL','Bucaramanga','Deportivo Cali'),
 ('20:30','COL','América de Cali','Millonarios'),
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
