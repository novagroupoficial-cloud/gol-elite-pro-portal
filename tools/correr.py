import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — sábado 19-dic-2026 (rutina diaria). SportyTrader no accesible desde la rutina. Calendario: libero.pe y rpp.pe (hora Perú = Ecuador, coinciden), sport-flash.com (calendario 19-dic, CET) y footballwebpages.co.uk (hora UK) para Eredivisie y Liga Portugal. Hora ECU = CET - 6 = UK - 5. Liga Portugal (Alverca–Gil Vicente 13:00 y Arouca–Casa Pia 15:30) SIN PRONÓSTICO: en la base Alverca y Casa Pia llevan 13 PJ y Sports Mole da 14 (falta un partido por verificar).
 ('07:30','ENG','Brentford','Newcastle'),
 ('08:00','ESP','Sevilla','Racing de Santander'),
 ('09:00','ITA','Sassuolo','Parma'),
 ('09:30','GER','Augsburg','Paderborn'),
 ('09:30','GER','Bayer Leverkusen','Eintracht Frankfurt'),
 ('09:30','GER','Elversberg','Hamburger SV'),
 ('09:30','GER','Mainz','FC Koln'),
 ('10:00','ENG','Bournemouth','Coventry City'),
 ('10:00','ENG','Leeds United','Fulham'),
 ('10:00','ENG','Manchester City','Hull City'),
 ('10:15','ESP','Valencia','Espanyol'),
 ('10:30','NED','Excelsior','AZ'),
 ('12:00','ITA','AC Milan','Como'),
 ('12:30','ENG','Liverpool','Tottenham'),
 ('12:30','ESP','Osasuna','Villarreal'),
 ('12:30','GER','RB Leipzig','Borussia Dortmund'),
 ('12:45','NED','Fortuna Sittard','Sparta Rotterdam'),
 ('14:45','ITA','Roma','Juventus'),
 ('15:00','ESP','Barcelona','Real Sociedad'),
 ('15:00','NED','FC Utrecht','Heerenveen'),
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
