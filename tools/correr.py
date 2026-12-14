import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — lunes 14-dic-2026 (rutina diaria 05:2x ECU). SportyTrader no accesible desde la rutina (permiso no respondido). Calendario: sport-flash (ediciones IT/US/UK/MX/FR/BR) + juventus.com y calciodangolo (ITA), kickoff.co.uk (ENG), laliga.com (ESP), sportschau + flashscore.pt (POR). Sin partidos el lunes: GER, FRA, NED, BRA (terminada), MEX, USA, ECU, ARG, COL, PER, CHI.
 ('12:30','ITA','Atalanta','Genoa'),
 ('14:45','ITA','Juventus','Monza'),
 ('15:00','ENG','Hull City','Tottenham'),
 ('15:00','ESP','Espanyol','Celta de Vigo'),
 ('15:15','POR','Benfica','Sporting Braga'),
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
