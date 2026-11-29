import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — domingo 29-nov-2026 (rutina diaria 05:2x ECU). Calendario: sport-flash.com (por liga) cruzado con depor.com/resultados/2026-11-29 + laliga.com + Infobae (ARG) + Cooperativa (CHI); SportyTrader no accesible desde la rutina
 ('06:15','NED','ADO Den Haag','FC Utrecht'),
 ('06:30','ITA','Udinese','Fiorentina'),
 ('07:00','ENG','Everton','Liverpool'),
 ('08:00','ESP','Valencia','Osasuna'),
 ('08:30','NED','Feyenoord','Ajax'),
 ('08:30','NED','Fortuna Sittard','Heerenveen'),
 ('09:00','ITA','Sassuolo','Napoli'),
 ('09:00','FRA','Auxerre','Marseille'),
 ('09:05','ENG','Brighton','Newcastle'),
 ('09:05','ENG','Fulham','Bournemouth'),
 ('09:05','ENG','Crystal Palace','Hull City'),
 ('09:05','ENG','Sunderland','Tottenham'),
 ('09:30','GER','Freiburg','RB Leipzig'),
 ('10:15','ESP','Deportivo La Coruña','Barcelona'),
 ('10:45','NED','PEC Zwolle','AZ'),
 ('11:15','FRA','Toulouse','Rennes'),
 ('11:30','ENG','Arsenal','Manchester City'),
 ('11:30','GER','Hoffenheim','Augsburg'),
 ('12:00','ITA','Roma','Monza'),
 ('12:30','ESP','Celta de Vigo','Villarreal'),
 ('13:00','POR','Gil Vicente','Estoril'),
 ('13:30','GER','Borussia Dortmund','Bayer Leverkusen'),
 ('14:00','NED','NEC','Twente'),
 ('14:00','BRA','Coritiba','Flamengo'),
 ('14:00','BRA','Vitória','Santos'),
 ('14:45','ITA','Como','Juventus'),
 ('14:45','FRA','Lyon','Monaco'),
 ('15:00','ESP','Real Sociedad','Sevilla'),
 ('15:00','ARG','Rosario Central','Barracas Central'),
 ('15:00','PER','Sport Huancayo','Universitario'),
 ('15:30','POR','FC Porto','Sporting CP'),
 ('16:00','CHI','U. Catolica','Huachipato'),
 ('16:00','CHI','Concepcion','U. de Chile'),
 ('16:30','BRA','Corinthians','Grêmio'),
 ('16:30','BRA','Mirassol','Athletico-PR'),
 ('16:30','BRA','Internacional','Bragantino'),
 ('17:30','BRA','Atletico MG','Vasco da Gama'),
 ('18:30','ARG','Boca Juniors','Gimnasia LP'),
 ('18:30','CHI','Union La Calera','U. Concepcion'),
 ('18:30','CHI','Everton','OHiggins'),
 ('18:30','CHI','Audax Italiano','Palestino'),
 ('18:30','CHI','Nublense','Cobresal'),
 ('18:30','COL','Independiente Medellín','Once Caldas'),
 ('20:07','MEX','Guadalajara','Pachuca'),
 ('22:00','MEX','Cruz Azul','León'),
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
