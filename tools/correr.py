import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — martes 8-dic-2026 (rutina diaria 05:2x ECU). Calendario: noticiasrcn.com + clarosports.com (COL, fecha 6 cuadrangulares grupo B: 8:15 p. m. COL = ECU según semana.com, infobae y bogota.gov.co; la hora original 5:15 p. m. fue movida por Dimayor), caretas.pe (PER, final de ida, 6:00 p. m. PER = ECU). SportyTrader no accesible desde la rutina. Champions League: sin pronóstico (copas).
 ('18:00','PER','Universitario','Alianza Lima'),
 ('20:15','COL','América de Cali','Bucaramanga'),
 ('20:15','COL','Millonarios','Deportivo Cali'),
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
