import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador, UTC-5), liga, local, visita — sábado 2-ene-2027 (rutina 05:xx ECU). Calendario: footballwebpages (PL y Primeira Liga, hora UK=Portugal), ligue1.com art. 6216 (J15, hora de París), selectra.net + calciomercato (Serie A J17, hora italiana), futboltotal + vozpopuli (LaLiga J18, hora de España). UK/POR −5 h, CET −6 h. SportyTrader no accesible desde la rutina.
 ("06:30","ITA","Cagliari","Genoa"),
 ("07:30","ENG","Brighton","Manchester United"),
 ("08:00","ESP","Rayo Vallecano","Atlético de Madrid"),
 ("09:00","ITA","Torino","Venezia"),
 ("09:00","ITA","Fiorentina","Lazio"),
 ("10:00","ENG","Arsenal","Ipswich Town"),
 ("10:00","ENG","Brentford","Crystal Palace"),
 ("10:00","ENG","Liverpool","Coventry City"),
 ("10:00","ENG","Nottingham Forest","Fulham"),
 ("10:00","ENG","Sunderland","Hull City"),
 ("10:15","ESP","Levante","Valencia"),
 ("11:00","FRA","Brest","Marseille"),
 ("12:00","ITA","Roma","Frosinone"),
 ("12:30","ENG","Bournemouth","Aston Villa"),
 ("12:30","ESP","Real Sociedad","Osasuna"),
 ("14:45","ITA","Monza","AC Milan"),
 ("15:00","ESP","Espanyol","Barcelona"),
 ("15:00","FRA","Monaco","Nice"),
 ("15:00","FRA","Troyes","Rennes"),
 ("15:00","FRA","Toulouse","Angers"),
 ("15:00","FRA","Lorient","Auxerre"),
 ("15:30","POR","Sporting CP","Santa Clara"),
]
out=[]
for h,lg,a,b in P:
    d=L.get(lg)
    if not d or a not in d['casa'] or b not in d['fuera']:
        print('SIN',h,lg,a,b); out.append(dict(hora=h,liga=lg,local=a,visita=b,sin=True)); continue
    ca,fu=d['casa'][a],d['fuera'][b]
    r=pronostico(d['HG'],d['AG'],Equipo(*ca),Equipo(*fu))
    out.append(dict(hora=h,liga=lg,local=a,visita=b,casa=ca,fuera=fu,HG=round(d['HG'],2),AG=round(d['AG'],2),**r))
    print(f"{h} {lg} {a} {ca} – {b} {fu}: O1.5 {r['over15']} O2.5 {r['over25']} {r['marcador']} xG {r['goles_esperados']} {r['categoria']}")
json.dump(out,open('pron.json','w'),ensure_ascii=False,indent=1)
