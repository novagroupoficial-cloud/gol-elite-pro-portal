import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — viernes 18-dic-2026 (rutina diaria). SportyTrader no accesible desde la rutina. Calendario: sport-flash (calendario del 18-dic, CET), Squawka (hora polaca), footballwebpages (hora UK) y mlssoccer.com (MLS Cup 9:00 p.m. ET en BC Place). Hora ECU = CET - 6 = UK - 5 = ET.
 ('12:30','ITA','Frosinone','Lazio'),
 ('14:30','GER','Bayern Munich','Werder Bremen'),
 ('14:45','ITA','Lecce','Inter'),
 ('21:00','USA','Vancouver Whitecaps','New England Revolution'),  # final MLS Cup 2026 en BC Place (Vancouver local, mejor sembrado)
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
