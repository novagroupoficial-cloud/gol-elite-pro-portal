import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — sábado 5-dic-2026 (rutina diaria 05:2x ECU). Calendario: bundesliga.com, laliga.com, 101greatgoals + sport-flash (ENG), voetbalkrant (NED), foot01/fantacalcio/gidstats (FRA/ITA), flashscore.pt (POR), ESPN/RedGol (CHI), Infobae/ESPN (COL), ESPN/Primicias (ECU), TUDN (MEX), mlssoccer.com (USA). SportyTrader no accesible desde la rutina. Brasileirão terminado (2-dic); ARG y PER sin partidos hoy.
 ('07:30','ENG','Chelsea','Liverpool'),
 ('08:00','ESP','Racing de Santander','Deportivo La Coruña'),
 ('09:00','ITA','Monza','Como'),
 ('09:30','GER','Augsburg','FC Koln'),
 ('09:30','GER','Bayer Leverkusen','Borussia Monchengladbach'),
 ('09:30','GER','Freiburg','Hoffenheim'),
 ('09:30','GER','RB Leipzig','Mainz'),
 ('09:30','GER','Union Berlin','Hamburger SV'),
 ('10:00','ENG','Aston Villa','Crystal Palace'),
 ('10:00','ENG','Bournemouth','Hull City'),
 ('10:00','ENG','Leeds United','Ipswich Town'),
 ('10:00','ENG','Manchester United','Coventry City'),
 ('10:15','ESP','Rayo Vallecano','Levante'),
 ('10:30','NED','Willem II','Feyenoord'),
 ('10:30','POR','Nacional','Benfica'),
 ('11:15','FRA','Lille','Auxerre'),
 ('12:00','ITA','Frosinone','Inter'),
 ('12:30','ENG','Nottingham Forest','Brighton'),
 ('12:30','ESP','Villarreal','Real Sociedad'),
 ('12:30','GER','Eintracht Frankfurt','Werder Bremen'),
 ('12:45','NED','Sparta Rotterdam','NEC'),
 ('13:00','POR','Santa Clara','FC Porto'),
 ('14:00','ECU','Manta','Mushuc Runa'),
 ('14:00','NED','AZ','PSV'),
 ('14:45','FRA','Lens','Le Havre'),
 ('14:45','FRA','Monaco','Angers'),
 ('14:45','FRA','Paris FC','Le Mans'),
 ('14:45','FRA','Strasbourg','Lorient'),
 ('14:45','ITA','Napoli','Lecce'),
 ('15:00','ENG','Brentford','Manchester City'),
 ('15:00','ESP','Barcelona','Celta de Vigo'),
 ('15:00','NED','Fortuna Sittard','PEC Zwolle'),
 ('15:30','POR','Sporting Braga','Arouca'),
 ('16:00','CHI','D. Limache','Concepcion'),
 ('16:00','CHI','Huachipato','Nublense'),
 ('16:00','CHI','La Serena','Audax Italiano'),
 ('16:00','CHI','Palestino','Everton'),
 ('16:30','ECU','Aucas','Universidad Católica'),
 ('16:30','ECU','LDU Quito','Independiente del Valle'),
 ('19:00','COL','Bucaramanga','Millonarios'),
 ('19:00','COL','Deportivo Cali','América de Cali'),
 ('19:30','USA','New England Revolution','Columbus Crew'),
 ('22:00','MEX','Cruz Azul','Toluca'),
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
