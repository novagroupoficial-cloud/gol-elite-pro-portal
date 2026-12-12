import json,sys
from nova_gol_4 import Equipo, pronostico
from datos import L
P=[ # hora (Ecuador), liga, local, visita — sábado 12-dic-2026 (rutina diaria 05:2x ECU). SportyTrader no accesible desde la rutina (permiso no respondido). Calendario: Sky Sports (ENG), lagrada.org/infobae (ESP), hessenschau (GER), fantacalcio (ITA), ligue1.com programación TV J13-J18 (FRA), sportschau/footballwebpages (NED/POR), teleamazonas (ECU), mlssoccer.com (USA). ARG final River-Rosario Central: sede neutral (La Plata) → sin pronóstico (el modelo exige local en casa).
 ('08:00','ESP','Levante','Alavés'),
 ('09:00','ITA','Cagliari','Venezia'),
 ('09:30','GER','FC Koln','RB Leipzig'),
 ('09:30','GER','Borussia Dortmund','Augsburg'),
 ('09:30','GER','Paderborn','Elversberg'),
 ('09:30','GER','VfB Stuttgart','Union Berlin'),
 ('10:00','ENG','Fulham','Brentford'),
 ('10:00','ENG','Ipswich Town','Newcastle'),
 ('10:00','ENG','Liverpool','Leeds United'),
 ('10:15','ESP','Villarreal','Rayo Vallecano'),
 ('10:30','NED','FC Utrecht','Fortuna Sittard'),
 ('10:30','POR','Estoril','Santa Clara'),
 ('11:15','FRA','Paris Saint-Germain','Paris FC'),
 ('12:00','ITA','Lecce','Sassuolo'),
 ('12:30','ENG','Manchester City','Chelsea'),
 ('12:30','GER','Borussia Monchengladbach','Eintracht Frankfurt'),
 ('12:30','ESP','Málaga','Barcelona'),
 ('12:45','NED','Heerenveen','Go Ahead Eagles'),
 ('13:00','POR','Maritimo','Rio Ave'),
 ('14:45','ITA','Como','Bologna'),
 ('14:45','FRA','Nice','Lens'),
 ('14:45','FRA','Angers','Strasbourg'),
 ('14:45','FRA','Brest','Troyes'),
 ('14:45','FRA','Le Havre','Le Mans'),
 ('15:00','NED','PEC Zwolle','Excelsior'),
 ('15:00','ESP','Real Betis','Racing de Santander'),
 ('15:30','POR','Gil Vicente','Sporting CP'),
 ('16:30','ECU','Orense','Manta'),
 ('16:30','ECU','Delfín','Técnico Universitario'),
 ('18:30','USA','New England Revolution','Charlotte FC'),
 ('21:00','USA','Vancouver Whitecaps','St Louis City'),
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
