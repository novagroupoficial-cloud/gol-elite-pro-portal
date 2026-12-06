import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — domingo 6-dic-2026 (rutina diaria 05:2x ECU). Calendario: sport-flash (ES/IT/NL/PT/MX/AR), bundesliga.com, ligue1.com, mlssoccer.com, Sky Italia, Teleamazonas (ECU), RedGol/alairelibre (CHI), Canal26 (ARG), Noticias RCN (COL), Claro Sports (MEX). SportyTrader no accesible desde la rutina.
 ('06:15','NED','Heerenveen','Cambuur'),
 ('06:30','ITA','Genoa','Torino'),
 ('08:00','ESP','Osasuna','Elche'),
 ('08:30','GER','Schalke 04','Borussia Dortmund'),
 ('08:30','NED','Ajax','FC Utrecht'),
 ('08:30','NED','Go Ahead Eagles','Twente'),
 ('09:00','ENG','Everton','Fulham'),
 ('09:00','ENG','Newcastle','Sunderland'),
 ('09:00','ITA','Lazio','Atalanta'),
 ('09:00','FRA','Troyes','Lyon'),
 ('10:15','ESP','Athletic Club','Real Madrid'),
 ('10:30','GER','Elversberg','VfB Stuttgart'),
 ('10:30','POR','Estrela Amadora','Gil Vicente'),
 ('10:30','POR','Rio Ave','Casa Pia'),
 ('10:45','NED','ADO Den Haag','Excelsior'),
 ('11:15','FRA','Rennes','Brest'),
 ('11:30','ENG','Tottenham','Arsenal'),
 ('12:00','ITA','Juventus','Udinese'),
 ('12:00','USA','Charlotte FC','FC Cincinnati'),
 ('12:30','ESP','Getafe','Valencia'),
 ('13:00','POR','Estoril','Guimaraes'),
 ('14:00','ECU','Deportivo Cuenca','Delfín'),
 ('14:00','ECU','Técnico Universitario','Orense'),
 ('14:45','ITA','AC Milan','Parma'),
 ('14:45','FRA','Marseille','Nice'),
 ('15:00','ESP','Atlético de Madrid','Real Betis'),
 ('15:30','USA','FC Dallas','St Louis City'),
 ('15:30','POR','Famalicao','Academico Viseu'),
 ('16:00','CHI','U. de Chile','Union La Calera'),
 ('16:00','CHI','Cobresal','Colo-Colo'),
 ('16:00','CHI','OHiggins','Coquimbo Unido'),
 ('16:00','CHI','U. Concepcion','U. Catolica'),
 ('16:30','ECU','Barcelona SC','Macará'),
 ('17:00','ARG','River Plate','Independiente'),
 ('18:30','COL','Once Caldas','Santa Fe'),
 ('18:30','COL','Independiente Medellín','Atlético Nacional'),
 ('18:30','USA','Vancouver Whitecaps','San Jose Earthquakes'),
 ('20:00','ARG','Rosario Central','Boca Juniors'),
 ('21:07','MEX','Guadalajara','Monterrey'),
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
