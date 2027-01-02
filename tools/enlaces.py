# titular (en español), medio, url — lunes 12-oct-2026
LINK={
 'Levante|Sevilla':("Levante-Sevilla: previa y alineaciones probables de la jornada 8","Comuniate","https://www.comuniate.com/noticias/38270/levante-sevilla-previa-alineaciones-probables-y-consejos-fantasy-jornada-8-de-laliga"),
 'Chapecoense|Athletico-PR':("Chapecoense vs Athletico-PR: estadísticas y clasificación de la fecha 30","Valor Final","https://valorfinal.com.br/brasileirao/2026/jogos/chapecoense-x-athletico-pr"),
 'Coventry|Newcastle':("Coventry vs Newcastle: previa de la fecha 6 de la Premier League","VAVEL","https://www.vavel.com/en/football/2026/10/09/premier-league/1274500-newcastle-vs-coventry-preview.html"),
 'Coritiba|Botafogo':("Brasileirão: Athletico y Cruzeiro miran el G-4 en el cierre de la fecha","Futebol Interior","https://www.futebolinterior.com.br/brasileirao-2026-jogos-30a-rodada-segunda-feira/"),
 'Lanus|Velez Sarsfield':("Lanús vs Vélez: previa, horario y cómo llegan a la fecha 12 del Clausura","Todo Jujuy","https://www.todojujuy.com/lanus-vs-velez-previa-horario-y-como-llegan-la-fecha-12-del-clausura-n297238"),
 'Bragantino|Cruzeiro':("Bragantino vs Cruzeiro: estadísticas y clasificación de la fecha 30","Valor Final","https://valorfinal.com.br/brasileirao/2026/jogos/bragantino-x-cruzeiro"),
 'Gimnasia Mendoza|Newells Old Boys':("Gimnasia (Mendoza) vs Newell's: previa, horario y cómo llegan","Todo Jujuy","https://www.todojujuy.com/gimnasia-mendoza-vs-newells-previa-horario-y-como-llegan-la-fecha-12-del-clausura-n297239"),
}
PRED=['Levante|Sevilla','Chapecoense|Athletico-PR','Coventry|Newcastle','Coritiba|Botafogo']
DEST=['Lanus|Velez Sarsfield','Bragantino|Cruzeiro','Gimnasia Mendoza|Newells Old Boys']
COL={'Levante':'#1f2f6b','Sevilla':'#f4f4f4','Coventry':'#6cc3ee','Newcastle':'#1a1f3a','Coritiba':'#0b5d34','Botafogo':'#161616',
 'Chapecoense':'#0e7a3c','Athletico-PR':'#c8102e','Bragantino':'#e8e8e8','Cruzeiro':'#1d3f8f','Lanus':'#8a1538','Velez Sarsfield':'#1d4fa0',
 'Gimnasia Mendoza':'#141414','Newells Old Boys':'#d0102e',
 # anteriores (se conservan)
 'Crystal Palace':'#1b458f','Nottm Forest':'#c8102e','Atletico MG':'#161616','Santos':'#f2f2f2','Sassuolo':'#00a752','AC Milan':'#c8102e',
 'A. San Luis':'#c8102e','Santos Laguna':'#00704a','Lazio':'#87cfee','Monza':'#e30613','Pachuca':'#1c3e72','Necaxa':'#d6001c',
 'Universidad Católica':'#1d3f8f','Macará':'#6cc4ec','Nice':'#b0101f','Strasbourg':'#0a8fd6','Pumas UNAM':'#0b2a52','Cruz Azul':'#1d5fb8',
 'Racing':'#00843d','Valencia':'#f4f4f4','Liverpool':'#c8102e','Manchester City':'#6cabdd','LDU Quito':'#f6f6f6','Barcelona SC':'#f7c600',
 'Palmeiras':'#006437','Corinthians':'#141414','Flamengo':'#c3281e','Fluminense':'#7a1230'}

# Atalanta–Venezia (agregado 06:25 ECU con las capturas del equipo)
LINK['Atalanta|Venezia']=("Atalanta-Venezia: ficha y probables alineaciones de la 6.ª jornada","Fantacalcio","https://www.fantacalcio.it/serie-a/calendario/6/2026-27/atalanta-venezia/18005")
DEST.insert(0,'Atalanta|Venezia')
COL.update({'Atalanta':'#1e3c8c','Venezia':'#111111'})

# Aciertos de ayer (domingo 11): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("Atlético MG vs Santos","2-1","85,0 %","Partido del día · Boca","https://boca.com.br/esportes/atletico-vence-santos-virada-arena-mrv"),
 ("Crystal Palace vs Nottingham Forest","3-1","90,7 % · GOL ÉLITE","ESPN","https://www.espn.com/soccer/match/_/gameId/401879266/nottingham-forest-crystal-palace"),
 ("Betis vs Osasuna","5-2","77,3 %","Fox Sports","https://www.foxsports.com/soccer/la-liga-betis-vs-osasuna-oct-11-2026-game-boxscore-909022"),
 ("Pachuca vs Necaxa","3-3","83,7 %","Fox Sports México","https://www.foxsports.com.mx/2026/10/11/pachuca-3-3-necaxa-resumen-del-partido-y-goles-de-la-jornada-11-apertura-2026-liga-mx/"),
 ("Pumas vs Cruz Azul","3-3","81,5 %","VAVEL México","https://vavel.com/mx/futbol-mexicano/2026/10/11/1274558-pumas-vs-cruz-azul-en-vivo-liga-mx.html"),
 ("Lazio vs Monza","3-1","84,2 %","t-online","https://www.t-online.de/sport/live-ticker/fussball/serie-a/sdc_fm-57474/lazio-monza-serie-a-im-liveticker.html"),
 ("Real Sociedad vs Deportivo","3-2","74,5 %","Sporza","https://sporza.be/nl/sport/voetbal/real-sociedad-deportivo-la-coruna~3341075/"),
 ("Sassuolo vs Milan","1-1 · marcador exacto","84,9 %","Fútbol Total","https://futboltotal.futbol/partido/sassuolo-vs-ac-milan-serie-a-2026-10-11"),
]

# Cómo llegan (solo datos verificados con su fuente)
LLEGAN={
 'Levante|Sevilla':["Levante en casa: 7 goles a favor y 6 en contra en 2 partidos (6,5 goles por partido en su estadio).",
   "Sevilla fuera: 2 victorias y 1 empate, 5 goles a favor y 2 en contra.",
   "Sevilla viene de perder con el Barcelona en la jornada 7. Levante, sin Hugo Sotelo (esguince de rodilla).",
   "Fuentes: SoccerSTATS y Comuniate."],
 'Chapecoense|Athletico-PR':["Chapecoense es último (20.º, 18 puntos) y recibe 2,23 goles por partido en casa.",
   "Athletico-PR es 4.º con 50 puntos; fuera marca 1,29 y recibe 1,50 por partido.",
   "Athletico-PR viene de 3-3 con Coritiba y 3-3 con Fluminense: partidos abiertos.",
   "Fuente: Valor Final."],
 'Coventry|Newcastle':["Coventry recibió 6 goles en 2 partidos en casa y está en zona de descenso; viene de su primera victoria en liga.",
   "Newcastle solo perdió un partido de liga (4-1 con Leeds) y viene de ganar al Hull City.",
   "Coventry sin Awoniyi (sanción); en Newcastle, Osula y Elanga probablemente fuera.",
   "Fuentes: VAVEL y datos del partido."],
 'Coritiba|Botafogo':["Coritiba es 10.º (38 puntos) y llega con dos derrotas seguidas (0-4 y 0-5).",
   "Botafogo es 13.º (35 puntos), también con dos derrotas seguidas; fuera recibe 1,79 goles por partido.",
   "En casa de Coritiba hay 2,71 goles por partido (19 a favor y 19 en contra en 14).",
   "Fuente: Valor Final."],
}

# ---- Viernes 16-oct-2026 (rutina recuperada por el refresco de las 21:15 ECU; solo Liga MX de las 22:00) ----
LINK={
 'Tijuana|Puebla':("Tijuana recibe a Puebla en la jornada 12 del Apertura 2026","El Congresista","https://elcongresista.mx/tijuana-vs-puebla-jornada-12-apertura-2026"),
 'Atlante|Pumas UNAM':("Atlante vs Pumas: horario, alineaciones y dónde ver el partido de la jornada 12","Claro Sports","https://www.clarosports.com/futbol/liga-mx/atlante-vs-pumas-en-vivo-la-liga-mx-horario-alineaciones-y-donde-ver-el-partido-del-apertura-2026-jornada-12/"),
}
PRED=[]
DEST=['Atlante|Pumas UNAM','Tijuana|Puebla']
COL.update({'Tijuana':'#c8102e','Puebla':'#1d3f8f','Atlante':'#8b1a2b'})
LLEGAN={
 'Atlante|Pumas UNAM':["Atlante en casa: 6 goles a favor y 7 en contra en 5 partidos.",
   "Pumas fuera: 8 goles a favor y 8 en contra en 5 partidos (3,2 goles por partido).",
   "En la tabla general, Pumas es 12.º (17 GF, 19 GC) y Atlante 16.º (12 GF, 17 GC) tras 11 jornadas.",
   "Fuentes: SoccerSTATS y The Stats API."],
 'Tijuana|Puebla':["Tijuana en casa: 10 goles a favor y 6 en contra en 6 partidos.",
   "Puebla fuera: 6 goles a favor y 7 en contra en 6 partidos (2,2 goles por partido).",
   "Tijuana es 8.º y Puebla 9.º en la tabla general.",
   "Fuentes: SoccerSTATS y The Stats API."],
}

# ---- Sábado 17-oct-2026 (rutina diaria, sellado 05:55 ECU) ----
# LINK: una previa real por partido (recolectada hoy). Brasil: 3 partidos sin previa encontrada (límite de búsquedas); enlazan a la tabla de Valor Final y el titular lo dice.
LINK={
"Botafogo|Chapecoense": [
"Botafogo x Chapecoense: probabilidades y análisis (previa estadística, 31ª rodada)",
"Valor Final",
"https://valorfinal.com.br/brasileirao/2026/jogos/botafogo-x-chapecoense.md"
],
"Atletico MG|Coritiba": [
"Brasileirão 2026: Atletico MG y Coritiba en la tabla de local y visitante (sin previa enlazada hoy)",
"Valor Final",
"https://valorfinal.com.br/brasileirao/tabelas-por-recorte"
],
"Athletico-PR|Palmeiras": [
"Brasileirão 2026: Athletico-PR y Palmeiras en la tabla de local y visitante (sin previa enlazada hoy)",
"Valor Final",
"https://valorfinal.com.br/brasileirao/tabelas-por-recorte"
],
"São Paulo|Vasco da Gama": [
"Brasileirão 2026: São Paulo y Vasco da Gama en la tabla de local y visitante (sin previa enlazada hoy)",
"Valor Final",
"https://valorfinal.com.br/brasileirao/tabelas-por-recorte"
],
"Banfield|Argentinos Juniors": [
"Banfield vs Argentinos Juniors: previa, horario y cómo llegan para la fecha 13 del Clausura",
"Todo Jujuy",
"https://www.todojujuy.com/banfield-vs-argentinos-juniors-previa-horario-y-como-llegan-la-fecha-13-del-clausura-n297419"
],
"Platense|Lanus": [
"Platense vs Lanús: previa, horario y cómo llegan para la fecha 13 del Clausura",
"Todo Jujuy",
"https://www.todojujuy.com/platense-vs-lanus-previa-horario-y-como-llegan-la-fecha-13-del-clausura-n297424"
],
"Independiente Rivadavia|Tigre": [
"Independiente Rivadavia (M) vs Tigre: previa, horario y cómo llegan para la fecha 13 del Clausura",
"Todo Jujuy",
"https://www.todojujuy.com/independiente-riv-m-vs-tigre-previa-horario-y-como-llegan-la-fecha-13-del-clausura-n297425"
],
"Velez Sarsfield|Gimnasia Mendoza": [
"Vélez vs Gimnasia (Mendoza): previa, horario y cómo llegan para la fecha 13 del Clausura",
"Todo Jujuy",
"https://www.todojujuy.com/velez-vs-gimnasia-mendoza-previa-horario-y-como-llegan-la-fecha-13-del-clausura-n297430"
],
"Atletico Tucuman|Rosario Central": [
"Atlético Tucumán vs Rosario Central: previa, horario y cómo llegan para la fecha 13 del Clausura",
"Todo Jujuy",
"https://www.todojujuy.com/atletico-tucuman-vs-rosario-central-previa-horario-y-como-llegan-la-fecha-13-del-clausura-n297429"
],
"Everton|Chelsea": [
"Everton vs Chelsea: previa de la jornada 7 de la Premier League",
"Fútbol Total",
"https://futboltotal.futbol/partido/everton-vs-chelsea-premier-league-2026-10-17"
],
"Brentford|Liverpool": [
"Previa: Brentford vs Liverpool – pronóstico, noticias de los equipos y alineaciones",
"Sports Mole",
"https://www.sportsmole.co.uk/football/brentford/preview/brentford-vs-liverpool-prediction-team-news-lineups_606921.html"
],
"Fulham|Hull City": [
"Previa: Fulham vs Hull City – pronóstico, noticias de los equipos y alineaciones",
"Sports Mole",
"https://www.sportsmole.co.uk/football/fulham/preview/fulham-vs-hull-city-prediction-team-news-lineups_606929.html"
],
"Manchester City|Ipswich Town": [
"Maresca busca la séptima victoria seguida con el City recibiendo al Ipswich",
"Manchester City (web oficial)",
"https://www.mancity.com/news/mens/city-v-ipswich-town-match-preview-pl-17-october-63927580"
],
"Newcastle United|Aston Villa": [
"Newcastle United vs Aston Villa: previa de la jornada 7 de la Premier League 2026-27",
"Khel Now",
"https://khelnow.com/football/newcastle-united-vs-aston-villa-preview-premier-league-202610"
],
"Espanyol|Atletico Madrid": [
"Simeone, que confirma las bajas de Koke y Cardoso, elogia a Manolo González antes del Espanyol – Atlético",
"La Grada",
"https://lagrada.org/simeone-rueda-prensa-espanyol-atletico-manolo-gonzalez-koke-cardoso/"
],
"Villarreal|Elche": [
"El Villarreal busca la regularidad en la Liga y el Elche ratificar su mejoría",
"Infobae (EFE)",
"https://www.infobae.com/espana/agencias/2026/10/16/el-villarreal-busca-la-regularidad-en-la-liga-y-el-elche-ratificar-su-mejoria/"
],
"Real Betis|Barcelona": [
"Betis vs Barcelona: previa, predicciones y alineaciones",
"Sports Illustrated Fútbol (si.com/es-us)",
"https://www.si.com/es-us/betis-vs-barcelona-previa-predicciones-y-alineaciones-17-10-2026"
],
"Valencia|Athletic Club": [
"Previa Valencia vs Athletic: objetivo recuperar Mestalla",
"VAVEL España",
"https://www.vavel.com/es/futbol/2026/10/16/valencia-cf/1275578-previa-valencia-vs-athletic-objetivo-recuperar-mestalla.html"
],
"Hamburger SV|VfB Stuttgart": [
"Hamburger SV vs Stuttgart: pronóstico, consejos de apuestas, alineaciones y cuotas | 17 oct 2026",
"Sportsgambler",
"https://www.sportsgambler.com/betting-tips/football/hamburger-sv-vs-stuttgart-prediction-lineups-odds-2026-10-17/"
],
"Werder Bremen|SC Paderborn": [
"Werder Bremen vs SC Paderborn 07: alineación probable",
"Starting11",
"https://starting11.com/fixtures/werder-bremen-vs-sc-paderborn-07-20261017"
],
"Union Berlin|Borussia Dortmund": [
"Union Berlin vs Borussia Dortmund: alineación probable",
"Starting11",
"https://starting11.com/fixtures/union-berlin-vs-borussia-dortmund"
],
"Schalke 04|Mainz 05": [
"Previa: Schalke 04 vs Mainz 05 – pronóstico, noticias del equipo y alineaciones",
"Sports Mole",
"https://www.sportsmole.co.uk/football/schalke-04/preview/schalke-vs-mainz-prediction-team-news-lineups_606979.html"
],
"Elversberg|Augsburg": [
"Previa: Elversberg vs Augsburg – pronóstico, noticias del equipo y alineaciones",
"Sports Mole",
"https://www.sportsmole.co.uk/football/elversberg/preview/elversberg-vs-augsburg-prediction-team-news-lineups_606909.html"
],
"Bayern Munich|RB Leipzig": [
"Bayern München vs RB Leipzig: previa de la jornada 6 · Bundesliga",
"futboltotal.futbol",
"https://futboltotal.futbol/partido/bayern-munchen-vs-rb-leipzig-bundesliga-2026-10-17"
],
"ADO Den Haag|PSV": [
"Previa: ADO Den Haag vs PSV Eindhoven – pronóstico, noticias del equipo y alineaciones",
"Sports Mole",
"https://www.sportsmole.co.uk/football/ado-den-haag/preview/ado-den-haag-vs-psv-prediction-team-news-lineups_606942.html"
],
"Telstar|Feyenoord": [
"Previa: Telstar vs Feyenoord – pronóstico, noticias del equipo y alineaciones",
"Sports Mole",
"https://www.sportsmole.co.uk/football/telstar/preview/telstar-vs-feyenoord-prediction-team-news-lineups_606943.html"
],
"Sparta Rotterdam|Willem II": [
"Previa: Sparta Rotterdam vs Willem II – pronóstico, noticias del equipo y alineaciones",
"Sports Mole",
"https://www.sportsmole.co.uk/football/sparta-rotterdam/preview/sparta-vs-willem-ii-prediction-team-news-lineups_606946.html"
],
"Venezia|Napoli": [
"Venezia-Napoli: probables alineaciones, estadísticas, cuándo y dónde verlo",
"Eurosport Italia",
"https://www.eurosport.it/calcio/serie-a/2026-2027/venezia-napoli-probabili-formazioni-statistiche-quando-e-dove-vederla_sto23346026/story.shtml"
],
"Bologna|Inter": [
"Rumbo al Bologna-Inter: la guía completa del partido",
"Inter.it (web oficial)",
"https://www.inter.it/it/notizie/guida-bologna-inter-serie-a-2026-27"
],
"Roma|Genoa": [
"Probables alineaciones Roma-Genoa | Cuotas: también se lesiona Manu Koné (Serie A, hoy 17 de octubre de 2026)",
"Il Sussidiario",
"https://www.ilsussidiario.net/news/probabili-formazioni-roma-genoa-quote-si-ferma-anche-manu-kone-serie-a-oggi-17-ottobre-2026/3008788/"
],
"Strasbourg|Paris Saint-Germain": [
"L1 (J7): Todo sobre el Strasbourg - PSG",
"Orange Sports",
"https://sports.orange.fr/football/ligue-1/avant-match/l1-j7-tout-savoir-sur-strasbourg-psg-exclu-CNT000002sZeVF.html"
],
"Lille|Brest": [
"Previa: Lille vs Brest - pronóstico, noticias de los equipos, alineaciones",
"Sports Mole",
"https://www.sportsmole.co.uk/football/lille/preview/lille-vs-brest-prediction-team-news-lineups_606902.html"
],
"Troyes|Lens": [
"PREVIA | Troyes vs Lens: noticias de los equipos, alineaciones, pronósticos (Ligue 1 17/10)",
"Playmakerstats vía Yahoo Sports",
"https://sports.yahoo.com/articles/preview-troyes-vs-lens-team-184500580.html"
],
"Santos Laguna|Queretaro": [
"Santos Laguna vs Querétaro: DÓNDE VER en vivo, canal TV, online y horario, Jornada 12 Liga MX 2026",
"Fox Sports México",
"https://www.foxsports.com.mx/2026/10/13/santos-laguna-vs-queretaro-donde-ver-en-vivo-canal-tv-online-y-horario-jornada-12-liga-mx-2026/"
],
"Guadalajara|Tigres UANL": [
"¿Por TV abierta? Chivas vs Tigres: DÓNDE VER en vivo, canal y horario, Jornada 12 Liga MX Apertura 2026",
"Fox Sports México",
"https://www.foxsports.com.mx/2026/10/14/chivas-vs-tigres-donde-ver-en-vivo-canal-tv-online-y-horario-jornada-12-liga-mx-apertura-2026/"
],
"Leon|America": [
"León vs América en vivo la Liga MX: horario, alineaciones y dónde ver el partido del Apertura 2026; jornada 12",
"Claro Sports",
"https://www.clarosports.com/futbol/liga-mx/leon-vs-america-en-vivo-la-liga-mx-horario-alineaciones-y-donde-ver-el-partido-del-apertura-2026-jornada-12/"
],
"Toluca|A. San Luis": [
"Toluca vs Atlético San Luis EN VIVO: Dónde ver en TV, online y hora Jornada 12 Liga MX Apertura 2026",
"Fox Sports México",
"https://www.foxsports.com.mx/2026/10/14/toluca-vs-atletico-san-luis-en-vivo-donde-ver-en-tv-online-y-hora-jornada-12-liga-mx-apertura-2026/"
],
"Cruz Azul|Juarez": [
"Cruz Azul vs FC Juárez: DÓNDE VER en vivo, canal TV, streaming y horario, Jornada 12 Liga MX 2026",
"Fox Sports México",
"https://www.foxsports.com.mx/2026/10/15/cruz-azul-vs-fc-juarez-donde-ver-en-vivo-canal-tv-streaming-y-horario-jornada-12-liga-mx-2026/"
],
"Philadelphia|Charlotte": [
"Philadelphia Union vs Charlotte F.C.: previa de jornada 30 · Major League Soccer",
"Futbol Total",
"https://futboltotal.futbol/partido/philadelphia-union-vs-charlotte-mls-2026-10-17"
],
"Minnesota United|St. Louis City": [
"Minnesota United F.C. vs St. Louis City S.C.: Jornada 30, Major League Soccer 2026",
"Futbol Total",
"https://futboltotal.futbol/partido/minnesota-united-fc-vs-st-louis-city-mls-2026-10-17"
],
"Atlanta United|Inter Miami": [
"Atlanta United F.C. vs Inter Miami C.F.: previa de jornada 30 · Major League Soccer",
"Futbol Total",
"https://futboltotal.futbol/partido/atlanta-united-fc-vs-inter-miami-mls-2026-10-18"
],
"New England|Chicago Fire": [
"New England Revolution vs Chicago Fire F.C.: previa de jornada 30 · Major League Soccer",
"Futbol Total",
"https://futboltotal.futbol/partido/new-england-revolution-vs-chicago-fire-mls-2026-10-18"
],
"New York RB|Toronto": [
"New York Red Bulls vs Toronto F.C.: previa de jornada 30 · Major League Soccer",
"Futbol Total",
"https://futboltotal.futbol/partido/new-york-red-bulls-vs-toronto-fc-mls-2026-10-18"
],
"Orlando City|DC United": [
"Orlando City S.C. vs D.C. United: previa de jornada 30 · Major League Soccer",
"Futbol Total",
"https://futboltotal.futbol/partido/orlando-city-sc-vs-dc-united-mls-2026-10-18"
],
"Houston Dynamo|Dallas": [
"Houston Dynamo vs F.C. Dallas: previa de jornada 30, Major League Soccer 2026",
"Futbol Total",
"https://futboltotal.futbol/partido/houston-dynamo-vs-fc-dallas-mls-2026-10-18"
],
"Sporting KC|Real Salt Lake": [
"Sporting Kansas City vs Real Salt Lake: previa de jornada 30 · Major League Soccer",
"Futbol Total",
"https://futboltotal.futbol/partido/sporting-kansas-city-vs-real-salt-lake-mls-2026-10-18"
],
"Austin|Vancouver": [
"Austin F.C. vs Vancouver Whitecaps F.C.: previa de jornada 30 · Major League Soccer",
"Futbol Total",
"https://futboltotal.futbol/partido/austin-vs-vancouver-whitecaps-mls-2026-10-18"
],
"SJ Earthquakes|Nashville SC": [
"San Jose Earthquakes vs Nashville S.C.: previa de jornada 30 · Major League Soccer",
"Futbol Total",
"https://futboltotal.futbol/partido/san-jose-earthquakes-vs-nashville-sc-mls-2026-10-18"
],
"Seattle|CF Montreal": [
"Seattle Sounders vs C.F. Montreal: previa de jornada 30 · Major League Soccer",
"Futbol Total",
"https://futboltotal.futbol/partido/seattle-sounders-vs-cf-montreal-mls-2026-10-18"
],
"LA Galaxy|San Diego": [
"Los Angeles Galaxy vs San Diego F.C.: previa de jornada 30 · Major League Soccer",
"Futbol Total",
"https://futboltotal.futbol/partido/los-angeles-galaxy-vs-san-diego-mls-2026-10-18"
],
"Portland|Colorado Rapids": [
"Portland Timbers vs Colorado Rapids: previa de jornada 30 · Major League Soccer",
"Futbol Total",
"https://futboltotal.futbol/partido/portland-timbers-vs-colorado-rapids-mls-2026-10-18"
],
"Libertad|Guayaquil City": [
"Libertad y Guayaquil City se encuentran en la fecha 3",
"Anecdotarios",
"https://anecdotarios.com/2026/10/15/libertad-vs-guayaquil-city-previa-horario-y-como-llegan-para-la-fecha-3-del-torneo-ecuatoriano/"
],
"Macará|Independiente del Valle": [
"LigaPro: Independiente del Valle busca consagrarse como campeón ante Macará a falta de siete fechas",
"Primicias",
"https://www.primicias.ec/deportes/ligapro/independiente-del-valle/partido-macara-campeon-135020/"
],
"Aucas|LDU Quito": [
"Liga de Quito y Aucas llegan al Superclásico capitalino separados por dos puntos y con 185 duelos en su historial",
"El Universo",
"https://www.eluniverso.com/deportes/otros-deportes/liga-de-quito-y-aucas-llegan-al-superclasico-capitalino-separados-por-dos-puntos-y-con-185-duelos-en-su-historial-nota/"
],
"Boyacá Chicó|Atlético Nacional": [
"Dónde y cómo ver en vivo y gratis Boyacá Chicó vs. Nacional hoy: TV y streaming online del partido por la Liga BetPlay 2026",
"Yahoo Noticias",
"https://es-us.noticias.yahoo.com/deportes/d%C3%B3nde-vivo-gratis-boyac%C3%A1-chic%C3%B3-080001663.html"
],
"Millonarios|Jaguares de Córdoba": [
"Millonarios vuelve a casa luego de 28 días y hace cuentas para clasificar: el cupo a los cuadrangulares está en El Campín",
"El Tiempo",
"https://www.eltiempo.com/deportes/futbol-colombiano/millonarios-vuelve-a-casa-luego-de-28-dias-y-hace-cuentas-para-clasificar-el-cupo-a-los-cuadrangulares-esta-en-el-campin-hora-y-tv-3594222"
],
"Independiente Medellín|Once Caldas": [
"Posibles alineaciones de Independiente Medellín vs Once Caldas por Liga BetPlay Dimayor 2026-II",
"ClaroSports",
"https://www.clarosports.com/colombia/liga-bet-play/posibles-alineaciones-de-independiente-medellin-vs-once-caldas-por-liga-betplay-dimayor-2026-ii/"
],
"Juan Pablo II|Sport Boys": [
"Sport Boys en alerta: Cueva podría perderse el duelo ante Juan Pablo II por el Clausura 2026",
"El Comercio",
"https://elcomercio.pe/deporte-total/futbol-peruano/sport-boys-en-alerta-christian-cueva-podria-perderse-el-duelo-ante-juan-pablo-ii-por-el-torneo-clausura-2026-liga-1-ultimas-noticia/"
],
"Melgar|Deportivo Garcilaso": [
"FBC Melgar recibe a Garcilaso y busca cortar mala racha en Arequipa",
"Diario Correo",
"https://diariocorreo.pe/deportes/fbc-melgar-recibe-a-garcilaso-y-busca-cortar-mala-racha-en-arequipa-noticia/"
],
"Alianza Lima|Atlético Grau": [
"Atlético Grau suma tres bajas para visitar a Alianza Lima por la fecha 12 del Clausura",
"Ahora",
"https://ahora.com.pe/deportes/atletico-grau-bajas-alianza-lima-clausura-2026"
]
}
LINK={k:tuple(v) for k,v in LINK.items()}
PRED=["Telstar|Feyenoord", "Bayern Munich|RB Leipzig", "ADO Den Haag|PSV", "Toluca|A. San Luis", "Elversberg|Augsburg", "Manchester City|Ipswich Town", "Cruz Azul|Juarez", "Sparta Rotterdam|Willem II", "Atlanta United|Inter Miami", "Hamburger SV|VfB Stuttgart", "Villarreal|Elche", "Union Berlin|Borussia Dortmund", "Seattle|CF Montreal", "Independiente Rivadavia|Tigre", "Portland|Colorado Rapids", "Fulham|Hull City", "Newcastle United|Aston Villa", "Troyes|Lens", "Venezia|Napoli", "Werder Bremen|SC Paderborn", "Espanyol|Atletico Madrid", "Atletico MG|Coritiba", "New England|Chicago Fire", "Leon|America", "Sporting KC|Real Salt Lake", "Philadelphia|Charlotte", "Everton|Chelsea", "Roma|Genoa"]
DEST=['Real Betis|Barcelona','Macará|Independiente del Valle','Aucas|LDU Quito','Newcastle United|Aston Villa']
COL.update({"Everton": "#003399", "Chelsea": "#034694", "Brentford": "#e30613", "Liverpool": "#c8102e", "Fulham": "#ffffff", "Hull City": "#f5a12d", "Manchester City": "#6cabdd", "Ipswich Town": "#0044a9", "Newcastle United": "#241f20", "Aston Villa": "#670e36", "Espanyol": "#0057b8", "Atletico Madrid": "#cb3524", "Villarreal": "#ffe114", "Elche": "#ffffff", "Real Betis": "#0bb363", "Barcelona": "#a50044", "Valencia": "#ffffff", "Athletic Club": "#ee2523", "Bayern Munich": "#dc052d", "RB Leipzig": "#ffffff", "Union Berlin": "#d4011d", "Borussia Dortmund": "#fde100", "Hamburger SV": "#ffffff", "VfB Stuttgart": "#ffffff", "Werder Bremen": "#1d9053", "SC Paderborn": "#005ca9", "Schalke 04": "#004d9d", "Mainz 05": "#c3141e", "Elversberg": "#000000", "Augsburg": "#ba3733", "ADO Den Haag": "#ffd700", "PSV": "#e3001b", "Telstar": "#ffffff", "Feyenoord": "#e30613", "Sparta Rotterdam": "#e2001a", "Willem II": "#e2001a", "Venezia": "#111111", "Napoli": "#12a0d7", "Bologna": "#a6192e", "Inter": "#0068a8", "Roma": "#8e1f2f", "Genoa": "#a6192e", "Strasbourg": "#0055a4", "Paris Saint-Germain": "#1e3f8f", "Lille": "#d2001f", "Brest": "#e30613", "Troyes": "#1f4e9c", "Lens": "#ffd400", "Santos Laguna": "#00843d", "Queretaro": "#ffffff", "Guadalajara": "#c8102e", "Tigres UANL": "#fdb913", "Leon": "#00843d", "America": "#ffe100", "Toluca": "#d50032", "A. San Luis": "#d50032", "Cruz Azul": "#0047ab", "Juarez": "#39b54a", "Philadelphia": "#0b1f41", "Charlotte": "#4b9cd3", "Minnesota United": "#111111", "New England": "#0a2240", "Chicago Fire": "#c8102e", "New York RB": "#111111", "DC United": "#111111", "Dallas": "#d11241", "Real Salt Lake": "#b30838", "Nashville SC": "#ece83a", "Seattle": "#5d9741", "LA Galaxy": "#ffffff", "Colorado Rapids": "#111111", "Independiente del Valle": "#111111", "Macará": "#5bc2e7", "LDU Quito": "#ffffff", "Aucas": "#ffd100", "Guayaquil City": "#ffffff", "Millonarios": "#0a2a66", "Independiente Medellín": "#d0021b", "Atlético Nacional": "#00843d", "Atletico MG": "#161616", "Coritiba": "#0b5d34", "São Paulo": "#e8e8e8", "Vasco da Gama": "#161616", "Athletico-PR": "#c8102e", "Palmeiras": "#006437", "Botafogo": "#161616", "Chapecoense": "#0e7a3c", "Independiente Rivadavia": "#1d3f8f", "Tigre": "#1d3f8f", "Banfield": "#0b6b3a", "Argentinos Juniors": "#c8102e", "Platense": "#5a3a22", "Lanus": "#8a1538", "Velez Sarsfield": "#e8e8e8", "Gimnasia Mendoza": "#141414", "Atletico Tucuman": "#6cc3ee", "Rosario Central": "#1d3f8f", "Atlanta United": "#a1192e", "Inter Miami": "#f5b6cd", "Sporting KC": "#91b0d5", "Portland": "#00482b", "CF Montreal": "#111111"})
# Aciertos de ayer (viernes 16): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[("Atlante vs Pumas","1-2","79,3 % · partido del día","Excélsior","https://www.excelsior.com.mx/deportes/pumas-resurge-suena-con-liguilla-y-deja-atlante-borde-abismo")]
LLEGAN={
 'Telstar|Feyenoord':["Feyenoord es líder invicto tras 8 jornadas con 27 goles, el ataque más goleador de la Eredivisie.",
   "Feyenoord fuera: 16 goles a favor y 3 en contra en 4 partidos.",
   "Telstar, 15.º, no ganó en sus 4 partidos de local: 5 goles a favor y 11 en contra.",
   "Fuentes: Sports Mole y tabla de local y visitante de Sports Mole."],
 'Bayern Munich|RB Leipzig':["Bayern, 3.º con 11 puntos e invicto: en casa marcó 12 y recibió 1 en 2 partidos.",
   "RB Leipzig perdió sus 2 salidas: 1 gol a favor y 5 en contra fuera de casa.",
   "En el último duelo, Bayern ganó 1-5 en Leipzig (17-ene-2026).",
   "Fuentes: Sports Mole, hessenschau.de y Fútbol Total."],
 'ADO Den Haag|PSV':["PSV fuera: 13 goles a favor y 6 en contra en 4 partidos.",
   "ADO Den Haag es penúltimo, recibió 8 goles en 3 partidos de local y no le gana al PSV desde 2011.",
   "ADO sin Milan Hokke (sancionado); PSV sin Plaa ni Sildillia.",
   "Fuente: Sports Mole."],
 'Toluca|A. San Luis':["Toluca, 2.º con 20 puntos, marcó 15 goles en 5 partidos de local.",
   "Atlético San Luis, 15.º con 12 puntos, recibió 10 goles en 5 salidas.",
   "Toluca viene de perder 3-2 con Tigres; Paulinho suma 4 goles.",
   "Fuentes: SoccerSTATS y Fox Sports México."],
}

# ---- Domingo 18-oct-2026 (rutina diaria, sellado 06:13 ECU) ----
# LINK: una previa real publicada por partido (titular traducido al español, medio y enlace a la nota original).
LINK={
 'Osasuna|Racing Santander':("Osasuna vs Racing de Santander: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/osasuna/preview/osasuna-vs-racing-prediction-team-news-lineups_607021.html"),
 'Cambuur|AZ':("Cambuur vs AZ: pronóstico y previa del 18 de octubre de 2026","FootballPredictions.com","https://footballpredictions.com/footballpredictions/netherlands-eredivisie-predictions/cambuur-vs-az-prediction-18-10-2026/"),
 'AFC Bournemouth|Sunderland':("Bournemouth vs Sunderland: pronóstico y previa (18/10/2026)","Football Whispers","https://footballwhispers.com/blog/bournemouth-vs-sunderland-prediction-18-10-2026/"),
 'Brighton & Hove Albion|Crystal Palace':("Brighton vs Crystal Palace: pronóstico y previa del 18 de octubre","FootballPredictions.com","https://footballpredictions.com/footballpredictions/premierleaguepredictions/brighton-vs-crystal-palace-prediction-18-10-2026/"),
 'Leeds United|Manchester United':("Leeds United vs Manchester United: previa, bajas y alineaciones","Khel Now","https://khelnow.com/football/leeds-united-vs-manchester-united-preview-premier-league-202610"),
 'Fiorentina|Como':("Fiorentina vs Como: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/fiorentina/preview/fiorentina-vs-como-prediction-team-news-lineups_607028.html"),
 'Angers|Marseille':("Angers vs Marsella: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/angers/preview/angers-vs-marseille-prediction-team-news-lineups_607039.html"),
 'Bayer Leverkusen|SC Freiburg':("Bayer Leverkusen vs Friburgo: pronóstico y previa (18/10/2026)","Football Whispers","https://footballwhispers.com/blog/bayer-leverkusen-vs-freiburg-prediction-preview-18-10-2026/"),
 'Celta Vigo|Alaves':("Celta vs Alavés: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/celta-vigo/preview/celta-vigo-vs-alaves-prediction-team-news-lineups_607025.html"),
 'FC Groningen|Ajax':("Groningen vs Ajax: pronóstico y previa","Football Whispers","https://footballwhispers.com/blog/groningen-vs-ajax-prediction-18-10-2026/"),
 'Le Havre|Auxerre':("Le Havre vs Auxerre: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/le-havre/preview/le-havre-vs-auxerre-prediction-team-news-lineups_607041.html"),
 'Lorient|Monaco':("Lorient vs Mónaco: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/lorient/preview/lorient-vs-monaco-prediction-team-news-lineups_607009.html"),
 'Paris FC|Rennes':("Paris FC vs Rennes: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/paris-fc/preview/paris-fc-vs-rennes-prediction-team-news-lineups_607008.html"),
 'Nottingham Forest|Arsenal':("Nottingham Forest vs Arsenal: pronóstico y previa (18/10/2026)","Football Whispers","https://footballwhispers.com/blog/nottingham-forest-vs-arsenal-prediction-18-10-2026/"),
 'Borussia Monchengladbach|Hoffenheim':("Gladbach vs Hoffenheim: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/borussia-monchengladbach/preview/borussia-mbach-vs-hoffenheim-prediction-team-news-lineups_607011.html"),
 'AC Milan|Atalanta':("Milan vs Atalanta: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/ac-milan/preview/ac-milan-vs-atalanta-prediction-team-news-lineups_607046.html"),
 'Sporting Cristal|Comerciantes Unidos':("A qué hora juega Sporting Cristal vs Comerciantes Unidos hoy, en el Gallardo por el Clausura","Infobae","https://www.infobae.com/peru/deportes/2026/10/18/a-que-hora-juega-sporting-cristal-vs-comerciantes-unidos-hoy-partido-gallardo-fecha-12-torneo-clausura-liga-1-2026-horario/"),
 'Malaga|Real Sociedad':("Málaga vs Real Sociedad: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/real-sociedad/preview/malaga-vs-real-sociedad-prediction-team-news-lineups_607026.html"),
 'Delfín|Manta':("El descenso en Ecuador se aprieta y tres equipos encienden la disputa por la permanencia","El Comercio","https://www.elcomercio.com/deportes/futbol/descenso-ecuador-delfin-manta-futbol-hexagonal/"),
 'Racing Club|Independiente':("Racing recibe a Independiente en un clásico de Avellaneda con mucho en juego","MDZ","https://www.mdzol.com/deportes/2026/10/18/racing-recibe-a-independiente-en-un-clasico-de-avellaneda-con-mucho-en-juego-formaciones-hora-y-tv-1988891.html"),
 'NEC|Fortuna Sittard':("NEC vs Fortuna Sittard: pronóstico, alineaciones y previa","SportsGambler","https://www.sportsgambler.com/betting-tips/nec-nijmegen-vs-fortuna-sittard-prediction"),
 'FC Twente|FC Utrecht':("Twente vs Utrecht: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/fc-twente/preview/fc-twente-vs-utrecht-prediction-team-news-lineups_607024.html"),
 'FC Cajamarca|CD Moquegua':("FC Cajamarca vs Moquegua, duelo directo por el descenso: qué pasa en el Acumulado","Balón Latino","https://balonlatino.net/cajamarca-vs-moquegua-descenso-liga-1-2026-acumulado/"),
 'Juventus|Lazio':("Juventus vs Lazio: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/preview/juventus-vs-lazio-prediction-team-news-lineups_607051.html"),
 'Lyon|Nice':("Lyon vs Niza: previa, pronóstico, novedades y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/lyon/preview/lyon-vs-nice-prediction-team-news-lineups_607007.html"),
 'Real Madrid|Sevilla':("Real Madrid vs Sevilla: todo lo que hay que saber de la previa de LaLiga","GOAL","https://www.goal.com/en/news/real-madrid-sevilla-laliga-preview/blt8f29bd32e2724a59"),
 'Grêmio|Cruzeiro':("Grêmio x Cruzeiro: dónde ver, horario y alineaciones por el Brasileirão","O Tempo","https://www.otempo.com.br/sports/futebol-nacional/2026/10/17/gremio-x-cruzeiro-onde-assistir-horario-e-escalacoes-do-jogo-pelo-brasileirao"),
 'Fluminense|Santos':("Fluminense x Santos: dónde ver el partido de la 31.ª fecha del Brasileirão","Máquina do Esporte","https://maquinadoesporte.com.br/?p=244297"),
 'Leones del Norte|Emelec':("Emelec visita a Leones este domingo: qué se juega el Bombillo en el cuadrangular","El Universo","https://www.eluniverso.com/deportes/campeonato-ecuatoriano/emelec-visita-a-leones-este-domingo-que-se-juega-el-bombillo-en-el-cuadrangular-de-la-liga-ecuabet-nota/"),
 'Águilas Doradas|Tolima':("Posibles alineaciones de Águilas Doradas vs Deportes Tolima por la Liga BetPlay","Claro Sports","https://www.clarosports.com/colombia/liga-bet-play/aguilas-doradas-vs-deportes-tolima-previa/"),
 'Alianza Atlético|Universitario':("Capitán de Alianza Atlético minimiza el partido ante Universitario: 'Ya les ganamos en su casa'","Willax","https://willax.pe/deportes/capitan-alianza-atletico-minimiza-partido-universitario"),
 'Estudiantes LP|San Lorenzo':("San Lorenzo visita a Estudiantes en un duelo crucial por la clasificación a los playoffs","Diario Panorama","https://www.diariopanorama.com/noticia/569973/san-lorenzo-visita-estudiantes-duelo-crucial-clasificacion-playoffs"),
 'Estudiantes Rio Cuarto|Aldosivi':("El descendido Estudiantes de Río Cuarto enfrenta a un Aldosivi que sigue luchando por la permanencia","Diario Panorama","https://www.diariopanorama.com/noticia/569976/descendido-estudiantes-rio-cuarto-enfrenta-aldosivi-sigue-luchando-permanencia"),
 'Cincinnati|Columbus Crew':("Cincinnati y Columbus se miden en un duelo clave del derbi 'Hell Is Real'","MLSsoccer.com","https://www.mlssoccer.com/news/fc-cincinnati-columbus-crew-meet-for-critical-hell-is-real-battle-md31-2026"),
 'Bucaramanga|América de Cali':("¡Partidazo en el Montanini! Bucaramanga defiende su invicto ante América con el liderato en juego","Vanguardia","https://www.vanguardia.com/deportes/futbol/2026/10/17/partidazo-en-el-montanini-bucaramanga-defiende-su-invicto-ante-america-con-el-liderato-en-juego/"),
 'Bahia|Flamengo':("Bahia x Flamengo: pronóstico, dónde ver y alineaciones (18/10)","Trivela","https://trivela.com.br/onde-assistir/palpite-escalacoes-bahia-x-flamengo-18-10-2026/"),
 'Barcelona SC|Universidad Católica':("Barcelona SC no le gana a Universidad Católica desde el 2024","El Universo","https://www.eluniverso.com/deportes/campeonato-ecuatoriano/barcelona-sc-no-le-gana-a-universidad-catolica-desde-el-2024-nota/"),
 'Remo|Bragantino':("Remo x RB Bragantino: dónde ver, horario y alineaciones en el Brasileirão","Band","https://www.band.com.br/esportes/futebol/brasileirao-serie-a/remo-x-rb-bragantino-onde-assistir-horario-e-escalacoes-no-brasileirao"),
 'Llaneros|Santa Fe':("Posibles alineaciones de Llaneros vs Santa Fe por la Liga BetPlay","Claro Sports","https://www.clarosports.com/colombia/liga-bet-play/previa-llaneros-vs-santa-fe/"),
 'Belgrano|River Plate':("River visita a Belgrano y Estudiantes recibe a San Lorenzo: los partidos del domingo por el Clausura","Diario Neuquino","https://diarioneuquino.com.ar/river-visita-a-belgrano-y-estudiantes-recibe-a-san-lorenzo-los-partidos-del-domingo-por-el-torneo-clausura/"),
 'Cienciano|UTC':("Cienciano vs. UTC: ¿qué canal transmite la fecha 12 del Torneo Clausura?","RPP","https://rpp.pe/futbol/descentralizado/cienciano-vs-utc-en-vivo-horario-y-que-canal-pasa-fecha-12-torneo-clausura-2026-via-l1max-partidos-de-hoy-noticia-1713169"),
 'Monterrey|Pachuca':("Monterrey vs Pachuca en vivo: dónde ver y hora, jornada 12 del Apertura 2026","Fox Sports México","https://www.foxsports.com.mx/2026/10/15/monterrey-vs-pachuca-en-vivo-donde-ver-en-tv-online-y-hora-jornada-12-liga-mx-apertura-2026/"),
 'Deportivo Cali|Junior':("Deportivo Cali vs. Junior: hora y dónde ver el juego de la fecha 15 de la Liga BetPlay","El País","https://www.elpais.com.co/deportes/deportivo-cali-vs-junior-de-barranquilla-hora-y-donde-ver-el-juego-de-la-fecha-15-de-la-liga-betplay-dimayor-1737.html"),
}
import json as _j, os as _o
_P=_j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'pron.json')))
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Real Madrid|Sevilla','Barcelona SC|Universidad Católica','Leeds United|Manchester United','Racing Club|Independiente']
COL.update({'Osasuna':'#d91a21','Racing Santander':'#00843d','Cambuur':'#f6d11b','AZ':'#e30613','AFC Bournemouth':'#da291c','Sunderland':'#eb172b',
 'Brighton & Hove Albion':'#0057b8','Leeds United':'#ffffff','Manchester United':'#da291c','Fiorentina':'#5b2b82','Como':'#1d3f8f','Angers':'#1a1a1a',
 'Marseille':'#ffffff','Bayer Leverkusen':'#e32221','SC Freiburg':'#1a1a1a','Celta Vigo':'#8ac3ee','Alaves':'#1d4fa0','FC Groningen':'#00a650','Ajax':'#d2122e',
 'Le Havre':'#5aa5dc','Auxerre':'#ffffff','Lorient':'#f37021','Monaco':'#e51b22','Paris FC':'#1b2a4a','Rennes':'#e13327','Nottingham Forest':'#dd0000',
 'Arsenal':'#ef0107','Borussia Monchengladbach':'#ffffff','Hoffenheim':'#1961b5','Sporting Cristal':'#6cc4ec','Comerciantes Unidos':'#c8102e','Malaga':'#5fa8e0',
 'Real Sociedad':'#0067b1','Delfín':'#f7c600','Manta':'#1d5fb8','Racing Club':'#6cabdd','Independiente':'#e30613','NEC':'#c8102e','Fortuna Sittard':'#f6d11b',
 'FC Twente':'#e30613','FC Utrecht':'#ffffff','FC Cajamarca':'#1d3f8f','CD Moquegua':'#f39200','Juventus':'#1a1a1a','Lyon':'#ffffff','Real Madrid':'#ffffff',
 'Grêmio':'#0d80bf','Leones del Norte':'#f7c600','Emelec':'#1d3f8f','Águilas Doradas':'#f6b21b','Tolima':'#8a1538','Alianza Atlético':'#ffffff','Universitario':'#f5e6c8',
 'Estudiantes LP':'#e30613','San Lorenzo':'#1d3f8f','Estudiantes Rio Cuarto':'#1d5fb8','Aldosivi':'#f6d11b','Cincinnati':'#f05323','Columbus Crew':'#fedd00',
 'Bucaramanga':'#f6d11b','América de Cali':'#c8102e','Bahia':'#1d4fa0','Remo':'#1b2a6b','Llaneros':'#e30613','Santa Fe':'#c8102e','Belgrano':'#6cc4ec',
 'River Plate':'#ffffff','Cienciano':'#c8102e','UTC':'#1a1a1a','Monterrey':'#0b2a5b','Deportivo Cali':'#00843d','Junior':'#e30613','Santos':'#f2f2f2','Fluminense':'#7a1230','Flamengo':'#c3281e','Cruzeiro':'#1d3f8f','Bragantino':'#e8e8e8','Lazio':'#87cfee','Atlanta':'#1e3c8c','Atalanta':'#1e3c8c','AC Milan':'#c8102e','Universidad Católica':'#1d3f8f','Barcelona SC':'#f7c600','Sevilla':'#f4f4f4','Pachuca':'#1c3e72','Nice':'#b0101f','Crystal Palace':'#1b458f'})
# Aciertos de ayer (sábado 17): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("Telstar vs Feyenoord","3-4","94,8 % · partido del día","Voetbalzone","https://www.voetbalzone.nl/nieuws/feyenoord-wint-knotsgekke-zevenklapper-op-bezoek-bij-telstar/blt50d85c1c2cc47b9a"),
 ("Bayern Múnich vs RB Leipzig","6-1","94,3 %","Fútbol Total","https://futboltotal.futbol/partido/bayern-munchen-vs-rb-leipzig-bundesliga-1575185"),
 ("ADO Den Haag vs PSV","2-1","94,1 %","Sporza","https://sporza.be/nl/sport/voetbal/~3338868/"),
 ("Elversberg vs Augsburg","4-3","93,5 %","Fútbol Total","https://futboltotal.futbol/partido/sv-elversberg-vs-fc-augsburg-bundesliga-1575193"),
 ("Manchester City vs Ipswich Town","3-2","92,2 %","Fútbol Total","https://futboltotal.futbol/partido/manchester-city-vs-ipswich-premier-league-2026-10-17"),
 ("Cruz Azul vs FC Juárez","5-0","91,2 %","Fútbol Total","https://futboltotal.futbol/partido/cruz-azul-vs-fc-juarez-liga-mx-2026-10-18"),
 ("Sparta Rotterdam vs Willem II","3-2","90,2 %","Voetbalprimeur","https://voetbalprimeur.nl/nieuws/2148090/sparta-doet-goede-zaken-en-verslaat-willem-ii.html"),
 ("Atlanta United vs Inter Miami","1-3","90,2 %","Fútbol Total","https://futboltotal.futbol/partido/atlanta-united-fc-vs-inter-miami-mls-2026-10-18"),
]
LLEGAN={
 'Borussia Monchengladbach|Hoffenheim':["Gladbach es último (18.º) con 0 puntos tras 5 derrotas seguidas: 7 goles a favor y 18 en contra en la liga.",
   "En casa, los partidos de Gladbach promedian 7 goles: 6 a favor y 8 en contra en 2 partidos.",
   "Hoffenheim (17.º, 3 puntos) perdió sus 4 últimos partidos; fuera lleva 3 goles a favor y 6 en contra en 2.",
   "Fuentes: Sports Mole (tabla de local y visitante y previa)."],
 'Cincinnati|Columbus Crew':["Cincinnati en casa: 36 goles a favor y 27 en contra en 13 partidos (4,8 goles por partido en su estadio).",
   "Columbus fuera recibió 30 goles en 14 partidos; es 13.º del Este, a 4 puntos de playoffs.",
   "Es el derbi 'Hell Is Real' de Ohio, en horario estelar del domingo.",
   "Fuentes: SoccerSTATS (más los resultados del sábado), Cincinnati Soccer Talk y MLSsoccer.com."],
 'Cambuur|AZ':["Cambuur recibe 3,25 goles por partido en casa: 13 en 4 partidos.",
   "AZ fuera: 9 goles a favor y 5 en contra en 4 partidos.",
   "En 11 enfrentamientos, AZ ganó 7 y empató 4; Cambuur nunca le ganó.",
   "Fuentes: Sports Mole (tabla de local y visitante) y FootballPredictions.com."],
 'FC Twente|FC Utrecht':["Twente tiene 12 de 12 puntos en casa: 9 goles a favor y 3 en contra.",
   "Utrecht fuera: 6 goles a favor y 11 en contra en 4 partidos.",
   "Twente solo perdió en la jornada 1 de esta Eredivisie.",
   "Fuentes: Sports Mole (tabla de local y visitante y previa)."],
}

# ---- Lunes 19-oct-2026 (rutina diaria, sellado 05:38 ECU) ----
# LINK: una previa real publicada por partido (titular en español, medio y enlace a la nota original).
LINK={
 'Monza|Cagliari':("Monza vs Cagliari: horario y TV de la jornada 7 de la Serie A","Fútbol Total","https://futboltotal.futbol/partido/monza-vs-cagliari-serie-a-1550153"),
 'Parma|Torino':("Parma-Torino, probables alineaciones: vuelve Bernabé y Kulenovic arranca en el banco","TuttoMercatoWeb","https://www.tuttomercatoweb.com/probabili-formazioni/parma-torino-probabili-formazioni-2283912"),
 'Tottenham Hotspur|Coventry City':("Tottenham vs Coventry: previa, novedades de los equipos y pronóstico de la jornada 7","The Stats Zone","https://www.thestatszone.com/tottenham-vs-coventry-preview-team-news-prediction-2026-27-english-premier-league-230568"),
 'Getafe|Rayo Vallecano':("Getafe vs Rayo Vallecano: horario, TV y alineaciones previstas de la jornada 9","Fútbol Total","https://futboltotal.futbol/partido/getafe-vs-rayo-vallecano-la-liga-2026-10-19"),
 'Mushuc Runa|Orense':("Mushuc Runa vs Orense: previa, horario y cómo llegan a la fecha 3","Anecdotarios","https://anecdotarios.com/2026/10/17/mushuc-runa-vs-orense-previa-horario-y-como-llegan-para-la-fecha-3-del-torneo-ecuatoriano/"),
 'Newells Old Boys|Central Cordoba SdE':("Partidos de hoy, lunes 19 de octubre: Newell's vs Central Córdoba, horario y TV","Noticias de Bariloche","https://www.noticiasdebariloche.com.ar/partidos-de-futbol-de-hoy-lunes-19-de-octubre-horario-y-como-ver-por-tv-y-online/"),
 'Sarmiento|Barracas Central':("Partidos de hoy, lunes 19 de octubre: Sarmiento vs Barracas Central, horario y TV","Noticias de Bariloche","https://www.noticiasdebariloche.com.ar/partidos-de-futbol-de-hoy-lunes-19-de-octubre-horario-y-como-ver-por-tv-y-online/"),
 'Corinthians|Vitória':("Corinthians vs Vitória: previa de la jornada 31 del Brasileirão","Fútbol Total","https://futboltotal.futbol/partido/corinthians-vs-vitoria-brasileirao-2026-10-20"),
 'Deportivo Riestra|Union Santa Fe':("Partidos de hoy, lunes 19 de octubre: Riestra vs Unión, horario y TV","Noticias de Bariloche","https://www.noticiasdebariloche.com.ar/partidos-de-futbol-de-hoy-lunes-19-de-octubre-horario-y-como-ver-por-tv-y-online/"),
 'Pasto|Alianza (ex Alianza Petrolera)':("Liga BetPlay 2026-II: programación completa de la fecha 15, horarios y dónde ver","Vanguardia","https://www.vanguardia.com/deportes/futbol/2026/10/17/liga-betplay-2026-ii-programacion-de-la-fecha-15-con-bucaramanga-america-como-uno-de-los-partidos-destacados/"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Getafe|Rayo Vallecano','Tottenham Hotspur|Coventry City','Mushuc Runa|Orense','Corinthians|Vitória']
COL.update({'Cagliari':'#9b1b30','Parma':'#ffd200','Torino':'#8b1a1a','Tottenham Hotspur':'#ffffff','Coventry City':'#6cc3ee','Getafe':'#005999','Rayo Vallecano':'#ffffff',
 'Central Cordoba SdE':'#1a1a1a','Sarmiento':'#00843d','Barracas Central':'#c8102e','Deportivo Riestra':'#1a1a1a','Union Santa Fe':'#c8102e','Vitória':'#c8102e','Pasto':'#c8102e'})
# Aciertos de ayer (domingo 18): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("M'gladbach vs Hoffenheim","1-2","97 % · partido del día · GOL ÉLITE","Fútbol Total","https://futboltotal.futbol/partido/borussia-monchengladbach-vs-1899-hoffenheim-bundesliga-2026-10-18"),
 ("FC Cincinnati vs Columbus Crew","0-2","96 % · GOL ÉLITE","Fútbol Total","https://futboltotal.futbol/partido/partido-fc-cincinnati-vs-columbus-crew-major-league-soccer-2026-10-19"),
 ("Cambuur vs AZ","2-2","93 % · GOLES PLATINO","Livescore","https://www.livescore.com/en/football/netherlands/eredivisie/cambuur-vs-az-alkmaar/1790248/"),
 ("FC Twente vs FC Utrecht","1-2","90 % · GOLES PLATINO","Voetbalprimeur","https://voetbal.headliner.nl/item/fc-twente-verzuimt-tweede-plek-over-te-nemen-na-nederlaag-tegen-fc-utrecht-voetbalprimeur-715087"),
 ("Alianza Atlético vs Universitario","1-4","89 % · GOLES ESTÁNDAR","El Comercio","https://elcomercio.pe/deporte-total/futbol-peruano/universitario-vs-alianza-atletico-en-vivo-online-gratis-por-torneo-clausura-de-la-liga-1-lbposting-noticia/"),
 ("Groningen vs Ajax","2-5","89 % · GOLES ESTÁNDAR","Sporza","https://sporza.be/nl/sport/voetbal/~3338823/"),
 ("NEC vs Fortuna Sittard","2-2","87 % · GOLES ESTÁNDAR","Fútbol Total","https://futboltotal.futbol/partido/nec-nijmegen-vs-fortuna-sittard-eredivisie-2026-10-18"),
 ("Sporting Cristal vs Comerciantes Unidos","4-2","87 % · GOLES ESTÁNDAR","El Diez","https://www.eldiez.com.pe/sporting-cristal-2/sporting-cristal-vs-comerciantes-unidos-en-vivo-por-liga-1-a-que-hora-y-donde-ver-resumen-goles-noticia/"),
]
LLEGAN={
 'Getafe|Rayo Vallecano':["Rayo Vallecano recibe 3 goles por partido fuera de casa: 12 en contra (y 5 a favor) en 4 partidos.",
   "Getafe en casa: 4 goles a favor y 2 en contra en 4 partidos.",
   "En los últimos 6 enfrentamientos, Rayo ganó 3 y hubo 3 empates; Getafe no ganó ninguno.",
   "Fuentes: tabla de LaLiga 2026-27 (Football Web Pages y Fútbol Total, partido a partido) y previa de Fútbol Total."],
 'Monza|Cagliari':["En casa, los partidos de Monza promedian 4 goles: 4 a favor y 4 en contra en 2 partidos.",
   "Cagliari fuera: 4 goles a favor y 1 en contra en 3 partidos.",
   "Cagliari llega con 3 victorias, 1 empate y 1 derrota en sus últimos 5 partidos.",
   "Fuentes: tabla de la Serie A 2026-27 (SoccerSTATS más resultados partido a partido) y ficha de Fútbol Total."],
 'Deportivo Riestra|Union Santa Fe':["Unión recibe 1,8 goles por partido fuera: 11 en contra en 6 partidos.",
   "Riestra en casa: 7 goles a favor y 6 en contra en 6 partidos.",
   "Es el cierre de la fecha 13 del Clausura, el lunes a las 19:15 de Ecuador.",
   "Fuentes: tabla del Clausura 2026 calculada partido a partido (AFP, Noticias de Bariloche) y agenda de Líbero y RPP."],
}

# ---- Martes 20-oct-2026 (rutina diaria, sellado 05:40 ECU) ----
# LINK: una previa real publicada por partido (titular en español, medio y enlace a la nota original).
LINK={
 'Deportivo Pereira|Boyacá Chicó':("Deportivo Pereira vs Chicó: ficha y previa de la fecha 15 de la Liga BetPlay","Fútbol Total","https://futboltotal.futbol/partido/deportivo-pereira-vs-chico-primera-a-2026-10-20"),
 'Internacional de Bogotá (ex La Equidad)|Fortaleza':("Partidos de hoy, martes 20 de octubre: Inter Bogotá vs Fortaleza y la agenda completa","Líbero","https://libero.pe/futbol-internacional/2026/10/19/partidos-de-hoy-martes-20-de-octubre-partidos-hay-de-champions-league-copa-sudamericana-1505123"),
 'Cúcuta|Atlético Nacional':("Cúcuta vs Atlético Nacional: ficha, forma y árbitro de la fecha 15","Fútbol Total","https://futboltotal.futbol/partido/cucuta-vs-atletico-nacional-primera-a-2026-10-21"),
 'Guadalajara|Necaxa':("Chivas vs Necaxa: previa, forma e historial de la jornada 13 del Apertura","Fútbol Total","https://futboltotal.futbol/partido/guadalajara-chivas-vs-necaxa-liga-mx-2026-10-21"),
 'A. San Luis|Queretaro':("Atlético San Luis vs Querétaro: previa y forma de la jornada 13","Fútbol Total","https://futboltotal.futbol/partido/atletico-san-luis-vs-club-queretaro-liga-mx-2026-10-21"),
 'Juarez|Atlante':("FC Juárez vs Atlante: previa de la jornada 13 del Apertura 2026","Fútbol Total","https://futboltotal.futbol/partido/fc-juarez-vs-atlante-fc-liga-mx-2026-10-21"),
 'Millonarios|Once Caldas':("Millonarios ya tiene nueva fecha para jugar ante Once Caldas: martes 20 a las 8:30 p. m.","Publimetro","https://www.publimetro.co/deportes/2026/10/14/millonarios-ya-tiene-nueva-fecha-para-jugar-ante-once-caldas-y-tambien-movio-el-partido-contra-jaguares/"),
 'Tigres UANL|Leon':("Tigres vs León: previa, forma e historial de la jornada 13","Fútbol Total","https://futboltotal.futbol/partido/tigres-uanl-vs-leon-liga-mx-2026-10-21"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Millonarios|Once Caldas','Tigres UANL|Leon','Internacional de Bogotá (ex La Equidad)|Fortaleza','A. San Luis|Queretaro']
COL.update({'Deportivo Pereira':'#f6d11b','Boyacá Chicó':'#1d3f8f','Internacional de Bogotá (ex La Equidad)':'#c8102e','Fortaleza':'#ffffff',
 'Cúcuta':'#c8102e','Once Caldas':'#ffffff','Necaxa':'#d6001c'})
# Aciertos de ayer (lunes 19): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("Getafe vs Rayo Vallecano","1-1 · marcador exacto","77 % · partido del día","Fútbol Total","https://futboltotal.futbol/partido/getafe-vs-rayo-vallecano-la-liga-2026-10-19"),
 ("Monza vs Cagliari","4-0","76 %","Quotidiano Sport","https://sport.quotidiano.net/calcio/monza/monza-cagliari-4-0-i-brianzoli-calano-il-poker-contro-i-sardi-d048db81"),
 ("Riestra vs Unión","1-1 · marcador exacto","73 %","Fútbol Total","https://futboltotal.futbol/partido/deportivo-riestra-vs-union-santa-fe-liga-profesional-argentina-2026-10-20"),
 ("Parma vs Torino","0-3","71 %","Fútbol Total","https://futboltotal.futbol/partido/parma-vs-torino-serie-a-2026-10-19"),
 ("Tottenham vs Coventry City","3-1","63 %","Fútbol Total","https://futboltotal.futbol/partido/tottenham-vs-coventry-premier-league-2026-10-19"),
 ("Newell's vs Central Córdoba","2-1","62 %","La Nación","https://www.lanacion.com.ar/deportes/canchallena/newells-old-boys-vencio-por-2-1-a-central-cordoba-santiago-del-estero-por-el-torneo-clausura-2026-nid19102026/"),
]
LLEGAN={
 'Guadalajara|Necaxa':["Necaxa recibe 2,2 goles por partido fuera de casa: 11 en contra (y 7 a favor) en 5 partidos.",
   "Chivas en casa: 10 goles a favor y 7 en contra en 6 partidos (2,8 goles por partido en su estadio).",
   "Necaxa llega con 1 empate y 4 derrotas en sus últimos 5; en 4 de esos 5 partidos hubo 2 goles o más (0-2, 3-3, 2-4, 3-1, 0-1).",
   "Fuentes: tabla del Apertura 2026 (SoccerSTATS más resultados partido a partido) y ficha de Fútbol Total."],
 'Cúcuta|Atlético Nacional':["Atlético Nacional fuera: 17 goles a favor y 8 en contra en 7 partidos (3,6 goles por partido).",
   "Cúcuta en casa: 11 goles a favor y 6 en contra en 6 partidos.",
   "Cúcuta ganó sus 3 últimos partidos; Nacional viene de golear 4-1 a Boyacá Chicó como visitante.",
   "Fuentes: tabla de la Liga BetPlay 2026-II (SoccerSTATS más resultados partido a partido), ficha de Fútbol Total y El Universal."],
 'Internacional de Bogotá (ex La Equidad)|Fortaleza':["En casa, los partidos de Inter Bogotá promedian 3 goles: 10 a favor y 11 en contra en 7 partidos.",
   "Fortaleza fuera: 6 goles a favor y 8 en contra en 6 partidos.",
   "Es uno de los 4 partidos de la Liga BetPlay de este martes (18:15, hora de Ecuador).",
   "Fuentes: tabla de la Liga BetPlay 2026-II (SoccerSTATS más resultados partido a partido) y agenda de Líbero."],
}

# ---- Miércoles 21-oct-2026 (rutina diaria, sellado 05:33 ECU) ----
# LINK: una previa real publicada por partido (titular en español, medio y enlace a la nota original).
LINK={
 'Levante|Athletic Club':("El Levante-Athletic aplazado se juega hoy en el Ciutat de València","El Gol Digital","https://www.elgoldigital.com/futbol/athletic-club/levante-athletic-aplazado-nueva-fecha-21-octubre/"),
 'Cincinnati|DC United':("FC Cincinnati vs D.C. United: ficha, forma e historial del partido pendiente de la MLS","Fútbol Total","https://futboltotal.futbol/partido/fc-cincinnati-vs-dc-united-mls-2026-10-22"),
 'Llaneros|Deportivo Cali':("Llaneros vs Deportivo Cali: ficha y forma en el Bello Horizonte","Fútbol Total","https://futboltotal.futbol/partido/llaneros-vs-deportivo-cali-primera-a-2026-10-22"),
 'Toluca|Tijuana':("Toluca vs Tijuana: previa, forma e historial de la jornada 13","Fútbol Total","https://futboltotal.futbol/partido/toluca-vs-club-tijuana-liga-mx-2026-10-22"),
 'Atlas|America':("Atlas vs América: dónde ver el partido de la jornada 13 del Apertura 2026","Fox Sports México","https://www.foxsports.com.mx/2026/10/19/atlas-vs-america-donde-ver-el-partido-de-la-jornada-13-del-apertura-2026/"),
 'Puebla|Monterrey':("Puebla vs Monterrey: ficha y forma de la jornada 13 del Apertura","Fútbol Total","https://futboltotal.futbol/partido/puebla-vs-monterrey-liga-mx-2026-10-22"),
 'Santa Fe|Jaguares de Córdoba':("Santa Fe vs Jaguares: el partido aplazado se juega por fin en El Campín","Fútbol Total","https://futboltotal.futbol/partido/santa-fe-vs-jaguares-primera-a-2026-10-16"),
 'Pachuca|Cruz Azul':("Pachuca vs Cruz Azul: previa, forma e historial de la jornada 13","Fútbol Total","https://futboltotal.futbol/partido/pachuca-vs-cruz-azul-liga-mx-2026-10-22"),
 'Santos Laguna|Pumas UNAM':("Santos vs Pumas: horario, alineaciones y dónde ver la jornada 13","Claro Sports","https://www.clarosports.com/futbol/liga-mx/santos-vs-pumas-en-vivo-la-liga-mx-horario-alineaciones-y-donde-ver-el-partido-del-apertura-2026-jornada-13/"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Santos Laguna|Pumas UNAM','Puebla|Monterrey','Santa Fe|Jaguares de Córdoba']
COL.update({'Athletic Club':'#e30613','Cincinnati':'#f05323','DC United':'#141414','Llaneros':'#e8b400','Deportivo Cali':'#0b7a3a',
 'Toluca':'#d0021b','Atlas':'#b0101f','America':'#f6d11b','Monterrey':'#0b2a52','Santa Fe':'#c8102e','Jaguares de Córdoba':'#0a7a3c','Levante':'#1f2f6b'})
# Aciertos de ayer (martes 20): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("Inter Bogotá vs Fortaleza","2-1","76 %","El Deportivo","https://eldeportivo.com.co/futbol-colombiano/liga-betplay/internacional-impone-fortaleza-derbi-de-bogota/"),
 ("Atlético San Luis vs Querétaro","2-1","75 %","El Tiempo MX","https://eltiempomx.com/noticia/2026/san-luis-vence-2-1-a-queretaro-en-el-clasico-de-la-57.html"),
 ("Tigres vs León","0-2","73 %","SDP Noticias","https://www.sdpnoticias.com/deportes/tigres-se-sigue-hundiendo-en-la-liga-mx-tras-perder-con-leon/"),
 ("Millonarios vs Once Caldas","1-1","63 %","Fútbol Total","https://futboltotal.futbol/partido/millonarios-vs-once-caldas-primera-a-2026-10-21"),
 ("Deportivo Pereira vs Boyacá Chicó","2-0","63 %","El Deportivo","https://eldeportivo.com.co/futbol-colombiano/liga-betplay/deportivo-pereira-toma-respiro-vencer-boyaca-chico/"),
]
LLEGAN={
 'Pachuca|Cruz Azul':["En casa, los partidos de Pachuca promedian 4 goles: 9 a favor y 11 en contra en 5 partidos.",
   "Cruz Azul fuera: 10 goles a favor y 9 en contra en 5 partidos (3,8 goles por partido).",
   "Cruz Azul viene de golear 5-0 a FC Juárez y de empatar 3-3 con Pumas y con Toluca; Pachuca empató 3-3 con Necaxa y perdió 2-1 en Monterrey.",
   "Fuentes: tabla del Apertura 2026 (SoccerSTATS más resultados partido a partido) y ficha de Fútbol Total."],
 'Cincinnati|DC United':["En casa, los partidos de Cincinnati promedian 4,6 goles: 36 a favor y 29 en contra en 14 partidos.",
   "D.C. United fuera recibe 1,8 goles por partido: 25 en contra (y 17 a favor) en 14 partidos.",
   "D.C. United viene de perder 4-1 en Orlando y 4-0 en Miami; Cincinnati perdió 3-2 con New England y 0-2 con Columbus en casa.",
   "Fuentes: tabla de la MLS 2026 (SoccerSTATS más resultados partido a partido) y ficha de Fútbol Total."],
 'Toluca|Tijuana':["Toluca en casa: 16 goles a favor y 9 en contra en 6 partidos (4,2 goles por partido en su estadio).",
   "Tijuana fuera: 5 goles a favor y 8 en contra en 4 partidos.",
   "En los últimos 6 duelos hubo 3-3, 2-4 y 4-0; Toluca ganó 3, Tijuana 1 y hubo 2 empates.",
   "Fuentes: tabla del Apertura 2026 (SoccerSTATS más resultados partido a partido) y ficha de Fútbol Total."],
 'Atlas|America':["América fuera: 16 goles a favor y 11 en contra en 6 partidos (4,5 goles por partido).",
   "Atlas en casa: 6 goles a favor y 9 en contra en 6 partidos.",
   "América es líder del Apertura y viene de ganar 3-5 en León; Atlas ganó 2-0 a Necaxa.",
   "Fuentes: tabla del Apertura 2026 (SoccerSTATS más resultados partido a partido) y Fox Sports México."],
}

# ---- Viernes 23-oct-2026 (rutina recuperada por el refresco horario, sellado 16:18 ECU) ----
# LINK: una previa real publicada por partido (titular en español, medio y enlace a la nota original).
LINK={
 'Gimnasia Mendoza|Platense':("Gimnasia Mendoza vs Platense, por el Torneo Clausura 2026: horario, formaciones y TV","Minuto Uno","https://www.minutouno.com/c6335491"),
 'Cruzeiro|Remo':("Cruzeiro vs Remo: probabilidades y análisis de la 32.ª fecha del Brasileirão","Valor Final","https://valorfinal.com.br/brasileirao/2026/jogos/cruzeiro-x-remo"),
 'Tigre|Atletico Tucuman':("Tigre vs Atlético Tucumán: ficha, forma e historial de la fecha 14","Fútbol Total","https://futboltotal.futbol/partido/tigre-vs-atletico-tucuman-liga-profesional-argentina-2026-10-24"),
 'Necaxa|Juarez':("Necaxa vs FC Juárez: ficha, forma e historial de la jornada 14","Fútbol Total","https://futboltotal.futbol/partido/necaxa-vs-fc-juarez-liga-mx-2026-10-24"),
 'Atlante|A. San Luis':("Atlante vs Atlético San Luis: ficha, forma e historial de la jornada 14","Fútbol Total","https://futboltotal.futbol/partido/atlante-fc-vs-atletico-san-luis-liga-mx-2026-10-24"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Cruzeiro|Remo','Atlante|A. San Luis']
COL.update({'Gimnasia Mendoza':'#141414','Platense':'#7a4a2a','Cruzeiro':'#1d3f8f','Remo':'#0b2a52','Tigre':'#1d3f8f','Atletico Tucuman':'#6cb4e4',
 'Necaxa':'#d6001c','Juarez':'#2c2c2c','Atlante':'#0b2a6b','A. San Luis':'#c8102e'})
# Aciertos de ayer: el jueves 22 no hubo pronósticos (la rutina no corrió) y la auditoría del miércoles 21 está pendiente.
ACIERTOS=[]
LLEGAN={}

# ---- Sábado 24-oct-2026 (rutina diaria, sellado 05:59 ECU) ----
# LINK: previa o ficha real de cada partido (titular en español, medio y enlace). Donde no se halló una previa individual verificada,
# se enlaza la página real y abierta de la agenda/fecha de su liga (Fútbol Total, Football Web Pages, Ligue 1, Valor Final, Informador, VAVEL, Primicias).
_FT=("Agenda del sábado 24 de octubre: horarios de todos los partidos","Fútbol Total","https://futboltotal.futbol/2026-10-24")
_ESP=("LaLiga 2026-27: calendario y resultados de octubre (jornada 10)","Football Web Pages","https://www.footballwebpages.co.uk/spanish-la-liga/fixtures-results")
_GER=("Bundesliga 2026-27: calendario y resultados de octubre (jornada 7)","Football Web Pages","https://www.footballwebpages.co.uk/german-bundesliga/fixtures-results/october")
_NED=("Eredivisie 2026-27: calendario y resultados de octubre (jornada 10)","Football Web Pages","https://www.footballwebpages.co.uk/dutch-eredivisie/fixtures-results/october")
_FRA=("Ligue 1: programación de la jornada 8","Ligue 1 (LFP)","https://ligue1.com/en/articles/l1_article_5797-programmations-tv-j6-j7-et-j8-l1-2627")
_BRA=("Brasileirão 2026: los partidos de la 32.ª fecha","Valor Final","https://valorfinal.com.br/brasileirao/2026/rodada-32")
_MEX=("Liga MX: calendario de la jornada 14 del Apertura 2026, horarios y dónde verla","El Informador","https://www.informador.mx/deportes/liga-mx-calendario-de-partidos-de-la-jornada-14-del-apertura-2026-horarios-y-donde-verlos-en-vivo-20261022-0066.html")
_USA=("MLS 2026: calendario de la jornada del sábado 24 de octubre","VAVEL","https://www.vavel.com/en-us/data/mls/fixtures/")
_ARG=("Liga Profesional: la fecha 14 del Clausura 2026, partido por partido","Fútbol Total","https://futboltotal.futbol/league/liga-profesional-argentina/round/clausura-14")
_ECU=("LigaPro: horarios de la fecha 4 de la fase final","Primicias","https://www.primicias.ec/deportes/donde-ver-fecha/teleamazonas-fechas-partidos-horarios-fecha4-hexagonal-cuadrangular-ver-tv-135546/")
_LIGA={'ENG':_FT,'ITA':_FT,'COL':_FT,'ESP':_ESP,'GER':_GER,'NED':_NED,'FRA':_FRA,'BRA':_BRA,'MEX':_MEX,'USA':_USA,'ARG':_ARG,'ECU':_ECU}
LINK={f"{p['local']}|{p['visita']}":_LIGA.get(p['liga'],_FT) for p in _P if not p.get('sin')}
LINK.update({
 'Borussia Dortmund|Eintracht Frankfurt':("Dortmund vs Eintracht Frankfurt: ficha, forma e historial de la jornada 7","Fútbol Total","https://futboltotal.futbol/partido/borussia-dortmund-vs-eintracht-frankfurt-bundesliga-2026-10-24"),
 'Chelsea|Tottenham Hotspur':("Chelsea vs Tottenham: el derbi de Londres de la jornada 8","Fútbol Total","https://futboltotal.futbol/partido/chelsea-vs-tottenham-premier-league-2026-10-24"),
 'Napoli|Roma':("Napoli vs Roma: ficha y previa de la jornada 8 de la Serie A","Fútbol Total","https://futboltotal.futbol/partido/napoli-vs-as-roma-serie-a-2026-10-24"),
 'New York RB|Inter Miami':("Red Bulls vs Inter Miami: ficha del partido del sábado en la MLS","Fútbol Total","https://futboltotal.futbol/partido/new-york-red-bulls-vs-inter-miami-mls-2026-10-24"),
 'LDU Quito|Macará':("Liga de Quito vs. Macará: precios de las entradas para la fecha 4 del hexagonal final","Primicias","https://www.primicias.ec/deportes/ligapro/liga-de-quito/ldu-macara-venta-entradas-precios-fecha4-hexagonal-final-135400/"),
})
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Chelsea|Tottenham Hotspur','Napoli|Roma','LDU Quito|Macará','New York RB|Inter Miami']
COL.update({'1. FC Koln':'#ed1c24','PEC Zwolle':'#1d4fa0','Eintracht Frankfurt':'#111111','Deportivo Cuenca':'#c8102e','Deportivo La Coruna':'#1d4fa0',
 'Heerenveen':'#1d4fa0','Orense':'#00843d','Internacional':'#d0021b','Mirassol':'#f6d11b','Toronto':'#b81137','Talleres Cordoba':'#0b2a52',
 'Defensa y Justicia':'#00843d','Orlando City':'#633492','New York City':'#6cace4','Huracan':'#ffffff','Houston Dynamo':'#f68712',
 'SJ Earthquakes':'#0d4c92','Austin':'#00b140','St. Louis City':'#d22630','Vancouver':'#00245e','San Diego':'#00205b',
 'Manta':'#1d3f8f','Delfín':'#f6d11b','Bucaramanga':'#f6d11b','Águilas Doradas':'#f6d11b','Junior':'#c8102e','Boyacá Chicó':'#1d3f8f'})
# Aciertos de ayer (viernes 23): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("Necaxa vs FC Juárez","1-1 · marcador exacto","83 % · partido del día","Fox Sports México","https://www.foxsports.com.mx/2026/10/23/resumen-video-goles-empate-necaxa-fc-juarez-eliminado-liguilla-liga-mx-hoy/"),
 ("Gimnasia Mendoza vs Platense","1-2","66 %","Diario Uno","https://www.diariouno.com.ar/ovacion/futbol/gimnasia-y-esgrima-no-pudo-aguantarlo-y-platense-se-lo-dio-vuelta-el-final-n1609628"),
]
LLEGAN={
 'Borussia Dortmund|Eintracht Frankfurt':["Eintracht Frankfurt recibe 3,3 goles por partido fuera de casa: 10 en contra (y 6 a favor) en 3 partidos.",
   "Dortmund en casa: 7 goles a favor y 2 en contra en 3 partidos.",
   "Frankfurt perdió 6-0 en Leipzig el 10 de octubre; los dos últimos Dortmund–Frankfurt de Bundesliga terminaron 3-2 y 3-3.",
   "Fuentes: tabla de la Bundesliga 2026-27 (Sports Mole y Football Web Pages, partido a partido) y ficha de Fútbol Total."],
 'Augsburg|Union Berlin':["Union Berlin recibe 5,5 goles por partido fuera: 11 en contra y ningún gol a favor en 2 partidos.",
   "Augsburg en casa: 7 goles a favor y 4 en contra en 3 partidos (3,7 goles por partido en su estadio).",
   "Augsburg viene de perder 4-3 en Elversberg; Union empató 0-0 con Dortmund en casa.",
   "Fuentes: tabla de la Bundesliga 2026-27 (Sports Mole y Football Web Pages, partido a partido)."],
 'FC Utrecht|PEC Zwolle':["En casa, los partidos de Utrecht promedian 5,5 goles: 8 a favor y 14 en contra en 4 partidos.",
   "PEC Zwolle fuera: 5 goles a favor y 8 en contra en 4 partidos.",
   "Utrecht ganó 1-2 en Twente y PEC Zwolle goleó 4-1 a Go Ahead Eagles el domingo 18.",
   "Fuentes: tabla de la Eredivisie 2026-27 (Sports Mole y Football Web Pages, partido a partido)."],
}
LINK['Augsburg|Union Berlin']=("Augsburg vs Union Berlin: ficha, forma e historial de la jornada 7","Fútbol Total","https://futboltotal.futbol/partido/fc-augsburg-vs-union-berlin-bundesliga-2026-10-24")
LLEGAN['Augsburg|Union Berlin'][2]="Union perdió 7-0 en Múnich y 4-0 en Leverkusen; los 4 últimos partidos de Bundesliga de Augsburg tuvieron 4 goles o más (4-3, 2-2, 3-2 y 2-2)."
LLEGAN['Augsburg|Union Berlin'][3]="Fuentes: tabla de la Bundesliga 2026-27 (Sports Mole y Football Web Pages, partido a partido) y ficha de Fútbol Total."

# ---- Sábado 24-oct, 09:45 ECU: Marco pidió tomar como referencia los partidos de SportyTrader (sus capturas) ----
_ST=['Banfield|Lanus','Talleres Cordoba|Defensa y Justicia','San Lorenzo|Newells Old Boys','Rosario Central|Huracan','Racing Santander|Espanyol',
 'Valencia|Villarreal','Atletico Madrid|Deportivo La Coruna','América de Cali|Cúcuta','Once Caldas|Deportivo Pereira','Borussia Dortmund|Eintracht Frankfurt',
 'CF Montreal|Nashville SC','Columbus Crew|Toronto','New York RB|Inter Miami','Orlando City|New York City','DC United|Cincinnati','Dallas|SJ Earthquakes',
 'Portland|Charlotte','San Diego|Seattle','Lens|Paris FC','Mirassol|São Paulo','Internacional|Botafogo','Palmeiras|Bragantino','Chapecoense|Fluminense',
 'Monterrey|Guadalajara','Pumas UNAM|Tigres UANL','Napoli|Roma','Lazio|Parma']
_PI={f"{p['local']}|{p['visita']}":p for p in _P if not p.get('sin')}
PRED=[k for k in sorted(_ST,key=lambda k:-_PI.get(k,{'over15':0})['over15']) if k in _PI and round(_PI[k]['over15'],1)>=79.5]
DEST=['Borussia Dortmund|Eintracht Frankfurt','New York RB|Inter Miami','Portland|Charlotte','DC United|Cincinnati','Chapecoense|Fluminense']
COL.update({'America de Cali':'#c8102e','América de Cali':'#c8102e','Cúcuta':'#c8102e','Once Caldas':'#ffffff','Deportivo Pereira':'#f6d11b',
 'Portland':'#004812','Charlotte':'#1a85c8','DC United':'#111111','Cincinnati':'#f05323','Chapecoense':'#00843d','Fluminense':'#7a1230'})
LINK.update({
 'New York RB|Inter Miami':("Red Bulls vs Inter Miami: previa, bajas y alineaciones","Sports Mole","https://www.sportsmole.co.uk/football/red-bulls/preview/ny-red-bulls-vs-inter-miami-prediction-team-news-lineups_607389.html"),
 'Portland|Charlotte':("Portland vs Charlotte: ficha, forma e historial de la jornada 31","Fútbol Total","https://futboltotal.futbol/partido/portland-timbers-vs-charlotte-mls-2026-10-25"),
 'DC United|Cincinnati':("D.C. United vs Cincinnati: previa y números de la temporada","Doc's Sports","https://www.docsports.com/free-picks/soccer/2026/d-c-united-vs-fc-cincinnati-prediction-10-24-2026-soccer-pick-tips-and-odds.html"),
 'Chapecoense|Fluminense':("Chapecoense vs Fluminense: tabla, forma y probabilidades de la fecha 32","Valor Final","https://valorfinal.com.br/brasileirao/2026/jogos/chapecoense-x-fluminense"),
})
LLEGAN={
 'Borussia Dortmund|Eintracht Frankfurt':["Eintracht Frankfurt recibe 3,3 goles por partido fuera de casa: 10 en contra (y 6 a favor) en 3 partidos.",
   "Dortmund en casa: 7 goles a favor y 2 en contra en 3 partidos; es 2.º con 14 puntos y Frankfurt 11.º con 8.",
   "Dortmund ganó 2-1 en Champions el martes con doblete de Guirassy; el último Dortmund–Frankfurt terminó 3-2.",
   "Fuentes: tabla de la Bundesliga 2026-27 (Sports Mole y Football Web Pages, partido a partido) y On Tour Football."],
 'New York RB|Inter Miami':["Inter Miami fuera: 2,1 goles a favor por partido (32 en 15); es el ataque más goleador de la MLS (2,4 por partido).",
   "Red Bulls en casa recibe 1,9 goles por partido (29 en 15) y perdió 3 de sus últimos 4.",
   "Miami llega con 3 victorias seguidas y Messi viene de un doblete ante Atlanta.",
   "Fuentes: tablas de local y visitante de la MLS (SoccerSTATS) y previa de Sports Mole."],
 'Portland|Charlotte':["Portland en casa: 31 goles a favor y 25 en contra en 15 partidos (3,7 goles por partido).",
   "Charlotte fuera: 24 a favor y 29 en contra en 15 partidos.",
   "Ojo: Portland suma 4 partidos sin ganar y no marcó en 2 de los últimos 3; Charlotte ganó los 2 duelos previos.",
   "Fuentes: tablas de local y visitante de la MLS (SoccerSTATS) y ficha de Fútbol Total."],
 'DC United|Cincinnati':["Cincinnati fuera: 24 a favor y 41 en contra en 15 partidos (2,7 goles recibidos por partido).",
   "Cincinnati suma 59 goles a favor y 70 en contra en la temporada; D.C. United recibió 51.",
   "Las casas de apuestas ponen la línea de goles en 3.",
   "Fuentes: tablas de local y visitante de la MLS (SoccerSTATS) y Doc's Sports."],
 'Chapecoense|Fluminense':["Chapecoense en casa recibe 2,4 goles por partido (33 en 14).",
   "Chapecoense es 20.ª con 18 puntos y 3 derrotas seguidas; Fluminense 5.º con 51 puntos, en pelea por la Libertadores.",
   "Fluminense fuera: 1,3 goles a favor y 1,5 en contra por partido (15 partidos).",
   "Fuentes: tabla del Brasileirão 2026 (local y visitante) y Valor Final."],
}

# ---- Domingo 25-oct-2026 (rutina diaria, sellado 05:40 ECU) ----
# LINK: previa o ficha real de cada partido (titular en español, medio y enlace). Donde no se halló una previa individual verificada,
# se enlaza la página real y abierta de la agenda/fecha de su liga (Fútbol Total, Football Web Pages, Ligue 1, sport-flash, VAVEL, Primicias).
_FT=("Agenda del domingo 25 de octubre: horarios de todos los partidos","Fútbol Total","https://futboltotal.futbol/2026-10-25")
_ESP=("LaLiga 2026-27: calendario y resultados de octubre (jornada 10)","Football Web Pages","https://www.footballwebpages.co.uk/spanish-la-liga/fixtures-results")
_GER=("Bundesliga 2026-27: calendario y resultados de octubre (jornada 7)","Football Web Pages","https://www.footballwebpages.co.uk/german-bundesliga/fixtures-results/october")
_NED=("Eredivisie 2026-27: calendario y resultados de octubre (jornada 10)","Football Web Pages","https://www.footballwebpages.co.uk/dutch-eredivisie/fixtures-results/october")
_FRA=("Ligue 1: programación de la jornada 8","Ligue 1 (LFP)","https://ligue1.com/en/articles/l1_article_5797-programmations-tv-j6-j7-et-j8-l1-2627")
_MEX=("Liga MX: los partidos del domingo 25 de octubre (jornada 14 del Apertura 2026)","sport-flash","https://www.sport-flash.com/sports/football/mx/calendar/2026-10-25/liga-mx-apertura-2026")
_USA=("MLS 2026: calendario del domingo 25 de octubre","VAVEL","https://www.vavel.com/en-us/data/mls/fixtures/")
_ECU=("LigaPro: horarios de la fecha 4 de la fase final","Primicias","https://www.primicias.ec/deportes/donde-ver-fecha/teleamazonas-fechas-partidos-horarios-fecha4-hexagonal-cuadrangular-ver-tv-135546/")
_LIGA={'ENG':_FT,'ITA':_FT,'COL':_FT,'ARG':_FT,'ESP':_ESP,'GER':_GER,'NED':_NED,'FRA':_FRA,'MEX':_MEX,'USA':_USA,'ECU':_ECU}
LINK={f"{p['local']}|{p['visita']}":_LIGA.get(p['liga'],_FT) for p in _P if not p.get('sin')}
LINK.update({
 'Hoffenheim|Bayer Leverkusen':("Hoffenheim vs Bayer Leverkusen: forma, tabla e historial de la jornada 7","On Tour Football","https://ontourfootball.com/fixtures/1899-hoffenheim-vs-bayer-leverkusen-2026-10-25"),
 'Barcelona|Real Madrid':("Confirman la hora y dónde ver el Clásico Barcelona-Real Madrid","Excélsior","https://www.excelsior.com.mx/deportes/confirman-hora-y-donde-ver-clasico-barcelona-real-madrid"),
 'Sparta Rotterdam|Ajax':("Sparta Rotterdam vs Ajax: ficha del partido de la jornada 10","Fútbol Total","https://futboltotal.futbol/partido/sparta-rotterdam-vs-ajax-eredivisie-2026-10-25"),
 'Aucas|Barcelona SC':("Duelo de necesitados: Aucas recibe a Barcelona SC en la fecha 4 del hexagonal por el título","El Universo","https://www.eluniverso.com/deportes/campeonato-ecuatoriano/duelo-de-necesitados-aucas-recibe-a-barcelona-sc-en-la-fecha-4-del-hexagonal-por-el-titulo-de-la-liga-pro-nota/"),
})
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Barcelona|Real Madrid','Aucas|Barcelona SC','Crystal Palace|Newcastle United','Independiente|Boca Juniors']
COL.update({'Fortuna Sittard':'#f6d11b','Excelsior':'#d0021b','Inter':'#0b3d91','Fiorentina':'#5b2a86','Athletic Club':'#d0021b','Getafe':'#1d4fa0',
 'PSV':'#d0021b','Feyenoord':'#c8102e','NEC':'#c8102e','FC Groningen':'#00843d','Liverpool':'#c8102e','Brighton & Hove Albion':'#0057b8',
 'Manchester United':'#da291c','AFC Bournemouth':'#b50e12','Hull City':'#f5a12d','Brentford':'#e30613','Newcastle United':'#1a1f3a',
 'Genoa':'#a6192e','Venezia':'#111111','Frosinone':'#f6d11b','Monaco':'#e30613','Lille':'#c8102e','Hoffenheim':'#1961b5','Bayer Leverkusen':'#e32221',
 'Celta Vigo':'#8ac3ee','Real Betis':'#00954c','Sparta Rotterdam':'#d0021b','Ajax':'#d2122e','Auxerre':'#ffffff','Le Mans':'#c8102e',
 'Toulouse':'#5b2a86','Troyes':'#1d4fa0','Rennes':'#d0021b','Angers':'#111111','Lorient':'#f58220','Marseille':'#2faee0','Le Havre':'#5aa0d6',
 'Sunderland':'#eb172b','Leeds United':'#ffffff','SC Freiburg':'#d0021b','Bayern Munich':'#dc052d','Leones del Norte':'#0b2a52','Libertad':'#f6d11b',
 'Lecce':'#f6d11b','Juventus':'#111111','Real Sociedad':'#0067b1','Aldosivi':'#00843d','Belgrano':'#6cc4ec','AZ':'#d0021b','FC Twente':'#e30613',
 'Fortaleza':'#c8102e','Deportivo Cali':'#00843d','Emelec':'#1d4fa0','Guayaquil City':'#6cc4ec','Udinese':'#111111','Barcelona':'#a50044',
 'Real Madrid':'#f4f4f4','Independiente':'#d0021b','Boca Juniors':'#0b3d91','Alianza (ex Alianza Petrolera)':'#f6d11b',
 'Internacional de Bogotá (ex La Equidad)':'#c8102e','Aucas':'#d0021b','Barcelona SC':'#f7c600','River Plate':'#ffffff','Racing Club':'#6cc4ec',
 'Atlas':'#c8102e','Puebla':'#1d4fa0','Atlético Nacional':'#00843d','Independiente Medellín':'#c8102e','Central Cordoba SdE':'#111111',
 'Velez Sarsfield':'#1d4fa0','Barracas Central':'#d0021b','Estudiantes Rio Cuarto':'#ffffff','America':'#f6d11b','Pachuca':'#1c3e72',
 'Queretaro':'#1d4fa0','Cruz Azul':'#1d5fb8','Los Angeles FC':'#111111','LA Galaxy':'#00245d','Tijuana':'#c8102e','Santos Laguna':'#00704a'})
# Aciertos de ayer (sábado 24): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("Augsburg vs Union Berlin","1-1","93,2 % · partido del día","colombia.com","https://www.colombia.com/futbol/alemania/bundesliga/resultados"),
 ("FC Utrecht vs PEC Zwolle","1-1","93,0 %","Sporza","https://sporza.be/nl/sport/voetbal/~3338962/"),
 ("Portland vs Charlotte","3-2","90,6 %","Fútbol Total","https://futboltotal.futbol/partido/portland-timbers-vs-charlotte-mls-2026-10-25"),
 ("Mainz vs Werder Bremen","2-3","88,7 %","colombia.com","https://www.colombia.com/futbol/alemania/bundesliga/resultados"),
 ("ADO Den Haag vs Heerenveen","2-3","88,5 %","Sporza","https://sporza.be/nl/sport/voetbal/~3338922/"),
 ("RB Leipzig vs Elversberg","4-0","87,4 %","colombia.com","https://www.colombia.com/futbol/alemania/bundesliga/resultados"),
 ("Willem II vs Cambuur","1-6","81,0 %","Sporza","https://sporza.be/nl/sport/voetbal/~3338861/"),
 ("Napoli vs Roma","3-3","66,9 %","Fútbol Total","https://futboltotal.futbol/partido/napoli-vs-as-roma-serie-a-2026-10-24"),
 ("Orense vs Delfín","4-0","69,7 %","El Universo","https://www.eluniverso.com/deportes/campeonato-ecuatoriano/orense-golea-4-0-a-delfin-y-lo-supera-en-la-tabla-de-descenso-de-la-liga-ecuabet-2026-nota/"),
]
LLEGAN={
 'Hoffenheim|Bayer Leverkusen':["Bayer Leverkusen ganó sus últimos 5 partidos (2-0 en Grecia ante OFI el jueves, 2-1 a Friburgo el domingo 18) y es 4.º con 13 puntos.",
   "Leverkusen fuera de casa: 8 goles a favor y 8 en contra en 3 partidos (5,3 goles por partido en sus visitas).",
   "Hoffenheim en casa: 6 a favor y 7 en contra en 3 partidos; viene de golear 3-0 a Lyon el jueves.",
   "Fuentes: tabla de la Bundesliga 2026-27 (Sports Mole y Football Web Pages, partido a partido) y On Tour Football."],
 'Sparta Rotterdam|Ajax':["Ajax fuera de casa: 16 goles a favor y solo 3 en contra en 4 partidos.",
   "Sparta en casa recibe 2,4 goles por partido (12 en 5).",
   "Fuentes: tabla de la Eredivisie 2026-27 (Sports Mole y Football Web Pages, partido a partido) y ficha de Fútbol Total."],
 'Barcelona|Real Madrid':["Barcelona en casa: 17 goles a favor y 4 en contra en 4 partidos de LaLiga.",
   "Real Madrid fuera: 6 a favor y 6 en contra en 4 partidos.",
   "Primer Clásico de la temporada 2026-27, jornada 10, en el Spotify Camp Nou.",
   "Fuentes: tabla de LaLiga 2026-27 (Football Web Pages, partido a partido) y Excélsior."],
}

# ---- Domingo 25-oct, 07:40 ECU: referencia = partidos de SportyTrader (data/2026-10-25/sportytrader.json) ----
_ST=_j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'../data/2026-10-25/sportytrader.json'),encoding='utf-8'))['partidos'] if _o.path.exists(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'../data/2026-10-25/sportytrader.json')) else []
_PI={f"{p['local']}|{p['visita']}":p for p in _P if not p.get('sin')}
if _ST and all(k in _PI for k in _ST):  # solo el día de esa lista (25-oct)
    PRED=[k for k in sorted(_ST,key=lambda k:-_PI[k]['over15']) if k in _PI and round(_PI[k]['over15'],1)>=79.5]
    DEST=['Hoffenheim|Bayer Leverkusen','Sparta Rotterdam|Ajax','PSV|Feyenoord','Barcelona|Real Madrid','Manchester United|AFC Bournemouth']
    COL.update({'Tolima':'#7a1230','Pasto':'#c8102e'})
    LINK.setdefault('Tolima|Pasto',("Liga BetPlay: agenda del domingo 25 de octubre","Fútbol Total","https://futboltotal.futbol/2026-10-25"))
    LINK.update({
     'Hoffenheim|Bayer Leverkusen':("Hoffenheim vs Leverkusen: tabla, forma e historial","On Tour Football","https://ontourfootball.com/fixtures/1899-hoffenheim-vs-bayer-leverkusen-2026-10-25"),
     'Sparta Rotterdam|Ajax':("Sparta vs Ajax: ficha y forma de la jornada 10","Fútbol Total","https://futboltotal.futbol/partido/sparta-rotterdam-vs-ajax-eredivisie-2026-10-25"),
     'PSV|Feyenoord':("PSV vs Feyenoord: ficha y forma del clásico neerlandés","Fútbol Total","https://futboltotal.futbol/partido/psv-eindhoven-vs-feyenoord-eredivisie-2026-10-25"),
     'Manchester United|AFC Bournemouth':("Manchester United vs Bournemouth: bajas y previa de la jornada 8","Football Dream","https://www.footballdream.in/blog/manchester-united-vs-afc-bournemouth-gw8-premier-league-2026-27"),
    })
    LLEGAN={
     'Hoffenheim|Bayer Leverkusen':["Leverkusen fuera: 8 goles a favor y 8 en contra en 3 partidos (5,3 goles por partido en sus visitas).",
       "Hoffenheim en casa: 6 a favor y 7 en contra en 3 partidos; viene de golear 3-0 al Lyon.",
       "Leverkusen ganó sus últimos 5 partidos y es 4.º con 13 puntos; Hoffenheim es 14.º con 6.",
       "Fuentes: tabla de la Bundesliga 2026-27 (local y visitante, partido a partido) y On Tour Football."],
     'Sparta Rotterdam|Ajax':["Ajax fuera: 16 goles a favor y 3 en contra en 4 partidos (4 por partido).",
       "Sparta en casa: 8 a favor y 12 en contra en 5 partidos.",
       "Ajax ganó 2-5 en Groningen y 2-0 al Atalanta; Sparta viene de 3-2 y 3-3.",
       "Fuentes: tabla de la Eredivisie 2026-27 (local y visitante) y Fútbol Total."],
     'PSV|Feyenoord':["PSV en casa: 13 a favor y 4 en contra en 4 partidos.",
       "Feyenoord fuera: 20 a favor y 6 en contra en 5 partidos; ganó 4 de sus últimos 5.",
       "PSV perdió 2 de sus últimos 3 (1-2 en ADO Den Haag y 0-1 con Leipzig).",
       "Fuentes: tabla de la Eredivisie 2026-27 (local y visitante) y Fútbol Total."],
     'Barcelona|Real Madrid':["Barcelona en casa: 17 goles a favor y 4 en contra en 4 partidos.",
       "Real Madrid fuera: 6 a favor y 6 en contra en 4 partidos.",
       "El clásico fue declarado de alto riesgo; el modelo no incluye bajas ni contexto.",
       "Fuentes: tabla de LaLiga 2026-27 (local y visitante) y Emisoras Unidas."],
     'Manchester United|AFC Bournemouth':["United en casa: 6 a favor y 4 en contra en 3 partidos; Bournemouth fuera: 4 a favor y 9 en contra en 3.",
       "Bajas de United: Šeško y Mainoo; Rashford y Lisandro Martínez en duda (lista oficial del 23-oct).",
       "United lleva 4 empates en sus últimos 5; Bournemouth ganó 2-0 al Sunderland.",
       "Fuentes: tabla de la Premier League 2026-27 (local y visitante) y Football Dream."],
    }

# ---- Lunes 26-oct-2026 (rutina diaria, sellado 05:41 ECU) ----
# LINK: previa o ficha real de cada partido (titular en español, medio y enlace). Donde no se halló una previa individual verificada,
# se enlaza la programación real del lunes 26 (Fútbol Peruano / Líbero, hora de Perú = Ecuador).
_FP=("Partidos que serán transmitidos en vivo por TV el lunes 26 de octubre","Fútbol Peruano","https://www.futbolperuano.com/partidos-por-tv/noticias/programacion-de-partidos-por-tv-del-lunes-26-de-octubre-608796")
_LB=("Partidos de hoy, lunes 26 de octubre: programación, horarios y dónde ver fútbol","Líbero","https://libero.pe/futbol-internacional/2026/10/25/partidos-de-hoy-lunes-26-de-octubre-en-vivo-horarios-donde-ver-futbol-1752300")
LINK={f"{p['local']}|{p['visita']}":(_LB if p['liga'] in ('ARG','COL') else _FP) for p in _P if not p.get('sin')}
LINK.update({
 'Sevilla|Osasuna':("Posibles alineaciones y previa fantasy del Sevilla - Osasuna","FútbolFantasy","https://www.futbolfantasy.com/laliga/noticias/153274-posibles-alineaciones-y-previa-fantasy-del-sevilla-osasuna"),
 'U. de Chile|Everton':("Universidad de Chile vs Everton: ficha de la fecha 25 de la Liga de Primera","Campeonato Chileno (ANFP)","https://www.campeonatochileno.cl/match/universidad-de-chile-everton-2026-10-26/"),
 'Coritiba|Grêmio':("Coritiba x Grêmio: dónde ver el partido de la 32.ª fecha del Brasileirão","Máquina do Esporte","https://maquinadoesporte.com.br/onde-assistir/coritiba-x-gremio-onde-assistir-ao-jogo-da-32a-rodada-do-brasileirao/"),
 'Flamengo|Atletico MG':("Flamengo x Atlético-MG: probabilidades y análisis del partido","Valor Final","https://valorfinal.com.br/brasileirao/2026/jogos/flamengo-x-atletico-mg"),
 'Jaguares de Córdoba|Llaneros':("Jaguares de Córdoba vs Llaneros: ficha de la fecha 16 del Clausura","Win Sports","https://www.winsports.co/futbol-colombiano/liga-dimayor/partidos/2026-clausura-fecha-16-jaguares-de-cordoba-vs-llaneros"),
})
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Paris Saint-Germain|Lyon','Flamengo|Atletico MG','Santa Clara|Benfica','U. de Chile|Everton']
COL.update({'Santa Clara':'#d0021b','Benfica':'#e30613','Paris Saint-Germain':'#004170','Lyon':'#ffffff','Sevilla':'#f4f4f4','Osasuna':'#d91a21',
 'U. de Chile':'#0033a0','Everton':'#1d3f8f','Union Santa Fe':'#d0021b','Estudiantes LP':'#d0021b','Coritiba':'#0b5d34','Grêmio':'#0d80bf',
 'Flamengo':'#c8102e','Atletico MG':'#111111','Jaguares de Córdoba':'#00843d','Llaneros':'#e8b400','Instituto Cordoba':'#d0021b',
 'Deportivo Riestra':'#111111','Santa Fe':'#c8102e','Bucaramanga':'#f6d11b'})
# Aciertos de ayer (domingo 25): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("Hoffenheim vs Bayer Leverkusen","3-0","96 % · partido del día","Fútbol Total","https://futboltotal.futbol/partido/1899-hoffenheim-vs-bayer-leverkusen-bundesliga-2026-10-25"),
 ("Inter vs Fiorentina","2-1","96 %","Fútbol Total","https://futboltotal.futbol/partido/inter-vs-fiorentina-serie-a-2026-10-25"),
 ("Sparta Rotterdam vs Ajax","1-2","94 %","Sporza","https://sporza.be/nl/sport/voetbal/~3338935/"),
 ("Rennes vs Strasbourg","3-0","93 %","Fútbol Total","https://futboltotal.futbol/partido/rennes-vs-strasbourg-ligue-1-2026-10-25"),
 ("NEC vs FC Groningen","2-2","92 %","Sporza","https://sporza.be/nl/sport/voetbal/~3338893/"),
 ("Barcelona vs Real Madrid","1-2","90 %","Líbero","https://libero.pe/futbol-internacional/liga-espanola/2026/10/25/partido-de-barcelona-vs-real-madrid-link-gratis-en-vivo-en-directo-online-mirar-clasico-espanol-1714125"),
 ("Marseille vs Le Havre","4-3","85 %","Fútbol Total","https://futboltotal.futbol/partido/marseille-vs-le-havre-ligue-1-2026-10-25"),
 ("Atalanta vs Frosinone","4-4","77 %","Fútbol Total","https://futboltotal.futbol/partido/atalanta-vs-frosinone-serie-a-2026-10-25"),
]
LLEGAN={
 'Sevilla|Osasuna':["Osasuna fuera de casa: 6 goles a favor y 15 en contra en 4 partidos de LaLiga (5,3 goles por partido en sus visitas).",
   "Sevilla en casa: 5 a favor y 7 en contra en 4 partidos; sumó 1 punto de los últimos 9 (derrotas con Barcelona y 4-1 en el Bernabéu, 3-3 en Levante).",
   "Osasuna debutó con Jagoba Arrasate ganando 2-0 al Racing; bajas de Del Castillo, Herrando y Aimar Oroz. En el Sevilla no están Sierra, Guridi ni Marcao.",
   "Fuentes: tabla de LaLiga 2026-27 (local y visitante, partido a partido), Fútbol Total y FútbolFantasy."],
}

# ---- Martes 27-oct-2026 (rutina diaria, sellado 05:39 ECU) ----
# LINK: ficha/previa real de cada partido (Fútbol Total) y, para Sassuolo–Lazio y Colombia, la agenda real del martes 27 de Líbero (hora de Perú = Ecuador).
_LB=("Partidos de hoy, martes 27 de octubre: quiénes juegan por Liga 1, Serie A, EFL Cup y más","Líbero","https://libero.pe/futbol-internacional/2026/10/26/partidos-de-hoy-martes-27-de-octubre-quienes-juegan-liga-1-serie-efl-cup-2512848")
LINK={f"{p['local']}|{p['visita']}":_LB for p in _P if not p.get('sin')}
LINK.update({
 'Torino|Como':("Torino vs Como: ficha, forma y antecedentes de la jornada 9 de la Serie A","Fútbol Total","https://futboltotal.futbol/partido/torino-vs-como-serie-a-2026-10-27"),
 'Roma|Cagliari':("Roma vs Cagliari: ficha y forma de ambos en la jornada 9 de la Serie A","Fútbol Total","https://futboltotal.futbol/partido/as-roma-vs-cagliari-serie-a-2026-10-27"),
 'Argentinos Juniors|Independiente Rivadavia':("Argentinos vs Independiente Rivadavia: ficha de la fecha 14 del Clausura","Fútbol Total","https://futboltotal.futbol/partido/argentinos-jrs-vs-independ-rivadavia-liga-profesional-argentina-2026-10-27"),
})
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Roma|Cagliari','Sassuolo|Lazio','Argentinos Juniors|Independiente Rivadavia','Boyacá Chicó|Junior']
# Aciertos de ayer (lunes 26): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("Sevilla vs Osasuna","2-0","87 % · partido del día","Fútbol Total","https://futboltotal.futbol/partido/sevilla-vs-osasuna-laliga-1570431"),
 ("U. de Chile vs Everton","4-1","78 %","Cooperativa","https://www.cooperativa.cl/noticias/deportes/futbol/liga-de-primera/la-u-goleo-a-everton-para-acortar-distancia-con-el-lider-y-llegar/2026-10-26/200238.html"),
 ("Paris Saint-Germain vs Lyon","2-0","77 %","Foot Mercato","https://www.footmercato.net/live/7347100937878128418-paris-saint-germain-vs-lyon"),
 ("Santa Clara vs Benfica","1-2","77 %","Executive Digest","https://executivedigest.sapo.pt/i-liga-benfica-da-a-volta-ao-resultado-e-vence-na-visita-ao-santa-clara/"),
 ("Union Santa Fe vs Estudiantes LP","3-1","73 %","El Litoral","https://www.ellitoral.com/actualidad-tatengue/union-estudiantes-plata-victoria-tabla-posiciones-liga-profesional-fecha-14_0_tXCdklXTpN.html"),
 ("Santa Fe vs Bucaramanga","2-1","71 %","El Espectador","https://www.elespectador.com/deportes/futbol-colombiano/santa-fe/santa-fe-vencio-2-1-a-bucaramanga/"),
 ("Flamengo vs Atletico MG","3-2","71 %","Metrópoles","https://www.metropoles.com/esportes/brasileirao-flamengo-vence-atletico-mg-e-retoma-a-lideranca-no-maracana"),
]
LLEGAN={
 'Torino|Como':["Como de visita: 10 goles a favor y 6 en contra en 5 partidos de Serie A (3,2 goles por partido en sus salidas).",
   "Torino en casa: 6 a favor y 7 en contra en 4 partidos (3,25 goles por partido); ganó sus últimos 3 de liga (2-1 Udinese, 3-0 en Parma, 3-2 Monza).",
   "Los dos últimos Torino–Como de liga tuvieron goleada: 1-5 en Turín (nov-2025) y 6-0 en Como (ene-2026).",
   "Fuentes: tabla de la Serie A 2026-27 (local y visitante, partido a partido) y Fútbol Total."],
}

# ---- Miércoles 28-oct-2026 (rutina diaria, sellado 05:39 ECU) ----
# LINK: ficha real de Fútbol Total (hora, forma, tabla) para los partidos de Over 1.5 de 80 % o más de la Serie A; para el resto,
# la agenda real del miércoles 28 de Líbero (hora de Perú = Ecuador). U. Católica–Audax (Chile) quedó fuera: suspendido el 22-oct.
_LB=("Partidos de hoy, miércoles 28 de octubre: horarios y dónde ver Serie A, Brasileirão, Liga BetPlay y más","Líbero","https://libero.pe/futbol-internacional/2026/10/27/partidos-de-hoy-miercoles-28-de-octubre-en-vivo-horarios-donde-ver-futbol-liverpool-vs-chelsea-cienciano-vs-atletico-grau-1562922")
LINK={f"{p['local']}|{p['visita']}":_LB for p in _P if not p.get('sin')}
LINK.update({
 'Parma|Udinese':("Parma vs Udinese: ficha, forma y antecedentes de la jornada 9 de la Serie A","Fútbol Total","https://futboltotal.futbol/partido/parma-vs-udinese-serie-a-2026-10-28"),
 'Monza|Napoli':("Monza vs Napoli: ficha, forma y antecedentes de la jornada 9 de la Serie A","Fútbol Total","https://futboltotal.futbol/partido/monza-vs-napoli-serie-a-2026-10-28"),
 'Venezia|Inter':("Venezia vs Inter: el colista recibe al líder en la jornada 9 de la Serie A","Fútbol Total","https://futboltotal.futbol/partido/venezia-vs-inter-serie-a-2026-10-28"),
})
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Venezia|Inter','Genoa|Juventus','AC Milan|Bologna','Santos|Palmeiras']
# ACIERTOS: se mantiene la lista del lunes 26 (última jornada publicada; el martes 27 fue día interno y no se publicó).
LLEGAN={
 'Parma|Udinese':["Udinese de visita: 7 goles a favor y 9 en contra en 3 partidos de Serie A (5,3 goles por partido en sus salidas).",
   "Parma en casa: 3 a favor y 6 en contra en 4 partidos; perdió 3 de sus últimos 4 de liga (0-3 Torino, 0-3 en Inter, 1-2 en Lazio).",
   "Duelo de colistas: Parma 19.º y Udinese 17.º, ambos con 4 puntos; Udinese perdió sus últimos 4 de liga.",
   "Fuentes: tabla de la Serie A 2026-27 (local y visitante, partido a partido) y Fútbol Total."],
 'Monza|Napoli':["Monza en casa: 8 goles a favor y 4 en contra en 3 partidos (4 goles por partido); viene de 4-0 a Cagliari y 2-3 en Turín.",
   "Napoli llega con 3-3 ante Roma y 4-3 ante Bodø/Glimt en Champions: 13 goles en sus últimos 2 partidos.",
   "Fuentes: tabla de la Serie A 2026-27 (local y visitante, partido a partido) y Fútbol Total."],
}

# ---- Viernes 30-oct-2026 (rutina recuperada por el refresco de las 16:12 ECU, sellado 16:29 ECU; solo Argentina, fecha 15) ----
# LINK: ficha real de Fútbol Total de cada partido (hora UTC-5 = Ecuador). Las de 19:15 llevan 2026-10-31 en la URL porque en Madrid ya es sábado.
LINK={
 'Huracan|Tigre':("Huracán vs Tigre: ficha de la fecha 15 del Clausura","Fútbol Total","https://futboltotal.futbol/partido/huracan-vs-tigre-liga-profesional-argentina-2026-10-30"),
 'Estudiantes Rio Cuarto|Gimnasia LP':("Estudiantes de Río Cuarto vs Gimnasia LP: ficha de la fecha 15 del Clausura","Fútbol Total","https://futboltotal.futbol/partido/estudiantes-de-rio-cuarto-vs-gimnasia-lp-liga-profesional-argentina-2026-10-30"),
 'Racing Club|Aldosivi':("Racing vs Aldosivi: ficha de la fecha 15 del Clausura","Fútbol Total","https://futboltotal.futbol/partido/racing-club-vs-aldosivi-liga-profesional-argentina-2026-10-31"),
 'Sarmiento|Rosario Central':("Sarmiento vs Rosario Central: ficha de la fecha 15 del Clausura","Fútbol Total","https://futboltotal.futbol/partido/sarmiento-junin-vs-rosario-central-liga-profesional-argentina-2026-10-31"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Racing Club|Aldosivi','Sarmiento|Rosario Central','Huracan|Tigre','Estudiantes Rio Cuarto|Gimnasia LP']
# ACIERTOS: se mantiene la lista del lunes 26 (la auditoría del 28 está pendiente; el 29 no hubo pronósticos).
LLEGAN={
 'Racing Club|Aldosivi':["Racing en casa: 9 goles a favor y 12 en contra en 8 partidos del Clausura (2,6 goles por partido).",
   "Aldosivi fuera: 7 a favor y 13 en contra en 7 partidos (2,9 goles por partido en sus salidas).",
   "Fuente: tabla del Clausura 2026 de local y visitante, partido a partido (fechas 1 a 14)."],
 'Sarmiento|Rosario Central':["Sarmiento en casa: 11 goles a favor y 7 en contra en 7 partidos.",
   "Rosario Central fuera: 10 a favor y 7 en contra en 7 partidos (2,4 goles por partido).",
   "Fuente: tabla del Clausura 2026 de local y visitante, partido a partido (fechas 1 a 14)."],
}

# ---- Sábado 31-oct-2026 (rutina diaria, sellado 05:52 ECU) ----
# LINK: previa real de cada partido de Over 1.5 de 80 % o más (data/2026-10-31/noticias.json tiene la noticia con hechos);
# para el resto, la agenda real del sábado 31 de Líbero (hora de Perú = Ecuador) o la de la fecha 5 de LigaPro de El Mercurio.
_LB=("Partidos de hoy, sábado 31 de octubre: quiénes juegan por Liga 1, LaLiga, Bundesliga y más","Líbero","https://libero.pe/futbol-internacional/2026/10/30/partidos-de-hoy-sabado-31-de-octubre-quienes-juegan-liga-1-laliga-bundesliga-2342580")
_EM=("Así se jugará la fecha 5 de la fase final de LigaPro","El Mercurio","https://www.elmercurio.com.ec/deportes/2026/10/30/fecha-5-ligapro-hexagonales-cuadrangular-partidos/")
LINK={f"{p['local']}|{p['visita']}":(_EM if p['liga']=='ECU' else _LB) for p in _P if not p.get('sin')}
LINK.update({
 'Chelsea|Manchester United':('Chelsea vs Manchester United, previa de la jornada 9: bajas, once probable y claves FPL','Football Dream','https://www.footballdream.in/blog/chelsea-vs-manchester-united-gw9-premier-league-2026-27'),
 'Levante|Atletico Madrid':('Levante vs Atlético de Madrid, previa jornada 11: once probable, forma y pronóstico','Football Dream','https://www.footballdream.in/blog/levante-vs-atletico-madrid-matchday-11-la-liga-2026-27'),
 'Bologna|Monza':('Bologna vs Monza: ficha, forma y tabla antes del partido','Fútbol Total','https://futboltotal.futbol/partido/bologna-vs-monza-serie-a-2026-10-31'),
 'Manchester City|Brighton & Hove Albion':('Manchester City vs Brighton & Hove Albion, previa de la jornada 9: bajas, once probable y claves FPL','Football Dream','https://www.footballdream.in/blog/manchester-city-vs-brighton-gw9-premier-league-2026-27'),
 'Hull City|Ipswich Town':('Hull City vs Ipswich Town, previa de la jornada 9: bajas, once probable y claves FPL','Football Dream','https://www.footballdream.in/blog/hull-city-vs-ipswich-town-gw9-premier-league-2026-27'),
 'Coventry City|Sunderland':('Coventry City vs Sunderland, previa de la jornada 9: bajas, once probable y claves FPL','Football Dream','https://www.footballdream.in/blog/coventry-city-vs-sunderland-gw9-premier-league-2026-27'),
 'Moreirense|Estrela Amadora':('Moreirense vs Estrela Amadora: ficha, forma y tabla antes del partido','Fútbol Total','https://futboltotal.futbol/partido/moreirense-vs-estrela-primeira-liga-2026-10-31'),
 'AC Milan|Inter':('AC Milan vs Inter: ficha, forma y tabla antes del partido','Fútbol Total','https://futboltotal.futbol/partido/ac-milan-vs-inter-serie-a-2026-10-31'),
 'Troyes|Le Mans':('Troyes vs Le Mans: ficha, forma y tabla antes del partido','Fútbol Total','https://futboltotal.futbol/partido/estac-troyes-vs-le-mans-ligue-1-2026-10-31'),
 'Barcelona|Alaves':('Barcelona vs Alavés, previa jornada 11: once probable, forma y pronóstico','Football Dream','https://www.footballdream.in/blog/barcelona-vs-alaves-matchday-11-la-liga-2026-27'),
 'Cambuur|Go Ahead Eagles':('Cambuur vs Go Ahead Eagles: ficha, forma y tabla antes del partido','Fútbol Total','https://futboltotal.futbol/partido/cambuur-vs-go-ahead-eagles-eredivisie-2026-10-31'),
 'Ajax|AZ':('Ajax vs AZ: ficha, forma y tabla antes del partido','Fútbol Total','https://futboltotal.futbol/partido/ajax-vs-az-alkmaar-eredivisie-2026-10-31'),
 'PSV|Willem II':('PSV vs Willem II: ficha, forma y tabla antes del partido','Fútbol Total','https://futboltotal.futbol/partido/psv-eindhoven-vs-willem-ii-eredivisie-2026-10-31'),
 'Heerenveen|NEC':('Heerenveen vs NEC Nijmegen – Eredivisie, jornada 11 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/heerenveen-vs-nec-nijmegen-eredivisie-2026-10-31'),
 'Feyenoord|Fortuna Sittard':('Feyenoord vs Fortuna Sittard – Eredivisie, jornada 11 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/feyenoord-vs-fortuna-sittard-eredivisie-2026-10-31'),
 'Bayern Munich|Borussia Dortmund':('FC Bayern Múnich – Borussia Dortmund, 31-10-2026 (página de jornada)','FC Bayern (web oficial)','https://fcbayern.com/en/matches/profis/bundesliga/2026-2027/fc-bayern-muenchen-borussia-dortmund-31-10-2026/matchday'),
 'Werder Bremen|Hoffenheim':('Werder Bremen vs Hoffenheim – Bundesliga, jornada 8 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/werder-bremen-vs-1899-hoffenheim-bundesliga-2026-10-31'),
 'Schalke 04|RB Leipzig':('Pronóstico FC Schalke 04 vs RB Leipzig – Bundesliga, jornada 8','Foresportia','https://www.foresportia.com/en/prediction/bundesliga/fc-schalke-04-rb-leipzig-2026-10-31/'),
 'Borussia Monchengladbach|SC Paderborn':('Pronóstico Borussia Mönchengladbach vs SC Paderborn 07 – Bundesliga, jornada 8','Foresportia','https://www.foresportia.com/en/prediction/bundesliga/borussia-monchengladbach-sc-paderborn-07-2026-10-31/'),
 'Bayer Leverkusen|VfB Stuttgart':('Bayer Leverkusen vs VfB Stuttgart – Bundesliga, jornada 8 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/bayer-leverkusen-vs-vfb-stuttgart-bundesliga-2026-10-31'),
 'Augsburg|SC Freiburg':('FC Augsburg vs SC Freiburg – Bundesliga, jornada 8 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/fc-augsburg-vs-sc-freiburg-bundesliga-2026-10-31'),
 'Charlotte|Orlando City':('Charlotte F.C. vs Orlando City S.C.: MLS 2026, Jornada 33 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/charlotte-fc-vs-orlando-city-sc-mls-2026-10-31'),
 'Columbus Crew|DC United':('Columbus Crew vs D.C. United: MLS 2026, Jornada 33 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/columbus-crew-vs-dc-united-mls-2026-10-31'),
 'New York City|CF Montreal':('New York City F.C. vs C.F. Montréal: MLS 2026, Jornada 33 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/new-york-city-fc-vs-cf-montreal-mls-2026-10-31'),
 'Cincinnati|Philadelphia':('FC Cincinnati vs Philadelphia Union: alineaciones probables y bajas (MLS, fecha 33)','Starting11','https://starting11.com/fixtures/fc-cincinnati-vs-philadelphia-union'),
 'Sporting KC|Dallas':('Sporting Kansas City vs F.C. Dallas: MLS 2026, Jornada 33 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/sporting-kansas-city-vs-fc-dallas-mls-2026-10-31'),
 'St. Louis City|San Diego':('St. Louis City S.C. vs San Diego F.C.: MLS 2026, Jornada 33 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/st-louis-city-sc-vs-san-diego-fc-mls-2026-10-31'),
 'Alianza Atlético|Juan Pablo II':('Alianza Atlético vs Juan Pablo II College: alineaciones probables (Liga 1, fecha 15)','Starting11','https://starting11.com/fixtures/alianza-atletico-vs-juan-pablo-ii-college'),
 'LA Galaxy|Austin':('Los Angeles Galaxy vs Austin F.C.: MLS 2026, Jornada 33 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/los-angeles-galaxy-vs-austin-fc-mls-2026-10-31'),
 'SJ Earthquakes|Real Salt Lake':('San Jose Earthquakes vs Real Salt Lake: MLS 2026, Jornada 33 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/san-jose-earthquakes-vs-real-salt-lake-mls-2026-10-31'),
 'Pachuca|Tigres UANL':('Pachuca vs Tigres UANL: Liga MX Apertura 2026, Jornada 15 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/pachuca-vs-tigres-uanl-liga-mx-2026-11-01'),
 'Monterrey|Tijuana':('Monterrey vs Tijuana EN VIVO: Dónde ver en TV, online y hora Jornada 15 Liga MX Apertura 2026','Fox Sports México','https://www.foxsports.com.mx/2026/10/27/monterrey-vs-tijuana-en-vivo-donde-ver-en-tv-online-y-hora-jornada-15-liga-mx-apertura-2026/'),
 'Colorado Rapids|Chicago Fire':('Colorado Rapids vs Chicago Fire F.C.: MLS 2026, Jornada 33 (ficha previa)','Fútbol Total','https://futboltotal.futbol/partido/colorado-rapids-vs-chicago-fire-mls-2026-11-01'),
 'Macará|Barcelona SC':("Macará busca afianzar el vicecampeonato","Prensa Mercosur","https://prensamercosur.org/2026/10/28/macara-busca-afianzar-el-vicecampeonato/"),
})
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['AC Milan|Inter','Bayern Munich|Borussia Dortmund','Macará|Barcelona SC','Emelec|Leones del Norte']
COL.update({'Estoril':'#ffe600','Estrela Amadora':'#d0021b','FC Porto':'#1d4fa0','Go Ahead Eagles':'#c8102e','Juan Pablo II':'#0b2a8a','Moreirense':'#0b7a3b','Nublense':'#c8102e','OHiggins':'#0aa0e0','Cambuur':'#f6d11b'})
# Aciertos de ayer (viernes 30) y del miércoles 28 (auditado hoy): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("Racing Club vs Aldosivi","2-1","73 % · partido del día (vie 30)","GidStats","https://gidstats.com/football/argentina/2026-10-30-1493224-racing-club-vs-aldosivi/"),
 ("Sarmiento vs Rosario Central","1-2","70 % · vie 30","La Nación","https://www.lanacion.com.ar/deportes/canchallena/rosario-central-vencio-por-2-1-a-sarmiento-por-el-torneo-clausura-2026-nid30102026/"),
 ("Monza vs Napoli","1-4","83 % · mié 28","Football Italia","https://football-italia.net/serie-a-liveblog-9-inter-milan-juventus-napoli/"),
 ("Venezia vs Inter","0-2","81 % · mié 28","Yahoo Sports","https://sports.yahoo.com/articles/inter-leave-again-serie-bologna-194256785.html"),
 ("Internacional de Bogotá vs Independiente Medellín","3-1","80 % · mié 28","Infobae","https://www.infobae.com/colombia/deportes/2026/10/29/asi-quedo-la-tabla-de-posiciones-de-la-liga-betplay-2026-ii-tras-la-victoria-de-once-caldas-hubo-cambios-en-el-grupo-de-los-ocho/"),
 ("AC Milan vs Bologna","2-4","77 % · mié 28","Yahoo Sports","https://sports.yahoo.com/articles/inter-leave-again-serie-bologna-194256785.html"),
 ("Bahia vs São Paulo","3-2","70 % · mié 28","Muita Informação","https://muitainformacao.com.br/esporte/bahia-vence-sao-paulo-fluminense-vira-sobre-inter-e-palmeiras-tropeca/"),
]
LLEGAN={
 'Cambuur|Go Ahead Eagles':['Cambuur 10.º con 12 pts; Go Ahead Eagles 9.º con 14 pts (tras 10 jornadas).', 'Cambuur suma 5 partidos oficiales sin perder (4 de liga y 1 de Copa); Nicolas Binder marcó doblete en el 1-6 ante Willem II.', 'GAE ha marcado y encajado 23 goles en 10 jornadas (2,3 por partido en cada sentido).', 'Fuentes: Fútbol Total y FootballPredictions.com (ficha del partido, 31-oct).'],
 'Cincinnati|Philadelphia':['Philadelphia ya clasificado a playoffs (6º, 47 pts).', 'Último duelo: Philadelphia 5-0 Cincinnati (10-sep-2026).', 'Cincinnati: 66 GF y 73 GC en 32 PJ (8º, 43 pts).', 'Fuentes: Fútbol Total, Starting11 y MLSsoccer.com (31-oct).'],
 'PSV|Willem II':['PSV 3.º (20 pts); Willem II 18.º (2 pts, 32 goles en contra).', 'Willem II encadena 5 derrotas.', '15 de los últimos 20 PSV–Willem II tuvieron 3 goles o más.', 'Fuentes: Fútbol Total y FootballPredictions.com (31-oct).'],
 'Werder Bremen|Hoffenheim':['Werder 6.º (12 pts) vs Hoffenheim 10.º (9 pts).','Werder marcó 2 o más goles en sus últimos 3 de Bundesliga (2-3 en Mainz, 2-2 ante Paderborn, 2-2 en Dortmund).', 'Fuentes: Fútbol Total (ficha del partido, 31-oct).'],
}

# ---- Domingo 1-nov-2026 (rutina diaria, sellado 05:40 ECU) ----
# LINK: previa o ficha real de cada partido de Over 1.5 de 80 % o más (data/2026-11-01/noticias.json tiene la noticia con hechos) y de los destacados;
# para el resto, la agenda real del domingo 1 de Líbero (hora de Perú = Ecuador) o la de la fecha 5 de LigaPro de Teleamazonas.
_LB=("Partidos de hoy, domingo 1 de noviembre: quiénes juegan por Liga 1, Premier League, LaLiga y más","Líbero","https://libero.pe/futbol-internacional/2026/10/31/partidos-de-hoy-domingo-1-de-noviembre-quienes-juegan-liga-1-premier-league-laliga-1930618")
_TA=("Quinta fecha de la LigaPro 2026: horarios, partidos decisivos y todos los detalles de la jornada","Teleamazonas","https://www.teleamazonas.com/deportes/futbol/ligapro/quinta-fecha-ligapro-2026-horarios-partidos-131575/")
LINK={f"{p['local']}|{p['visita']}":(_TA if p['liga']=='ECU' else _LB) for p in _P if not p.get('sin')}
LINK.update({
 'FC Groningen|Sparta Rotterdam':('Groningen vs Sparta: pronóstico, noticias de los equipos y alineaciones', 'Sports Mole', 'https://www.sportsmole.co.uk/football/groningen/preview/groningen-vs-sparta-prediction-team-news-lineups_608112.html'),
 'Telstar|FC Utrecht':('Telstar vs Utrecht: pronóstico y previa del 01-11-2026', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/netherlands-eredivisie-predictions/telstar-vs-utrecht-prediction-01-11-2026/'),
 'PEC Zwolle|ADO Den Haag':('PEC Zwolle vs ADO Den Haag: pronóstico, noticias y alineaciones', 'Sports Mole', 'https://www.sportsmole.co.uk/football/pec-zwolle/preview/pec-zwolle-vs-ado-den-haag-prediction-team-news-lineups_608040.html'),
 'Excelsior|FC Twente':('Excelsior vs Twente: pronóstico y previa del 01-11-2026', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/netherlands-eredivisie-predictions/excelsior-vs-twente-prediction-01-11-2026/'),
 'Marseille|Toulouse':('Marsella vs Toulouse: pronóstico y previa del 01-11-2026', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/ligue1predictions/marseille-vs-toulouse-prediction-01-11-2026/'),
 'Strasbourg|Auxerre':('Strasbourg vs Auxerre: pronóstico y previa del 01-11-2026', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/ligue1predictions/strasbourg-vs-auxerre-prediction-01-11-2026/'),
 'Lyon|Angers':('Lyon vs Angers: pronóstico, estadísticas y cuotas', 'KickOff', 'https://www.kickoff.co.uk/french-ligue-predictions-stats-odds/olympique-lyonnais-vs-angers/'),
 'Eintracht Frankfurt|Hamburger SV':('Frankfurt vs Hamburgo: pronóstico y previa del 01-11-2026', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/bundesligapredictions/frankfurt-vs-hamburg-prediction-01-11-2026/'),
 'Union Berlin|1. FC Koln':('Union Berlin vs Köln: pronóstico, noticias y alineaciones', 'Sports Mole', 'https://www.sportsmole.co.uk/football/union-berlin/preview/union-berlin-vs-fc-koln-prediction-team-news-lineups_608118.html'),
 'Athletic Club|Real Sociedad':('Athletic Bilbao vs Real Sociedad: pronóstico y previa | 1 de noviembre de 2026', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/primeradivisionpredictions/athletic-bilbao-vs-real-sociedad-prediction-01-11-2026/'),
 'Racing Santander|Real Madrid':('Racing Santander vs Real Madrid: pronóstico y previa | 1 de noviembre de 2026', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/primeradivisionpredictions/racing-santander-vs-real-madrid-prediction-01-11-2026/'),
 'Elche|Valencia':('Previa Fantasy Jornada 11: Elche vs Valencia', 'Asesorías Fantasy', 'https://asesoriasfantasy.com/previa-fantasy-jornada-11-elche-vs-valencia/'),
 'Frosinone|Torino':('Frosinone vs Torino: pronóstico, alineaciones y noticias de los equipos', 'Sports Mole', 'https://www.sportsmole.co.uk/football/serie-a/frosinone-vs-torino_game_261405.html'),
 'Lazio|Cagliari':('Lazio vs Cagliari: pronóstico, alineaciones y noticias de los equipos', 'Sports Mole', 'https://www.sportsmole.co.uk/football/serie-a/lazio-vs-cagliari_game_261404.html'),
 'Lecce|Genoa':('Lecce vs Genoa: ficha, previa y estadísticas del partido', 'Futbol Total', 'https://futboltotal.futbol/partido/lecce-vs-genoa-serie-a-2026-11-01'),
 'Huachipato|La Serena':('Huachipato vs La Serena: ficha y datos del partido (fecha 26)', 'FotMob', 'https://www.fotmob.com/livescores/3558905/matchfacts/huachipato-vs-la-serena'),
 'Cobresal|Everton':('Cobresal vs Everton: ficha del partido, fecha 26 Liga de Primera', 'ESPN Deportes', 'https://espndeportes.espn.com/futbol/partido/_/juegoId/401850682/everton-cd-cobresal'),
 'Portland|Houston Dynamo':('Portland Timbers vs Houston Dynamo: alineaciones probables y novedades del plantel', 'Starting11', 'https://starting11.com/fixtures/portland-timbers-vs-houston-dynamo'),
 'Los Angeles FC|Minnesota United':('LAFC vs Minnesota United: alineaciones probables y novedades del plantel', 'Starting11', 'https://starting11.com/fixtures/lafc-vs-minnesota-united-fc'),
 'Nashville SC|New York RB':('Nashville SC vs New York Red Bulls: alineaciones probables y novedades del plantel', 'Starting11', 'https://starting11.com/fixtures/nashville-sc-vs-new-york-red-bulls'),
 'New England|Inter Miami':('New England Revolution vs Inter Miami: alineaciones probables y novedades del plantel', 'Starting11', 'https://starting11.com/fixtures/new-england-revolution-vs-inter-miami'),
 'Atlanta United|Toronto':('Atlanta United vs Toronto FC: alineaciones probables y novedades del plantel', 'Starting11', 'https://starting11.com/fixtures/atlanta-united-fc-vs-toronto-fc'),
 'Cruz Azul|Leon':('Cruz Azul vs León: ficha, previa y estadísticas de la jornada 15', 'futboltotal.futbol', 'https://futboltotal.futbol/partido/cruz-azul-vs-leon-liga-mx-2026-11-02'),
 'Boca Juniors|River Plate':('Boca Juniors vs River Plate: a qué hora y dónde ver el Superclásico del fútbol argentino','La República','https://larepublica.pe/deportes/2026/11/01/boca-juniors-vs-river-plate-en-vivo-hoy-a-que-hora-y-donde-ver-superclasico-del-futbol-argentino-473339'),
 'Independiente del Valle|LDU Quito':('Independiente del Valle buscará asegurar anticipadamente el título ante Liga de Quito','El Universo','https://www.eluniverso.com/deportes/campeonato-ecuatoriano/independiente-del-valle-buscara-asegurar-anticipadamente-el-titulo-de-liga-pro-este-fin-de-semana-ante-liga-de-quito-nota/'),
 'Atlético Grau|Universitario':('Atlético Grau vs Universitario: a qué hora y dónde ver el partido del Clausura','La República','https://larepublica.pe/deportes/2026/11/01/en-vivo-atletico-grau-vs-universitario-a-que-hora-y-donde-ver-partido-de-hoy-torneo-clausura-de-la-liga-1-2026-1331512'),
 'Arouca|Nacional':('Arouca vs Nacional: ficha, forma y tabla antes del partido','Fútbol Total','https://futboltotal.futbol/partido/arouca-vs-nacional-primeira-liga-2026-11-01'),
 'Deportivo Cali|Boyacá Chicó':('Liga BetPlay: partidos del domingo 1 y lunes 2 de noviembre','VAVEL','https://www.vavel.com/en-us/data/liga-betplay/fixtures/'),
 'Independiente Medellín|Alianza (ex Alianza Petrolera)':('Liga BetPlay: partidos del domingo 1 y lunes 2 de noviembre','VAVEL','https://www.vavel.com/en-us/data/liga-betplay/fixtures/'),
 'Santos Laguna|Necaxa':('Partidos de hoy domingo 1 de noviembre: mexicanos en el exterior y Liga MX','TUDN','https://www.tudn.com/futbol/partidos-hoy-domingo-1-noviembre-2026-mexicanos-en-el-exterior-y-liga-mx'),
 'Vancouver|Seattle':('Calendario MLS 2026: partidos del domingo 1 de noviembre','ESPN','https://www.espn.com/soccer/schedule/_/league/usa.1'),
 'U. Catolica|U. de Chile':('Fecha 26 de la Liga de Primera: clásico universitario y Colo Colo–U. de Concepción','Al Aire Libre','https://www.alairelibre.cl/futbol/campeonato-nacional/fecha-26-liga-de-primera-colo-colo-udec-clasico-universitario/'),
})
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Boca Juniors|River Plate','Liverpool|Arsenal','Independiente del Valle|LDU Quito','Juventus|Napoli']
LINK.update({'Liverpool|Arsenal':('Liverpool vs Arsenal: ficha, forma y tabla antes del partido','Fútbol Total','https://futboltotal.futbol/partido/liverpool-vs-arsenal-premier-1557453'),
 'Juventus|Napoli':('Juventus vs Napoli: ficha, forma y tabla antes del partido','Fútbol Total','https://futboltotal.futbol/partido/juventus-vs-napoli-serie-a-1550182')})
COL.update({'Academico Viseu':'#1a1a1a','Arouca':'#f2d300','Atlético Grau':'#f2f2f2','Cobresal':'#f28c00','Cusco FC':'#d4af37','Famalicao':'#1d4fa0','Huachipato':'#1d4fa0','La Serena':'#c8102e','Los Chankas':'#d0102e','Maritimo':'#0b7a3b','Nacional':'#f2f2f2','Rio Ave':'#0b7a3b','Sport Boys':'#f49ac2','Sporting Braga':'#c8102e','U. Catolica':'#1d3f8f'})
# Aciertos de ayer (sábado 31): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("PSV vs Willem II","7-0","91 % · sáb 31","Sporza","https://sporza.be/nl/matches/voetbal/buitenland/ned/vriendenloterij-eredivisie/2026-2027/regulier/11/psv-willem-ii-club-brugge-is-gewaarschuwd-psv-houdt-doelpuntenkermis-voor-ontmoeting-in-champions-league~1784284447950/"),
 ("Werder Bremen vs Hoffenheim","2-0","90 % · sáb 31","Sporza","https://sporza.be/nl/sport/voetbal/~3341696/"),
 ("Charlotte vs Orlando City","4-0","90 % · sáb 31","Fútbol Total","https://futboltotal.futbol/partido/charlotte-fc-vs-orlando-city-sc-mls-2026-10-31"),
 ("Bayern Munich vs Borussia Dortmund","2-2","88 % · sáb 31","Sporza",'https://sporza.be/nl/matches/voetbal/buitenland/dui/bundesliga/2026-2027/regulier/08/bayern-munchen-borussia-dortmund-live-patat-tegen-de-paal-olise-zet-overwicht-van-bayern-bijna-om-in-voorsprong-tegen-dortmund~1784284149439'),
 ("Bayer Leverkusen vs VfB Stuttgart","2-4","85 % · sáb 31","Sporza","https://sporza.be/nl/sport/voetbal/~3341696/"),
 ("AC Milan vs Inter","3-1","84 % · sáb 31","Fox Sports",'https://www.foxsports.com/soccer/serie-a-ac-milan-vs-inter-milan-oct-31-2026-game-boxscore-869482'),
 ("Barcelona vs Alaves","6-1","83 % · sáb 31","SI",'https://www.si.com/mx/barcelona-golea-6-1-al-alaves-y-mantiene-el-liderato-de-laliga'),
]
LLEGAN={
 'FC Groningen|Sparta Rotterdam':['Groningen 8.º con 15 pts (24 GF, 21 GC); Sparta 14.º con 9 pts (17 GF, 24 GC) tras 10 jornadas.','Willumsson lleva 8 goles y Van Bergen 6: entre ambos, 14 de los 24 de Groningen.','Sparta recibió gol en sus 10 jornadas de liga (2,4 en contra por partido); ojo: ganó los tres últimos duelos sin que Groningen marcara.','Fuentes: Sports Mole, Fútbol Total y KickOff (1-nov).'],
 'Telstar|FC Utrecht':['Telstar 16.º con 6 pts y nueve partidos seguidos sin ganar.','Utrecht 11.º con 12 pts, 27 goles en contra en 10 jornadas y muchas bajas (Engwanda, Jensen, Jonathans, Ohio, Paredes).','En sus últimos diez partidos Utrecht promedia 4,2 goles totales.','Fuente: FootballPredictions.com (1-nov).'],
 'Marseille|Toulouse':['Marsella 9.º (12 pts): 4-3 al Le Havre y 2-5 en Angers en sus dos últimos de liga.','Toulouse 11.º (10 pts), sin Rafik Messali; ganó solo 1 de 32 duelos ante Marsella.','Los últimos diez partidos de Marsella promedian 3,3 goles.','Fuente: FootballPredictions.com (1-nov).'],
 'Portland|Houston Dynamo':['Portland 11.º del Oeste (40 pts), dos triunfos seguidos por 3-2.','Los partidos de Portland suman 117 goles en 32 jornadas (57 a favor, 60 en contra).','Houston 5.º (51 pts) y cinco sin perder; tres de sus últimos cinco con 4 goles o más.','Fuente: Starting11 y vavel (1-nov).'],
}

# ---- Lunes 2-nov-2026 (rutina diaria, sellado 05:50 ECU) ----
# LINK: previa o ficha real de cada partido; donde no se halló previa individual (cupo de búsquedas agotado), la agenda real del lunes 2 de Depor (resultados y horarios del día).
_DP=("Partidos y resultados del lunes 2 de noviembre de 2026","Depor","https://depor.com/resultados/2026-11-02/")
LINK={f"{p['local']}|{p['visita']}":_DP for p in _P if not p.get('sin')}
LINK.update({
 'Sassuolo|Fiorentina':('Sassuolo vs Fiorentina: ficha, forma y tabla de la jornada 10','Fútbol Total','https://futboltotal.futbol/partido/sassuolo-vs-fiorentina-serie-a-2026-11-02'),
 'Atalanta|Parma':('Atalanta vs Parma: ficha del partido de la Serie A (2-nov-2026)','On Tour Football','https://ontourfootball.com/fixtures/atalanta-vs-parma-2026-11-02'),
 'Lorient|Brest':('Lorient vs Brest: pronóstico, análisis y cuotas','Oddslot','https://oddslot.com/football/match/ligue-1/lorient/stade-brestois-29/2-nov-2026/'),
 'Newcastle United|Everton':('Newcastle vs Everton: ficha, forma y tabla de la jornada 9','Fútbol Total','https://futboltotal.futbol/partido/newcastle-united-vs-everton-premier-1557455'),
 'Benfica|Alverca':('Benfica vs Alverca: ficha, forma y tabla de la jornada 10','Fútbol Total','https://futboltotal.futbol/partido/benfica-vs-alverca-primeira-liga-2026-11-02'),
 'Gil Vicente|Guimaraes':('Gil Vicente vs Vitória de Guimarães: ficha de la jornada 10','Fútbol Total','https://futboltotal.futbol/partido/gil-vicente-vs-guimaraes-primeira-liga-2026-11-02'),
 'Orense|Técnico Universitario':('Quinta fecha de la LigaPro: horarios del hexagonal del descenso','El Mercurio','https://elmercurio.com.ec/?p=1288798'),
 'Sporting Cristal|FC Cajamarca':('Sporting Cristal vs FC Cajamarca: alineaciones probables de la fecha 15','Starting11','https://starting11.com/fixtures/sporting-cristal-vs-fc-cajamarca'),
 'D. Limache|Audax Italiano':('Fecha 26 de la Liga de Primera: horarios del clásico universitario y del lunes','T13','https://www.t13.cl/noticia/deportes13/universidad-catolica-vs-universidad-chile-cuando-hora-clasico-universitario-29-10-2026'),
 'Concepcion|Palestino':('Fecha 26 de la Liga de Primera: horarios del clásico universitario y del lunes','T13','https://www.t13.cl/noticia/deportes13/universidad-catolica-vs-universidad-chile-cuando-hora-clasico-universitario-29-10-2026'),
 'Defensa y Justicia|Independiente':('Defensa y Justicia vs Independiente: ficha del partido reprogramado','GidStats','https://gidstats.com/es/futbol/argentina/2026-11-02-1493215-defensa-y-justicia-independiente/'),
 'Bragantino|Santos':('Red Bull Bragantino x Santos: dónde ver el partido de la 34.ª jornada','Máquina do Esporte','https://maquinadoesporte.com.br/?p=245621'),
 'Bucaramanga|Atlético Nacional':('Atlético Bucaramanga y un ajetreado calendario en la recta final de la Liga BetPlay','Vanguardia','https://www.vanguardia.com/deportes/futbol/2026/10/08/atletico-bucaramanga-y-un-ajetreado-calendario-en-la-recta-final-de-la-liga-betplay/'),
 'Platense|Central Cordoba SdE':('Fixture del Clausura 2026: horarios y resultados','El Economista','https://eleconomista.com.ar/deportes/fixture-clausura-2026-resultados-n96907'),
 'Atletico Tucuman|Argentinos Juniors':('Fixture del Clausura 2026: horarios y resultados','El Economista','https://eleconomista.com.ar/deportes/fixture-clausura-2026-resultados-n96907'),
 'Independiente Rivadavia|Banfield':('Fixture del Clausura 2026: horarios y resultados','El Economista','https://eleconomista.com.ar/deportes/fixture-clausura-2026-resultados-n96907'),
 'Deportivo La Coruna|Osasuna':('Horarios de la undécima jornada de LaLiga EA Sports 2026-27','LaLiga','https://www.laliga.com/noticias/horarios-de-la-undecima-jornada-de-laliga-ea-sports-2026-27'),
})
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Newcastle United|Everton','Bucaramanga|Atlético Nacional','Defensa y Justicia|Independiente','Orense|Técnico Universitario']
COL.update({'Sassuolo':'#00a752','Fiorentina':'#5b2a86','Atalanta':'#1e3c8c','Parma':'#f2f2f2','Lorient':'#f58220','Brest':'#d0021b','Newcastle United':'#241f20','Everton':'#003399','Deportivo La Coruna':'#1d5fb8','Osasuna':'#c8102e','Benfica':'#e30613','Alverca':'#d0021b','Gil Vicente':'#c8102e','Guimaraes':'#f2f2f2','Orense':'#0b7a3b','Técnico Universitario':'#c8102e','Sporting Cristal':'#6cc4ec','FC Cajamarca':'#f5a12d','Sport Huancayo':'#d0102e','Melgar':'#141414','UTC':'#1a1a1a','Deportivo Garcilaso':'#6cc4ec','D. Limache':'#f2c200','Audax Italiano':'#0b7a3b','Concepcion':'#5b2a86','Palestino':'#0b7a3b','Águilas Doradas':'#f2c200','Fortaleza':'#c8102e','Defensa y Justicia':'#f2c200','Independiente':'#c8102e','Platense':'#7a4a2a','Central Cordoba SdE':'#141414','Bragantino':'#f2f2f2','Santos':'#f2f2f2','Atletico Tucuman':'#6cc4ec','Argentinos Juniors':'#c8102e','Independiente Rivadavia':'#1d3f8f','Banfield':'#0b7a3b','Bucaramanga':'#f2c200','Atlético Nacional':'#0b7a3b'})
# Aciertos de ayer (domingo 1): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("FC Groningen vs Sparta Rotterdam","2-3","92 % · partido del día","Sporza","https://sporza.be/nl/sport/voetbal/~3338731/"),
 ("Telstar vs FC Utrecht","4-2","92 % · dom 1","FC Update","https://www.fcupdate.nl/voetbalcompetities/nederland/eredivisie/programma-uitslagen/2026-2027/telstar-fc-utrecht-01-11"),
 ("Excelsior vs FC Twente","0-9","87 % · dom 1","Fútbol Total","https://futboltotal.futbol/partido/excelsior-vs-twente-eredivisie-2026-11-01"),
 ("Strasbourg vs Auxerre","5-1","87 % · dom 1","Fútbol Total","https://futboltotal.futbol/partido/strasbourg-vs-auxerre-ligue-1-2026-11-01"),
 ("Portland vs Houston Dynamo","3-1","86 % · dom 1","GidStats","https://gidstats.com/football/mls/2026-11-01-1490599-portland-timbers-vs-houston-dynamo/"),
 ("Eintracht Frankfurt vs Hamburger SV","3-1","86 % · dom 1","ZDFheute","https://www.zdfheute.de/sport/Bundesliga-26-27/12194446"),
 ("Racing Santander vs Real Madrid","0-3","84 % · dom 1","Sporza","https://sporza.be/nl/sport/voetbal/~3341413/"),
]
LLEGAN={
 'Sassuolo|Fiorentina':['Sassuolo 15.º con 8 pts (14 GF, 22 GC); Fiorentina 17.ª con 5 pts (11 GF, 21 GC) tras 9 jornadas.','Ninguno gana en sus últimos 5: Sassuolo viene de perder 2-6 con la Lazio y la Fiorentina de empatar 2-2 con el Atalanta.','Muchas bajas: 8 en Sassuolo (Thorstvedt expulsado, Koné con fractura) y 6 en la Fiorentina (Gosens, Ranieri).','Fuentes: Fútbol Total y Starting11 (2-nov).'],
 'Sporting Cristal|FC Cajamarca':['Cristal, líder del Clausura: 28 pts, 29 GF y 17 GC en 14 partidos; Barcos lleva 14 goles.','FC Cajamarca 15.º con 11 pts y 32 goles en contra; perdió 4 de sus últimos 5.','Ojo: en el Apertura, Cajamarca le ganó 3-1 a Cristal.','Fuentes: FotMob y Starting11.'],
 'Benfica|Alverca':['Benfica 2.º con 22 pts (26 GF, 8 GC) y cinco triunfos seguidos con 16 goles.','Pavlidis, máximo goleador de la liga con 9.','Alverca 10.º (11 pts) no marcó en sus dos últimos partidos.','Fuentes: Fútbol Total y FotMob.'],
 'Bragantino|Santos':['Bragantino marcó 8 goles en sus últimos 3 partidos de local (3-0, 4-2 y 1-1).','Santos 8.º (47 pts) con 49 GF y 47 GC; viene de dos empates en casa (0-0 y 1-1).','En la ida ganó Santos 2-0.','Fuentes: Valor Final y Fútbol Total.'],
}


# ---- Miércoles 4-nov-2026 (rutina diaria, sellado 05:34 ECU) ----
# LINK: página real de cada partido (Valor Final para Brasil, Fútbol Total/ESPN para Colombia, Fútbol Peruano para Perú). Hoy ningún partido llega a 80 % en Over 1.5 (PRED vacío).
_VF='https://valorfinal.com.br/brasileirao/jogos/'
LINK={
 'Athletico-PR|Vasco da Gama':('Athletico-PR x Vasco: probabilidades y análisis de la 34.ª rodada','Valor Final',_VF+'athletico-pr-x-vasco'),
 'Flamengo|Grêmio':('Flamengo x Grêmio: el líder recibe a un Grêmio en zona baja','Valor Final',_VF+'flamengo-x-gremio'),
 'Cúcuta|Santa Fe':('Cúcuta vs Santa Fe: ficha, forma y tabla de la jornada 17','Fútbol Total','https://futboltotal.futbol/partido/cucuta-vs-santa-fe-primera-a-2026-11-03'),
 'Botafogo|Atletico MG':('Botafogo x Atlético-MG: los dos llegan de perder y el Fogão mira el descenso','Valor Final',_VF+'botafogo-x-atletico-mg'),
 'São Paulo|Corinthians':('São Paulo x Corinthians: clásico Majestoso de la 34.ª rodada','Valor Final',_VF+'sao-paulo-x-corinthians'),
 'Millonarios|América de Cali':('Millonarios vs América de Cali: ficha del partido de la Liga BetPlay','ESPN','https://espndeportes.espn.com/futbol/partido/_/juegoId/401850874/millonarios-america-de-cali'),
 'Universitario|Sport Boys':('Se reprogramó el partido entre Universitario y Sport Boys (miércoles 4, 20:30)','Fútbol Peruano','https://www.futbolperuano.com/liga-1/noticias/se-reprogramo-el-partido-entre-universitario-y-sport-boys-por-el-torneo-clausura-605542'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Millonarios|América de Cali','São Paulo|Corinthians','Athletico-PR|Vasco da Gama','Flamengo|Grêmio','Botafogo|Atletico MG']  # Marco 4-nov: los 5 con la estadística de últimos 5 más alta
# Aciertos de ayer (martes 3): (partido, marcador real, nuestro Over 1.5, medio, url)
ACIERTOS=[
 ("Comerciantes Unidos vs ADT","2-2","81 % · mar 3","Bolavip","https://bolavip.com/pe/liga-1/tabla-de-posiciones-del-torneo-clausura-y-acumulado-2026-alianza-lima-vs-cienciano-comerciantes-unidos-vs-adt"),
 ("Chapecoense vs Mirassol","1-2","77 % · mar 3","Fútbol Total","https://futboltotal.futbol/partido/chapecoense-sc-vs-mirassol-brasileirao-2026-11-03"),
 ("Mushuc Runa vs Manta","2-3","68 % · mar 3","El Diario","https://www.eldiario.ec/deportes/manta-fc-vence-2-3-a-mushuc-runa-con-gol-agonico-de-penal-y-mantiene-vivas-sus-esperanzas-en-la-ligapro-03112026/"),
 ("Deportivo Pereira vs Tolima","1-3","67 % · mar 3","Fútbol Total","https://futboltotal.futbol/league/primera-a"),
 ("Pasto vs Jaguares de Córdoba","2-0","67 % · mar 3","Fútbol Total","https://futboltotal.futbol/league/primera-a"),
 # Champions (mar 3): estadística de últimos 5, no pronóstico del modelo (Marco 4-nov)
 ("Manchester United vs Roma","3-2","últimos 5: 10/10 · Champions mar 3","futbolperuano.com","https://www.futbolperuano.com/liga-de-campeones/noticias/resultados-de-hoy-martes-03-de-noviembre-por-fecha-4-de-champions-league-2026-27-610064"),
 ("Barcelona vs Aston Villa","3-0","últimos 5: 9/10 · Champions mar 3","El Salvador.com","https://www.elsalvador.com/deportes/futbol/barcelona-aston-villa-champions-league/1302075/2026/"),
 ("LASK vs Slovan Bratislava","4-0","últimos 5: 9/10 · Champions mar 3","futbolperuano.com","https://www.futbolperuano.com/liga-de-campeones/noticias/resultados-de-hoy-martes-03-de-noviembre-por-fecha-4-de-champions-league-2026-27-610064"),
 ("Villarreal vs PSG","0-6","últimos 5: 8/10 · Champions mar 3","Grupo Animal","https://grupoanimal.mx/deportes/champions-league-resultados-hoy-3-noviembre-2026-jornada-4"),
 ("Feyenoord vs Inter","0-3","últimos 5: 8/10 · Champions mar 3","futbolperuano.com","https://www.futbolperuano.com/liga-de-campeones/noticias/resultados-de-hoy-martes-03-de-noviembre-por-fecha-4-de-champions-league-2026-27-610064"),
]
LLEGAN={
 'Botafogo|Atletico MG':['Botafogo 13.º con 39 pts (45 GF, 53 GC); Atlético-MG 7.º con 50 pts (44 GF, 39 GC).','Los dos perdieron sus dos últimos partidos.','Botafogo se juega la permanencia: riesgo de descenso de 9,3 % que sube a 18,7 % si pierde.','Fuente: Valor Final (4-nov).'],
 'Athletico-PR|Vasco da Gama':['Athletico-PR 5.º con 54 pts; Vasco 13.º con 38 pts.','Athletico marcó 27 goles en 16 partidos en casa; Vasco recibió 25 en 15 de visitante.','Fuente: Valor Final (jogos do Brasileirão hoje) y tablas casa/fuera de Gol Élite Pro.'],
}

# ---- Genérico (desde 1-nov-2026): si existe data/<fecha>/sportytrader.json (lista de Marco), manda en PRED y DEST ----
try:
    _F=next((p.get('sellado','')[:10] for p in _P if p.get('sellado')),None)
    _SF=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),f'../data/{_F}/sportytrader.json') if _F else None
    if _SF and _o.path.exists(_SF):
        _STG=_j.load(open(_SF,encoding='utf-8'))['partidos']
        _PIG={f"{p['local']}|{p['visita']}":p for p in _P if not p.get('sin')}
        _ORD=[k for k in sorted(_STG,key=lambda k:-_PIG[k]['over15']) if k in _PIG]
        PRED=[k for k in _ORD if round(_PIG[k]['over15'],1)>=79.5]
        DEST=_ORD[:5]
except Exception as _err:
    print('aviso enlaces: lista SportyTrader no aplicada:',_err)

# ---- Martes 10-nov-2026 (rutina diaria): fecha FIFA de selecciones (9–17 nov), sin partidos de liga hoy -> sin pronósticos.
# La portada muestra la auditoría del fin de semana (sáb 7 y dom 8) y la galería.
LINK={}; PRED=[]; DEST=[]; LLEGAN={}
COL.update({'Augsburg':'#ba3733','Charlotte':'#1a85c8','Columbus Crew':'#fedd00','Chicago Fire':'#c8102e','Union Berlin':'#d4011d','Heerenveen':'#1d4fa0','Feyenoord':'#e30613','Toluca':'#d0021b','Monterrey':'#0b2a6a'})
ACIERTOS=[
 ("RB Leipzig vs Augsburg","5-2","92 % · sáb 7","Fútbol Total","https://futboltotal.futbol/partido/rb-leipzig-vs-fc-augsburg-bundesliga-2026-11-07"),
 ("Cambuur vs PSV","2-5","93 % · dom 8","Fútbol Total","https://futboltotal.futbol/partido/cambuur-vs-psv-eindhoven-eredivisie-2026-11-08"),
 ("Inter Miami vs Charlotte","3-3","90 % · sáb 7","La Nación","https://www.lanacion.com.ar/deportes/canchallena/charlotte-fc-empato-3-3-con-inter-miami-cf-por-la-mls-nid07112026/"),
 ("Heerenveen vs Feyenoord","5-3","86 % · dom 8","Fútbol Total","https://futboltotal.futbol/partido/heerenveen-vs-feyenoord-eredivisie-2026-11-08"),
 ("Chicago Fire vs Columbus Crew","3-4","85 % · sáb 7","Fútbol Total","https://futboltotal.futbol/partido/chicago-fire-fc-vs-columbus-crew-mls-2026-11-07"),
 ("Toluca vs Monterrey","4-0","87 % · sáb 7","TUDN","https://www.tudn.com/futbol/liga-mx/al-momento-resultados-momento-hoy-jornada-16-del-apertura-2026-liga-mx"),
 ("FC Twente vs Ajax","2-2","88 % · dom 8","Fútbol Total","https://futboltotal.futbol/partido/twente-vs-ajax-eredivisie-2026-11-08"),
 ("Pumas vs América","2-2","88 % · sáb 7","Fox Sports","https://www.foxsports.com/soccer/liga-mx-pumas-vs-america-nov-07-2026-game-boxscore-878189"),
 ("Estrela Amadora vs Benfica","2-3","81 % · dom 8","Fútbol Total","https://futboltotal.futbol/partido/estrela-vs-benfica-primeira-liga-2026-11-08"),
 ("Manchester United vs Aston Villa","4-4","77 % · dom 8","Fútbol Total","https://futboltotal.futbol/partido/manchester-united-vs-aston-villa-premier-league-2026-11-08"),
]

# ---- Miércoles 11-nov-2026 (rutina diaria): fecha FIFA de selecciones (9–17 nov), sin partidos de liga hoy -> sin pronósticos.
# Ayer (10-nov) tampoco hubo pronósticos: los aciertos de la portada siguen siendo los del último fin de semana auditado (7 y 8).
LINK={}; PRED=[]; DEST=[]; LLEGAN={}

# ---- Sábado 14-nov-2026 (rutina diaria, sellado 05:47 ECU): fecha FIFA; solo la Liga BetPlay (fecha 19, 7 partidos simultáneos a las 15:30 ECU).
# LINK: ficha del partido en Win Sports (fecha 19 Clausura 2026) o la programación oficial de la fecha 19 (Publimetro). Hoy ningún partido llega a 80 % en Over 1.5 (PRED vacío).
_PB=("Dimayor confirmó la programación de la última fecha: Millonarios y Once Caldas se juegan la vida por entrar a los ocho","Publimetro","https://www.publimetro.co/deportes/2026/11/10/dimayor-confirmo-la-programacion-de-la-ultima-fecha-de-la-liga-betplay-millonarios-y-once-caldas-se-juegan-la-vida-por-entrar-a-los-ocho/")
LINK={f"{p['local']}|{p['visita']}":_PB for p in _P if not p.get('sin')}
LINK.update({
 'Atlético Nacional|Once Caldas':("Atlético Nacional vs Once Caldas: ficha del partido de la fecha 19","Win Sports","https://www.winsports.co/futbol-colombiano/liga-dimayor/partidos/2026-clausura-fecha-19-atletico-nacional-vs-once-caldas"),
 'Millonarios|Alianza (ex Alianza Petrolera)':("Millonarios pierde a dos titulares para el partido decisivo ante Alianza","Noticias RCN","https://www.noticiasrcn.com/deportes/millonarios-bajas-leonardo-castro-sergio-mosquera-alianza-1080854"),
 'Águilas Doradas|Independiente Medellín':("Águilas Doradas vs Independiente Medellín: ficha del partido de la fecha 19","Win Sports","https://www.winsports.co/futbol-colombiano/liga-dimayor/partidos/2026-clausura-fecha-19-aguilas-doradas-vs-independiente-medellin"),
 'Deportivo Cali|Tolima':("Deportes Tolima visitará a Deportivo Cali con durísimas bajas","Win Sports","https://www.winsports.co/futbol-colombiano/noticias/deportes-tolima-visitara-a-deportivo-cali-con-durisimas-bajas-477910"),
})
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Atlético Nacional|Once Caldas','Millonarios|Alianza (ex Alianza Petrolera)','Deportivo Cali|Tolima','Deportivo Pereira|América de Cali']
# ACIERTOS: el 12 y 13-nov no hubo pronósticos (fecha FIFA); se mantienen los del último fin de semana auditado (7 y 8).
LLEGAN={
 'Águilas Doradas|Independiente Medellín':["Águilas Doradas en casa: 13 goles a favor y 8 en contra en 8 partidos (2,6 goles por partido)","Independiente Medellín fuera: 16 a favor y 14 en contra en 9 partidos (3,3 goles por partido)","Medellín llega de golear 0-3 a Fortaleza en Techo (fecha 18)","Fuente: tablas de local y visitante de la Liga BetPlay 2026-II calculadas partido a partido (Win Sports, Noticias RCN, Futbolred; control futbol24)"],
 'Cúcuta|Jaguares de Córdoba':["Cúcuta en casa: 13 a favor y 8 en contra en 9 partidos","Jaguares fuera: 19 goles recibidos en 9 partidos (2,1 por partido), la peor defensa visitante del torneo","Jaguares viene de perder 0-4 en casa ante Bucaramanga (fecha 18)","Fuente: tablas de local y visitante de la Liga BetPlay 2026-II calculadas partido a partido (Win Sports, Noticias RCN, Futbolred; control futbol24)"],
 'Atlético Nacional|Once Caldas':["Nacional en casa: 19 goles a favor y 7 en contra en 9 partidos (2,1 a favor por partido)","Once Caldas fuera: 10 a favor y 10 en contra en 9 partidos","Nacional, líder, viene de ganar 4-3 a Pereira en el Atanasio (fecha 18)","Fuente: tablas de local y visitante de la Liga BetPlay 2026-II calculadas partido a partido (Win Sports, Noticias RCN, Futbolred; control futbol24)"],
}

# ---- Domingo 15-nov-2026 (rutina diaria, sellado 05:40 ECU): fecha FIFA; solo la Liga 1 de Perú (fecha 17 del Clausura, la última).
# Hoy ningún partido llega a 80 % en Over 1.5 (PRED vacío). ACIERTOS: los de ayer (sáb 14, Liga BetPlay).
_SEM="https://www.semana.com/deportes/articulo/definidos-los-ocho-clasificados-a-los-cuadrangulares-de-la-liga-betplay/202639/"
LINK={
 'Comerciantes Unidos|Sport Boys':("Comerciantes Unidos vs Sport Boys: hora y dónde ver la fecha 17 del Clausura en Cutervo","RPP","https://rpp.pe/futbol/descentralizado/comerciantes-unidos-vs-sport-boys-en-vivo-a-que-hora-juegan-y-donde-ver-fecha-17-torneo-clausura-2026-via-l1max-partidos-de-hoy-noticia-1717814"),
 'Juan Pablo II|Deportivo Garcilaso':("Juan Pablo II vs Deportivo Garcilaso: Garcilaso necesita ganar en Chongoyape para asegurar la Libertadores","Futbolperuano.com","https://www.futbolperuano.com/liga-1/noticias/juan-pablo-ii-vs-deportivo-garcilaso-en-vivo-por-el-torneo-clausura-de-la-liga-1-2026-612714"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Juan Pablo II|Deportivo Garcilaso','Comerciantes Unidos|Sport Boys']
ACIERTOS=[
 ("Cúcuta vs Jaguares","2-0","73 % · sáb 14","Semana",_SEM),
 ("Atlético Nacional vs Once Caldas","1-1","72 % · marcador exacto","Win Sports","https://www.winsports.co/futbol-colombiano/liga-dimayor/partidos/2026-clausura-fecha-19-atletico-nacional-vs-once-caldas"),
 ("Deportivo Cali vs Tolima","2-2","72 % · sáb 14","Win Sports","https://www.winsports.co/futbol-colombiano/liga-dimayor/partidos/2026-clausura-fecha-19-deportivo-cali-vs-deportes-tolima"),
 ("Millonarios vs Alianza FC","2-0","67 % · sáb 14","Semana",_SEM),
 ("Deportivo Pereira vs América de Cali","0-2","63 % · sáb 14","Semana",_SEM),
]
LLEGAN={
 'Comerciantes Unidos|Sport Boys':["Comerciantes Unidos en casa: 13 goles a favor y 11 en contra en 7 partidos (3,4 goles por partido)","Sport Boys fuera: 7 a favor y 9 en contra en 8 partidos","Los dos vienen de empatar 0-0 en la fecha 16 (Comerciantes ante Garcilaso, Sport Boys ante UTC)","Fuente: tablas casa/fuera del Clausura (futbolperuano.com, control Depor) y RPP"],
 'Juan Pablo II|Deportivo Garcilaso':["Juan Pablo II en casa: 16 goles a favor y solo 2 en contra en 7 partidos","Deportivo Garcilaso fuera: 9 a favor y 11 en contra en 8 partidos","Garcilaso ganó los 3 duelos oficiales entre ambos; el último, 4-1 en el Apertura 2026","Fuente: tablas casa/fuera del Clausura (futbolperuano.com, control Depor) y Futbolperuano.com"],
}

# ---- Martes 17-nov-2026 (rutina diaria, revisado 05:40 ECU): último día de la fecha FIFA, sin ligas del portal → sin pronósticos ----
LINK={}; PRED=[]; DEST=[]; LLEGAN={}
_RPP_CU="https://rpp.pe/futbol/descentralizado/comerciantes-unidos-vs-sport-boys-en-vivo-a-que-hora-juegan-y-donde-ver-fecha-17-torneo-clausura-2026-via-l1max-partidos-de-hoy-noticia-1717814"
_FP_JP="https://www.futbolperuano.com/liga-1/noticias/juan-pablo-ii-vs-deportivo-garcilaso-en-vivo-por-el-torneo-clausura-de-la-liga-1-2026-612714"
ACIERTOS=[
 ("Comerciantes Unidos vs Sport Boys","3-3","77 % · partido del día (dom 15)","RPP",_RPP_CU),
 ("Juan Pablo II vs Deportivo Garcilaso","2-2","76 % · dom 15","Futbolperuano.com",_FP_JP),
]

# ---- Miércoles 18-nov-2026 (rutina diaria, sellado 05:35 ECU): vuelve el Brasileirão (35ª rodada, 6 partidos) + Liga 1 Perú (Alianza Atlético–Melgar, pendiente de la fecha 17).
# Hoy ningún partido llega a 80 % en Over 1.5 (PRED vacío). ACIERTOS: el 16 y 17-nov no hubo pronósticos; se mantienen los del último día auditado (dom 15).
_PLA="https://placar.com.br/brasileirao/brasileirao-de-volta-o-que-esta-em-jogo-na-35a-rodada/?media=tv&content=geral"
_DEP17="https://depor.com/futbol-peruano/descentralizado/tabla-de-posiciones-liga-1-peru-2026-en-vivo-hoy-partidos-y-resultados-de-fecha-17-del-torneo-clausura-2026-sporting-cristal-universitario-de-deportes-sport-huancayo-alianza-lima-noticia/"
LINK={
 'Alianza Atlético|Melgar':("Alianza Atlético recibe a Melgar en Sullana en el partido pendiente de la fecha 17 del Clausura","Depor",_DEP17),
 'Coritiba|Santos':("Brasileirão de vuelta: una victoria del Coritiba ante el Santos puede asegurarle la permanencia","Placar",_PLA),
 'Remo|Chapecoense':("Remo y Chapecoense, los dos últimos, frente a frente: el Remo puede descender esta fecha","Placar",_PLA),
 'Flamengo|Athletico-PR':("Flamengo vs Athletico-PR: el líder recibe a un Athletico sin su goleador Viveros (suspendido)","Flashscore","https://www.flashscore.com.br/noticias/futebol-brasileirao-serie-a-flamengo-x-athletico-pr-onde-assistir-previa-e-provaveis-escalacoes/z11UAa4D/"),
 'Cruzeiro|Palmeiras':("Cruzeiro vs Palmeiras: el escolta visita al tercero para no perder pisada del Flamengo","Placar",_PLA),
 'Corinthians|Botafogo':("Corinthians necesita ganar en casa ante Botafogo para salir de la zona de descenso","Placar",_PLA),
 'Grêmio|Bahia':("Grêmio, en zona de descenso, necesita los tres puntos ante el Bahia en su estadio","Placar",_PLA),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Flamengo|Athletico-PR','Cruzeiro|Palmeiras','Corinthians|Botafogo','Grêmio|Bahia']
LLEGAN={
 'Alianza Atlético|Melgar':["Alianza Atlético en casa: 17 goles a favor y 11 en contra en 8 partidos (3,5 goles por partido)","Melgar fuera: 11 a favor y 7 en contra en 8 partidos","Melgar es 5.º del Clausura (29 pts) y Alianza Atlético 7.º (28): los dos pelean los puestos de arriba","Fuente: tablas casa/fuera del Clausura (futbolperuano.com y Depor, control con la tabla del Clausura) y Depor"],
 'Grêmio|Bahia':["Grêmio en casa: 27 goles a favor y 21 en contra en 17 partidos (2,8 goles por partido)","Bahia fuera: 24 a favor y 26 en contra en 17 partidos (2,9 goles por partido)","Grêmio es 18.º (37 pts, zona de descenso) y Bahia 6.º (53 pts)","Fuente: ValorFinal (tablas de local y visitante tras la 34ª rodada) y Placar"],
 'Coritiba|Santos':["Coritiba en casa: 22 a favor y 21 en contra en 17 partidos","Santos fuera: 27 a favor y 28 en contra en 17 partidos (3,2 goles por partido)","Coritiba es 13.º (42 pts) y una victoria puede darle la permanencia; Santos es 9.º (47 pts)","Fuente: ValorFinal (tablas de local y visitante tras la 34ª rodada) y Placar"],
}

# ---- Sábado 21-nov-2026 (rutina diaria, sellado 06:12 ECU): vuelven las ligas tras la fecha FIFA (48 partidos con pronóstico).
# ACIERTOS: el 19 y 20-nov no hubo pronósticos; la última jornada auditada es el miércoles 18 (5 de 7 en Over 1.5).
_SM='https://www.sportsmole.co.uk/football/'
_FP='https://footballpredictions.com/footballpredictions/'
_SFUK="https://www.sport-flash.com/sports/football/uk/calendar/2026-11-21"
_SFES="https://www.sport-flash.com/sports/football/es/calendar/2026-11-21/serie-a-2026-2027"
_SFFR="https://www.sport-flash.com/sports/football/fr/calendar/2026-11-21"
_HES="https://www.hessenschau.de/sport/ergebnisse-tabellen/fussball-1bl100~_matchday-10.html"
_FLA="https://www.flashscore.es/noticias/futbol-laliga-horarios-canales-television-donde-ver-jornada-13-temporada-26-27-real-madrid-barcelona/CdBrsthU/"
_REC="https://www.record.com.mx/historia/liga-mx-horarios-y-canales-de-transmision-de-la-jornada-17-del-apertura-2026-2026111822100133426"
_TEL="https://www.telemundo.com/deportes/liga-mx/ultima-jornada-de-liga-mx-equipos-que-suenan-con-liguilla-y-una-pelea-rcna610090"
_ACR="https://acritica.net/esportes/cbf-define-data-horario-palmeiras-flamengo-brasileirao-21-novembro/"
LINK={
 'Manchester City|Fulham':("El City, con tres derrotas seguidas, se mide a un Fulham que lleva cuatro partidos invicto","Sports Mole",_SM+"man-city/preview/man-city-vs-fulham-prediction-team-news-lineups_609367.html"),
 'Alavés|Deportivo La Coruña':("Un Alavés sin ganar desde septiembre recibe a un Depor en buena racha","Sports Mole",_SM+"deportivo-la-coruna/preview/alaves-vs-deportivo-prediction-team-news-lineups_609413.html"),
 'Como|Cagliari':("Serie A, jornada 12: horarios del sábado (Como–Cagliari abre la fecha)","Sport-Flash",_SFES),
 'Lazio|Lecce':("La Lazio, líder invicta, recibe a un Lecce que se acerca al descenso","Sports Mole",_SM+"lazio/preview/lazio-vs-lecce-prediction-team-news-lineups_609407.html"),
 'Bayer Leverkusen|Paderborn':("Un Leverkusen irregular ante un Paderborn que no pierde desde hace cuatro jornadas","Sports Mole",_SM+"bayer-leverkusen/preview/b-leverkusen-vs-sc-paderborn-prediction-team-news-lineups_609418.html"),
 'Borussia Monchengladbach|Borussia Dortmund':("El colista Gladbach, sin Itakura ni Kleindienst, recibe al segundo, el Dortmund","Sports Mole",_SM+"borussia-monchengladbach/preview/borussia-mbach-vs-dortmund-prediction-team-news-lineups_609317.html"),
 'Eintracht Frankfurt|Hoffenheim':("Duelo de vecinos en la tabla: Frankfurt y Hoffenheim, ambos con 12 puntos","footballpredictions.com",_FP+"bundesligapredictions/frankfurt-vs-hoffenheim-prediction-21-11-2026/"),
 'Union Berlin|RB Leipzig':("El Leipzig, con tres victorias seguidas, visita a un Union que apenas marca en casa","footballpredictions.com",_FP+"bundesligapredictions/union-berlin-vs-leipzig-prediction-21-11-2026/"),
 'Elversberg|Freiburg':("El Freiburg, tercero, pone a prueba a un Elversberg mermado por las bajas","footballpredictions.com",_FP+"bundesligapredictions/elversberg-vs-freiburg-prediction-21-11-2026/"),
 'Aston Villa|Sunderland':("Villa busca cortar cuatro partidos sin ganar ante un Sunderland sin Xhaka","Sports Mole",_SM+"aston-villa/preview/aston-villa-vs-sunderland-prediction-team-news-lineups_609375.html"),
 'Bournemouth|Nottingham Forest':("Premier League, jornada 11: todos los horarios del sábado","Sport-Flash",_SFUK),
 'Tottenham|Ipswich Town':("Un Tottenham con dudas físicas recibe a un Ipswich con la plantilla completa","Sports Mole",_SM+"spurs/preview/spurs-vs-ipswich-prediction-team-news-lineups_609360.html"),
 'Chelsea|Leeds United':("Un Chelsea con cinco bajas recibe a un Leeds que ya ha vuelto a ganar","Sports Mole",_SM+"chelsea/preview/chelsea-vs-leeds-prediction-team-news-lineups_609370.html"),
 'Coventry City|Crystal Palace':("Premier League, jornada 11: todos los horarios del sábado","Sport-Flash",_SFUK),
 'Coquimbo Unido|Everton':("Un Coquimbo ya clasificado a la Libertadores recibe a Everton en la pelea por la Sudamericana","Al Aire Libre","https://www.alairelibre.cl/futbol/campeonato-nacional/coquimbo-unido-everton-previa-sudamericana-fecha-28/"),
 'Rayo Vallecano|Valencia':("LaLiga, jornada 13: horarios y televisión","Flashscore",_FLA),
 'NEC|PSV':("El líder PSV visita un Goffert que no deja de encajar: los últimos 4 NEC–PSV suman 24 goles","Sports Mole",_SM+"nec/preview/nijmegen-vs-psv-prediction-team-news-lineups_609357.html"),
 'Nice|Paris Saint-Germain':("Un Nice en racha recibe a un PSG plagado de dudas que sigue invicto lejos de París","Sports Mole",_SM+"nice/preview/nice-vs-psg-prediction-team-news-lineups_609361.html"),
 'Parma|Roma':("La Roma, invicta y con Dybala de vuelta, visita a un Parma al borde del descenso","Sports Mole",_SM+"parma/preview/parma-vs-roma-prediction-team-news-lineups_609422.html"),
 'Newcastle|Arsenal':("El líder Arsenal, sin Saka ni Zubimendi, visita a un Newcastle sin victorias","Sports Mole",_SM+"arsenal/preview/newcastle-vs-arsenal-prediction-team-news-lineups_609363.html"),
 'Sevilla|Real Betis':("Un Betis cuarto llega al derbi ante un Sevilla irregular","Sports Mole",_SM+"sevilla/seville-derby/preview/sevilla-vs-betis-prediction-team-news-lineups_609397.html"),
 'Schalke 04|VfB Stuttgart':("Bundesliga, jornada 10: horarios y resultados","hessenschau",_HES),
 'Feyenoord|Excelsior':("El Feyenoord, segundo, busca reaccionar ante un Excelsior que encadena cinco derrotas","footballpredictions.com",_FP+"netherlands-eredivisie-predictions/feyenoord-vs-excelsior-prediction-21-11-2026/"),
 'FC Utrecht|Cambuur':("Un Utrecht que encaja mucho recibe a un Cambuur goleador","Sports Mole",_SM+"fc-utrecht/preview/utrecht-vs-cambuur-prediction-team-news-lineups_609395.html"),
 'Defensa y Justicia|Barracas Central':("Octavos del Clausura: Defensa recibe a un Barracas que viene de vencer a Racing","La Nación","https://www.lanacion.com.ar/deportes/futbol/defensa-y-justicia-vs-barracas-central-por-el-torneo-clausura-2026-dia-hora-y-como-ver-online-nid20112026/"),
 'New England Revolution|Philadelphia Union':("Carles Gil y los Revs abren en casa la serie ante un Union que se rearmó","Sports Mole",_SM+"new-england-revolution/preview/new-england-vs-philadelphia-prediction-team-news-lineups_609347.html"),
 'Técnico Universitario|Deportivo Cuenca':("Al Cuenca le alcanza un punto en Ambato; Técnico debe ganar para salir del fondo","El Mercurio","https://elmercurio.com.ec/deportes/2026/11/21/deportivo-cuenca-tecnico-universitario-ligapro-3/"),
 'Palmeiras|Flamengo':("Al Flamengo le basta un empate en São Paulo para ser campeón","Diário do Rio","https://diariodorio.com/esporte/2026/11/19/brasileirao-2026-saiba-do-que-o-flamengo-precisa-contra-o-palmeiras-para-ser-campeao.html"),
 'Lille|Lyon':("Ligue 1, jornada 11: horarios del sábado","Sport-Flash",_SFFR),
 'Lens|Toulouse':("Igualdad total en Bollaert: Lens y Toulouse, empatados a 13 puntos","Sports Mole",_SM+"lens/preview/lens-vs-toulouse-prediction-team-news-lineups_609417.html"),
 'Strasbourg|Brest':("El Brest, en la pelea por Europa, visita a un Strasbourg hundido en la tabla","Sports Mole",_SM+"strasbourg/preview/strasbourg-vs-brest-prediction-team-news-lineups_609408.html"),
 'Monaco|Auxerre':("El Monaco recibe a la defensa más goleada de la liga","Sports Mole",_SM+"as-monaco/preview/monaco-vs-auxerre-prediction-team-news-lineups_609420.html"),
 'Napoli|Torino':("Un Napoli con bajas recupera a Neres para un duelo parejo ante el Torino","Sports Mole",_SM+"napoli/preview/napoli-vs-torino-prediction-team-news-lineups_609322.html"),
 'Real Madrid|Celta de Vigo':("El Madrid, con ocho victorias seguidas, recupera a Vinícius ante el Celta","Flashscore","https://www.flashscore.co.uk/news/football-laliga-real-madrid-vs-celta-vigo-where-to-watch-preview-line-ups-and-odds/6irtskBD/"),
 'Argentinos Juniors|Independiente':("Argentinos, sin Paredes ni Vázquez, recibe a un Independiente que recupera a Montiel","VAVEL","https://www.vavel.com/ar/futbol-argentino/2026/11/20/argentinos-juniors/1280055-argentinos-busca-recuperarse-ante-independiente-en-octavos.html"),
 'Alianza Lima|FC Cajamarca':("Alianza cierra el Clausura pensando en la final ante un Cajamarca casi descendido","Líbero","https://libero.pe/futbol-peruano/liga-1/2026/11/20/alianza-lima-vs-fc-cajamarca-en-vivo-gratis-partido-del-torneo-clausura-via-liga-1-max-internet-1867460"),
 'Bahia|Coritiba':("El Bahia, fuerte en la Fonte Nova, recibe a un Coritiba golpeado","UmDois Esportes","https://www.umdoisesportes.com.br/coritiba/onde-assistir-coritiba/bahia-x-coritiba-palpite-escalacoes-21-11-2026/"),
 'FC Dallas|Portland Timbers':("Musa contra Velde: Dallas recibe a unos Timbers con cuatro victorias seguidas","Sports Mole",_SM+"dallas/preview/dallas-vs-portland-prediction-team-news-lineups_609349.html"),
 'OHiggins|U. de Chile':("La U, segunda, visita Rancagua ante un O'Higgins golpeado","El Rancagüino","https://www.elrancaguino.cl/2026/11/20/ohiggins-vs-universidad-de-chile-previa-horario-y-como-llegan-para-la-fecha-28-del-campeonato-chileno/"),
 'Universidad Católica|Barcelona SC':("Barcelona está obligado a ganarle a Católica para seguir soñando con la Libertadores","ESPN","https://espndeportes.espn.com/futbol/ecuador/nota/_/id/17534898/universidad-catolica-vs-barcelona-por-la-liga-ecuabet-equipo-fecha-hora-y-tv-en-vivo"),
 'Pachuca|Toluca':("Pachuca se juega el boleto a la Liguilla ante un Toluca ya clasificado","Telemundo",_TEL),
 'Santos Laguna|León':("A Santos le basta un empate ante León para asegurar la Liguilla","El Siglo de Torreón","https://www.elsiglodetorreon.com.mx/noticia/2026/santos-laguna-y-la-pelea-por-la-liguilla-apertura-2026.html"),
 'Inter Miami|Columbus Crew':("Messi abre la defensa del título ante el Crew más en forma de la liga","Sports Mole",_SM+"inter-miami/preview/inter-miami-vs-columbus-crew-prediction-team-news-lineups_609351.html"),
 'U. Concepcion|Nublense':("La UdeC, en zona baja, busca repetir triunfo ante Ñublense","El Rancagüino","https://www.elrancaguino.cl/2026/11/19/u-concepcion-vs-nublense-previa-horario-y-como-llegan-para-la-fecha-28-del-campeonato-chileno/"),
 'Chapecoense|Cruzeiro':("El colista Chapecoense recibe a un Cruzeiro que suma cinco victorias seguidas","Flashscore","https://www.flashscore.com.br/noticias/futebol-brasileirao-serie-a-chapecoense-x-cruzeiro-onde-assistir-times-e-tudo-sobre-jogo-do-brasileirao/Yw4oxznm/"),
 'Pumas UNAM|Monterrey':("Pumas necesita un milagro y Rayados, solo ganar, para meterse en la Liguilla","Publimetro","https://www.publimetro.com.mx/deportes/2026/11/18/pumas-va-por-el-milagro-ante-monterrey-donde-y-a-que-hora-ver-el-partido/"),
 'Once Caldas|Atlético Nacional':("Cuadrangulares: Nacional busca revancha en Manizales","ESPN","https://espndeportes.espn.com/futbol/colombia/nota/_/id/17537831/once-caldas-vs-nacional-fecha-1-cuadrangulares-liga-betplay-equipo-fecha-hora-y-tv-en-vivo"),
 'Tigres UANL|América':("El América visita a un Tigres eliminado con la mira en el liderato","Telemundo",_TEL),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Palmeiras|Flamengo','Newcastle|Arsenal','Universidad Católica|Barcelona SC','Inter Miami|Columbus Crew']
COL.update({'Alavés':'#0057a8','Alianza Lima':'#0b1f4b','América':'#f6d30f','Bournemouth':'#da291c','Celta de Vigo':'#8ac3ee','Coquimbo Unido':'#f7c600','Deportivo La Coruña':'#0056a3','FC Dallas':'#d11241','Freiburg':'#c8102e','León':'#006a3e','New England Revolution':'#0a2240','Paderborn':'#003a7d','Philadelphia Union':'#071b2c','Portland Timbers':'#00482b','Tottenham':'#f2f2f2','U. Concepcion':'#f2c400'})
_V18='https://valorfinal.com.br/brasileirao/2026/rodada-35.md'
ACIERTOS=[
 ("Alianza Atlético vs Melgar","1-1","79 % · partido del día (mié 18)","Diario Correo","https://diariocorreo.pe/deportes/melgar-empata-1-1-con-alianza-atletico-de-sullana-noticia/"),
 ("Flamengo vs Athletico-PR","2-1","77 % · mié 18","imirante","https://m.imirante.com/esporte/brasil/2026/11/18/flamengo-bate-athletico-pr-pode-campeao-sabado"),
 ("Corinthians vs Botafogo","4-0","72 % · mié 18","ESPN","https://espndeportes.espn.com/futbol/partido/_/juegoId/401841316/botafogo-corinthians"),
 ("Cruzeiro vs Palmeiras","2-1","72 % · mié 18","imirante","https://m.imirante.com/esporte/brasil/2026/11/18/cruzeiro-vence-complica-palmeiras-briga-titulo"),
 ("Remo vs Chapecoense","2-0","73 % · mié 18","La Nación","https://www.lanacion.com.ar/deportes/canchallena/remo-vencio-2-0-a-chapecoense-por-el-brasileirao-serie-a-2026-nid18112026/"),
]
LLEGAN={
 'FC Utrecht|Cambuur':["FC Utrecht en casa: 11 goles a favor y 18 en contra en 6 partidos (4,8 goles por partido)","Cambuur fuera: 11 a favor y 7 en contra en 5 partidos","El Utrecht es 14.º y tiene la segunda peor defensa de la liga (34 goles en contra); el Cambuur suma 25 goles","Fuente: SoccerNews (tablas) y Sports Mole (previa)"],
 'NEC|PSV':["NEC en casa: 9 a favor y 12 en contra en 6 partidos (3,5 goles por partido)","PSV fuera: 19 a favor y 10 en contra en 6 partidos (4,8 goles por partido)","El NEC encajó en 19 partidos seguidos; los últimos 4 NEC–PSV sumaron 24 goles","Fuente: SoccerNews (tablas) y Sports Mole (previa)"],
 'Inter Miami|Columbus Crew':["Inter Miami en casa: 46 a favor y 31 en contra en 17 partidos (4,5 goles por partido)","Columbus fuera: 30 a favor y 33 en contra en 17 partidos (3,7 goles por partido)","Messi: 26 goles y 17 asistencias; Columbus ganó 8 de sus últimos 9","Fuente: Sports Mole (tablas MLS 2026 y previa)"],
 'Elversberg|Freiburg':["Elversberg en casa: 12 a favor y 8 en contra en 4 partidos (5 goles por partido)","Freiburg fuera: 6 a favor y 5 en contra en 4 partidos","En la Bundesliga 2026/27 se marcan 3,5 goles por partido (172 de local y 110 de visita en 81 partidos)","Fuente: SoccerNews y Sports Mole (tablas)"],
}

# ===== domingo 22-nov-2026 (rutina diaria) =====
_SM='https://www.sportsmole.co.uk/football/'
_FP='https://footballpredictions.com/footballpredictions/'
LINK={
 'Twente|Willem II':("El Twente (4.º, 30 goles) recibe al colista Willem II, que encajó 40 en 12 jornadas","footballpredictions.com",_FP+"netherlands-eredivisie-predictions/twente-vs-willem-ii-prediction-22-11-2026/"),
 'Juventus|Venezia':("La Juve, 7.ª, recibe a un Venezia que no gana fuera en 10 partidos; bajas de Yildiz y Thuram","footballpredictions.com",_FP+"serieapredictions/juventus-vs-venezia-prediction-22-11-2026/"),
 'Barcelona|Villarreal':("El Barça, líder con 48 goles, busca su cuarta victoria seguida ante el Villarreal","Sports Mole",_SM+"barcelona/race-for-the-la-liga-title/preview/barcelona-vs-villarreal-prediction-team-news-lineups_609474.html"),
 'Ajax|ADO Den Haag':("El Ajax, a un punto del líder, recibe a un ADO que lleva 20 visitas sin ganarle","Sports Mole",_SM+"ajax/preview/ajax-vs-ado-den-haag-prediction-team-news-lineups_609479.html"),
 'Sparta Rotterdam|AZ':("El AZ visita a un Sparta que ya encajó 29 goles; Meerdink llega encendido","footballpredictions.com",_FP+"netherlands-eredivisie-predictions/sparta-rotterdam-vs-az-prediction-22-11-2026/"),
 'Hull City|Brighton':("El Brighton, 2.º y con tres victorias seguidas, visita a un Hull que lleva 9 jornadas sin ganar","footballpredictions.com",_FP+"premierleaguepredictions/hull-city-vs-brighton-prediction-22-11-2026/"),
 'Bologna|Udinese':("El Bologna de Palladino suma cuatro victorias seguidas y recibe al colista Udinese","Sports Mole",_SM+"bologna/preview/bologna-vs-udinese-prediction-team-news-lineups_609467.html"),
 'Sassuolo|Genoa':("D'Aversa debuta con un Sassuolo que encadena cinco derrotas ante el Genoa","Sports Mole",_SM+"sassuolo/preview/sassuolo-vs-genoa-prediction-team-news-lineups_609480.html"),
 'Paris FC|Angers':("El Paris FC, 3.º e invicto en casa, recibe a un Angers con 3 goles en sus últimos 5 partidos","Sports Mole",_SM+"paris-fc/preview/paris-fc-vs-angers-prediction-team-news-lineups_609533.html"),
 'Augsburg|Mainz':("El Augsburg, 7 jornadas sin ganar, ante un Mainz que encadena tres derrotas","Sports Mole",_SM+"augsburg/preview/augsburg-vs-mainz-prediction-team-news-lineups_609502.html"),
 'Huachipato|Concepcion':("Huachipato, sin ganar en tres partidos, recibe a un Concepción con dos triunfos seguidos","Al Aire Libre","https://www.alairelibre.cl/futbol/campeonato-nacional/huachipato-vs-deportes-concepcion-horario-donde-ver-liga-de-primera-2026/"),
 'Racing de Santander|Real Sociedad':("La Real, 5.ª, visita El Sardinero ante un Racing que remontó en Málaga","footballpredictions.com",_FP+"primeradivisionpredictions/racing-santander-vs-real-sociedad-prediction-22-11-2026/"),
 'Go Ahead Eagles|Fortuna Sittard':("Go Ahead (8.º, 27 goles en contra) recibe a un Sittard con seis partidos sin perder","footballpredictions.com",_FP+"netherlands-eredivisie-predictions/go-ahead-eagles-vs-sittard-prediction-22-11-2026/"),
 'Lorient|Rennes':("La mejor defensa del Lorient ante un Rennes que encajó 4 o más en sus tres últimas salidas","Sports Mole",_SM+"lorient/preview/lorient-vs-rennes-prediction-team-news-lineups_609529.html"),
 'Liverpool|Manchester United':("Pochettino debuta en Anfield con un United 18.º y ocho jornadas sin ganar","footballpredictions.com",_FP+"premierleaguepredictions/liverpool-vs-manchester-united-prediction-22-11-2026/"),
 'Werder Bremen|Hamburger SV':("Nordderby: Füllkrug llega con 9 goles y el Werder sigue invicto en casa","Sports Mole",_SM+"werder-bremen/preview/werder-bremen-vs-hamburger-sv-prediction-team-news-lineups_609545.html"),
 'Manta|Delfín':("Clásico manabita en el Jocay: Manta y Delfín, cara a cara por la permanencia","El Diario","https://www.eldiario.ec/deportes/clasico-mantense-raul-duarte-y-juan-carlos-leon-cara-a-cara-por-la-permanencia-en-ligapro-18112026"),
 'AC Milan|Frosinone':("El Milan, con cuatro victorias en cinco jornadas, recibe a un Frosinone que concede 2,5 goles por partido","Sports Mole",_SM+"ac-milan/preview/ac-milan-vs-frosinone-prediction-team-news-lineups_609496.html"),
 'Osasuna|Málaga':("El Málaga, colista sin ganar y con 23 goles en contra, visita El Sadar","footballpredictions.com",_FP+"primeradivisionpredictions/osasuna-vs-malaga-prediction-22-11-2026/"),
 'Athletico-PR|Remo':("El Remo, penúltimo, desciende si no gana en la Arena da Baixada","Paraná Shop","https://www.paranashop.com.br/post/athletico-x-remo-pre-jogo-furacao-recebe-o-vice-lanterna-no-domingo-22-11"),
 'Rosario Central|Gimnasia Mendoza':("Central y Gimnasia de Mendoza se cruzan en octavos por primera vez en 44 años","La Capital","https://www.lacapital.com.ar/ovacion/rosario-central-vs-gimnasia-mendoza-el-clausura-hora-canal-y-posibles-formaciones-n10293281.html"),
 'Orense|Mushuc Runa':("Orense recibe a Mushuc Runa en Machala en un duelo clave por la permanencia","Diario Correo","https://diariocorreo.com.ec/141841/deportes/orense-recibe-a-mushuc-runa-en-un-duelo-clave-por-la-permanencia"),
 'Atalanta|Inter':("La Atalanta lleva 15 duelos sin ganar al Inter, que recupera a Lautaro","Sports Mole",_SM+"atalanta-bc/preview/atalanta-vs-inter-milan-prediction-team-news-lineups_609517.html"),
 'Marseille|Le Mans':("El Marsella encadena cinco victorias y recibe a un Le Mans que no gana hace dos meses","Sports Mole",_SM+"marseille/preview/marseille-vs-le-mans-prediction-team-news-lineups_609538.html"),
 'Getafe|Atlético de Madrid':("El Atlético, 3.º y con cuatro victorias seguidas fuera, visita a un Getafe sin Gudelj","footballpredictions.com",_FP+"primeradivisionpredictions/getafe-vs-atletico-madrid-prediction-22-11-2026/"),
 'Sporting Cristal|Cienciano':("Cristal debe ganarle a Cienciano para pelear el Clausura en la última fecha","Líbero","https://libero.pe/futbol-peruano/sporting-cristal/2026/11/21/hora-juega-sporting-cristal-vs-cienciano-canal-de-transmision-en-vivo-donde-ver-partido-de-liga-1-clausura-1807638"),
 'Sport Huancayo|Universitario':("Huancayo, líder, gana el Clausura si vence a una U sin Lapadula","365Scores","https://www.365scores.com/es/news/asi-llega-universitario-a-huancayo-liga/"),
 'Colo-Colo|U. Catolica':("Colo-Colo, ya campeón, recibe sin Correa ni Aquino a una UC que pelea el cupo Chile 2","RedGol","https://redgol.cl/colocolo/colo-colo-tiene-cuatro-bajas-para-el-clasico-con-universidad-catolica"),
 'Fluminense|Mirassol':("El Fluminense, 4.º y con cuatro triunfos en cinco, recibe al Mirassol en el Maracaná","Fútbol Total","https://futboltotal.futbol/partido/fluminense-vs-mirassol-brasileirao-2026-11-22"),
 'LDU Quito|Aucas':("Superclásico sin hinchas de Aucas en el Rodrigo Paz; en la ida empataron 1-1","Primicias","https://www.primicias.ec/deportes/ligapro/liga-de-quito/liga-quito-ldu-prohibicion-entrada-hinchas-aucas-superclasico-137291/"),
 'River Plate|Lanus':("River, sin Montiel ni Aníbal Moreno, ante un Lanús que le ganó 5 de los últimos 6 cruces","Río Negro","https://www.rionegro.com.ar/deportes/river-vs-lanus-por-los-octavos-de-final-del-clausura-formaciones-hora-y-tv-4807875/"),
 'Bragantino|Vasco da Gama':("Bragantino y Vasco, igualados a 47 puntos; el Vasco ganó 4 de sus últimos 5","Fútbol Total","https://futboltotal.futbol/partido/rb-bragantino-vs-vasco-da-gama-brasileirao-2026-11-22"),
 'Guadalajara|Cruz Azul':("Chivas y Cruz Azul se juegan el liderato en el Akron en la última jornada","Nación Fútbol","https://www.nacionfutbol.com.mx/liga-mx/gabriel-milito-le-pone-un-si-es-posible-a-cruz-azul-el-verdugo-de-sus-dos-liguillas-20261121.html"),
 'D. Limache|La Serena':("Limache, 4.º, recibe a La Serena, que le ganó 4-1 en la ida, con la Sudamericana en juego","Al Aire Libre","https://www.alairelibre.cl/futbol/campeonato-nacional/deportes-limache-vs-la-serena-horario-donde-ver-liga-de-primera-2026/"),
 'Instituto Cordoba|Huracan':("Instituto, 1.º de su zona y con cinco partidos sin perder, recibe a Huracán en el Kempes","El Periódico","https://el-periodico.com.ar/deportes/liga-profesional--instituto-recibe-a-huracan-en-el-kempes-por-los-octavos-de-final_a6b0232199e41dc7ceeed82a1"),
 'Querétaro|Necaxa':("Querétaro, con cinco derrotas seguidas, recibe a un Necaxa 17.º","Fútbol Total","https://futboltotal.futbol/partido/club-queretaro-vs-necaxa-liga-mx-2026-11-23"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Liverpool|Manchester United','Atalanta|Inter','LDU Quito|Aucas','Sport Huancayo|Universitario']
COL.update({'Twente':'#d50032','Brighton':'#0057b8','Mainz':'#c3141e','Racing de Santander':'#00843d','Málaga':'#5ba4d8','Mushuc Runa':'#c8102e','Atlético de Madrid':'#cb3524','Colo-Colo':'#f2f2f2','Querétaro':'#1d3f8f','Go Ahead Eagles':'#e30613','Fortuna Sittard':'#f7d117'})
ACIERTOS=[
 ("FC Utrecht vs Cambuur","2-3","92 % · partido del día (sáb 21)","Sporza","https://sporza.be/nl/sport/voetbal/~3338980/"),
 ("NEC vs PSV","1-4","92 % · sáb 21","Sporza","https://sporza.be/nl/sport/voetbal/~3338884/"),
 ("Inter Miami vs Columbus Crew","0-3","91 % · sáb 21","ESPN","https://www.espn.com/soccer/report/_/gameId/401933739"),
 ("Feyenoord vs Excelsior","2-3","88 % · sáb 21","Sporza","https://sporza.be/nl/sport/voetbal/~3338941/"),
 ("Union Berlin vs RB Leipzig","1-5","84 % · sáb 21","Bundesliga.com","https://www.bundesliga.com/de/bundesliga/spieltag/2026-2027/10"),
]
LLEGAN={
 'Go Ahead Eagles|Fortuna Sittard':["Go Ahead en casa: 14 goles a favor y 8 en contra en 5 partidos (4,4 goles por partido)","Sittard fuera: 12 a favor y 9 en contra en 6 partidos (3,5 goles por partido)","Go Ahead promedia 2,0 goles a favor y 2,3 en contra en 12 jornadas; Sittard lleva 6 partidos oficiales sin perder","Fuente: SoccerNews (tablas) y kickoff.co.uk / Sports Mole (previa)"],
 'Twente|Willem II':["Twente en casa: 12 a favor y 7 en contra en 6 partidos","Willem II fuera: 6 a favor y 23 en contra en 6 partidos (4,8 goles por partido)","Willem II es colista sin ganar (11-40) y viene de perder 0-7 con el PSV; Weghorst lleva 9 goles","Fuente: SoccerNews (tablas) y footballpredictions.com (previa)"],
 'Sparta Rotterdam|AZ':["Sparta en casa: 9 a favor y 14 en contra en 6 partidos (3,8 goles por partido)","AZ fuera: 11 a favor y 8 en contra en 6 partidos","El Sparta ya encajó 29 goles; el AZ ganó 4-3 al Groningen antes del parón","Fuente: SoccerNews (tablas) y footballpredictions.com (previa)"],
 'Augsburg|Mainz':["Augsburg en casa: 9 a favor y 7 en contra en 5 partidos","Mainz fuera: 11 a favor y 7 en contra en 4 partidos (4,5 goles por partido)","El Augsburg encajó 2 o más goles en 6 de sus últimos 7 partidos de liga","Fuente: SoccerNews / Sports Mole (tablas y previa)"],
}

# ===== lunes 23-nov-2026 (rutina diaria, sellado 05:37 ECU) =====
_FP='https://footballpredictions.com/footballpredictions/'
LINK={
 'Monza|Fiorentina':("El Monza, 18.º y con cuatro derrotas seguidas, recibe a una Fiorentina que está dos puntos arriba","footballpredictions.com",_FP+"serieapredictions/monza-vs-fiorentina-prediction-23-11-2026/"),
 'Brentford|Everton':("El Brentford, sin Igor Thiago (expulsado), recibe a un Everton que ganó sus últimos tres","Brentford FC","https://www.brentfordfc.com/en/news/match-previews-brentford-v-everton-premier-league-23-11-2026"),
 'Levante|Elche':("Duelo directo por la permanencia: Levante y Elche, separados por un punto","Comuniate","https://www.comuniate.com/noticias/39203/levante-elche-previa-alineaciones-probables-y-consejos-fantasy-jornada-13-de-laliga"),
 'Gimnasia LP|Newells Old Boys':("Octavos del Clausura: Newell's llega al Bosque con una sola victoria en 8 salidas","La Capital","https://www.lacapital.com.ar/newells-no-es-favorito-contra-gimnasia-pero-tiene-que-gritar-victoria-el-bosque-platense-n10292536.html"),
 'Internacional|Vitória':("El Inter, 17.º y en descenso, recibe al Vitória, que está tres puntos arriba","Valor Final","https://valorfinal.com.br/brasileirao/2026/jogos/internacional-x-vitoria"),
 'Botafogo|São Paulo':("El São Paulo, 12.º, llega con cuatro partidos sin ganar ante un Botafogo dos puntos abajo","Valor Final","https://valorfinal.com.br/brasileirao/2026/jogos/botafogo-x-sao-paulo"),
 'Santos|Grêmio':("El Grêmio, 18.º y en descenso, visita a un Santos que ya tiene la permanencia asegurada","Valor Final","https://valorfinal.com.br/brasileirao/2026/jogos/santos-x-gremio"),
 'St Louis City|Los Angeles FC':("Playoffs MLS: el St. Louis, 3.º del Oeste, recibe a un LAFC que llega como 6.º","LAFC.com","https://www.lafc.com/news/preview-lafc-st-louis-city-sc-2026-mls-cup-playoffs-round-one-best-of-3-series-game-1-november-23"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Brentford|Everton','St Louis City|Los Angeles FC','Gimnasia LP|Newells Old Boys']
COL.update({'Fiorentina':'#5b2a86','Brentford':'#e30613','Everton':'#003399','Elche':'#0a7a3d','Gimnasia LP':'#1d3f8f','Internacional':'#c8102e','Vitória':'#c8102e','São Paulo':'#f2f2f2','Grêmio':'#0d80bf','St Louis City':'#d22630','Los Angeles FC':'#141414'})
ACIERTOS=[
 ("Twente vs Willem II","2-1","90 % · dom 22 · marcador exacto","Sports Mole","https://www.sportsmole.co.uk/football/eredivisie/fc-twente-vs-willem-ii_game_263230.html"),
 ("Sparta Rotterdam vs AZ","1-5","89 % · dom 22","Sports Mole","https://www.sportsmole.co.uk/football/eredivisie/sparta-rotterdam-vs-az_game_263250.html"),
 ("Augsburg vs Mainz","3-1","88 % · dom 22","Bundesliga.com","https://www.bundesliga.com/de/bundesliga/spieltag/2026-2027/10/fc-augsburg-vs-1-fsv-mainz-05/liveticker"),
 ("Racing de Santander vs Real Sociedad","3-2","88 % · dom 22","t-online","https://www.t-online.de/sport/live-ticker/fussball/la-liga/sdc_fm-59029/osasuna-malaga-cf-la-liga-im-liveticker.html"),
 ("AC Milan vs Frosinone","5-1","86 % · dom 22","Fantacalcio","https://www.fantacalcio.it/serie-a/calendario/12/2026-27/milan-frosinone/18070"),
 ("Atalanta vs Inter","4-4","84 % · dom 22","Fantacalcio","https://www.fantacalcio.it/serie-a/calendario/12/2026-27/atalanta-inter/18065"),
]
LLEGAN={
 'Monza|Fiorentina':["Monza en casa: 9 goles a favor y 9 en contra en 5 partidos (3,6 goles por partido)","Fiorentina fuera: 10 a favor y 12 en contra en 5 partidos (4,4 goles por partido)","Monza perdió sus últimos 4 de liga; la Fiorentina viene de 2-2, 4-2 y 2-2","Fuente: tablas casa/fuera del portal y footballpredictions.com (previa)"],
 'Levante|Elche':["Levante en casa: 13 a favor y 12 en contra en 5 partidos (5 goles por partido)","Elche fuera: 10 a favor y 6 en contra en 6 partidos","Duelo directo por la permanencia: Levante 18.º (11 pts) y Elche 19.º (10 pts)","Fuente: tablas casa/fuera del portal y Comuniate (previa)"],
 'St Louis City|Los Angeles FC':["St. Louis en casa: 36 a favor y 23 en contra en 17 partidos (3,5 goles por partido)","LAFC fuera: 20 a favor y 22 en contra en 17 partidos","St. Louis encajó 10 goles en sus últimos 5; LAFC, 9 en los suyos","Fuente: tablas casa/fuera del portal, kickoff.co.uk y LAFC.com"],
}

# ===== martes 24-nov-2026 (rutina diaria, sellado 05:48 ECU) =====
LINK={
 'Chapecoense|Palmeiras':("Brasileirão, fecha 37: la Chapecoense, último y ya descendido, recibe al Palmeiras, 2.º","Valor Final","https://valorfinal.com.br/brasileirao/jogos/chapecoense-x-palmeiras"),
 'Millonarios|Bucaramanga':("Sin Cuadrado ni Mackalister Silva: las bajas de Millonarios para recibir al Bucaramanga en El Campín","Oronoticias","https://oronoticias.tv/deportes/sin-cuadrado-ni-mackalister-silva-las-bajas-de-millonarios-para-recibir-al-bucaramanga-en-el-campin/"),
 'América de Cali|Deportivo Cali':("Estas son las formaciones que tendrían América y Deportivo Cali para el clásico","El País (Cali)","https://www.elpais.com.co/deportes/america-de-cali/estas-serian-las-formaciones-titulares-del-america-y-deportivo-cali-que-tendrian-varias-novedades-para-el-clasico-de-este-martes-2345.html"),
 'San Jose Earthquakes|Houston Dynamo':("Playoffs MLS: las 5 claves del San José–Houston, primer partido de la serie","MLSsoccer.com","https://www.mlssoccer.com/playoffs/2026/news/san-jose-earthquakes-vs-houston-dynamo-5-biggest-storylines-for-western-conference-round-one"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['San Jose Earthquakes|Houston Dynamo','América de Cali|Deportivo Cali','Chapecoense|Palmeiras','Millonarios|Bucaramanga']
COL.update({'San Jose Earthquakes':'#0067b1','Houston Dynamo':'#f68712','Chapecoense':'#00843d','Palmeiras':'#006437','Millonarios':'#0a2a66','Bucaramanga':'#f6d11b','América de Cali':'#c8102e','Deportivo Cali':'#0b7a3a'})
ACIERTOS=[
 ("Monza vs Fiorentina","3-0","88 % · lun 23 · partido del día","Fantacalcio","https://www.fantacalcio.it/serie-a/calendario/12/2026-27/monza-fiorentina/18071"),
 ("Levante vs Elche","1-1","85 % · lun 23 · marcador exacto","Diario de Alicante","https://diariodealicante.net/levante-elche-empate-requena-revivo-goleadores/"),
 ("St. Louis City vs LAFC","3-2","81 % · lun 23","MLSsoccer.com","https://www.mlssoccer.com/news/st-louis-city-sc-hold-off-lafc-to-earn-historic-playoff-win"),
 ("Botafogo vs São Paulo","1-1","74 % · lun 23 · marcador exacto","Gazeta Esportiva","https://www.gazetaesportiva.com/campeonatos/brasileiro-serie-a/botafogo-x-sao-paulo-brasileirao-23-11-2026/"),
 ("Internacional vs Vitória","2-5","73 % · lun 23","Internacional","https://internacional.com.br/noticias/masculino/inter-e-superado-no-beira-rio-1"),
 ("Brentford vs Everton","4-0","70 % · lun 23","ESPN","https://www.espn.com/soccer/report/_/gameId/401879237"),
]
LLEGAN={
 'San Jose Earthquakes|Houston Dynamo':["San José en casa: 30 goles a favor y 26 en contra en 17 partidos (3,3 goles por partido)","Houston fuera: 24 a favor y 28 en contra en 17 partidos (3,1 goles por partido)","Preston Judd hizo 17 goles en la temporada regular; Guilherme, 16 goles y 10 asistencias para Houston","Fuente: tablas casa/fuera del portal (Sports Mole) y MLSsoccer.com (previa)"],
}

# ===== miércoles 25-nov-2026 (rutina diaria, sellado 05:41 ECU) =====
LINK={
 'Atletico MG|Corinthians':("Brasileirão, cierre de la 36ª: Atlético-MG recibe al Corinthians en el Arena MRV","O Tempo","https://www.otempo.com.br/sports/atletico/2026/11/24/atletico-x-corinthians-onde-assistir-provaveis-escalacoes-e-mais-sobre-a-partida-pelo-brasileirao"),
 'Santa Fe|Once Caldas':("Santa Fe vs. Once Caldas: hora y dónde ver el partido en El Campín por los cuadrangulares","Infobae Colombia","https://www.infobae.com/colombia/deportes/2026/11/25/santa-fe-vs-once-caldas-hora-y-donde-ver-el-partido-en-el-campin-por-los-cuadrangulares-de-la-liga-betplay/"),
 'Boca Juniors|Independiente Rivadavia':("Boca e Independiente Rivadavia cierran los octavos del Clausura: hora, TV y formaciones","Los Andes","https://www.losandes.com.ar/deportes/boca-e-independiente-rivadavia-dirimen-el-ultimo-duelo-octavos-final-hora-tv-formaciones-n6015470"),
 'Barcelona SC|Independiente del Valle':("Barcelona SC vs. Independiente del Valle: el partido pendiente de la LigaPro","El Universo","https://www.eluniverso.com/deportes/campeonato-ecuatoriano/cuando-a-que-hora-y-donde-ver-en-vivo-barcelona-sc-vs-independiente-del-valle-el-partido-pendiente-de-la-liga-pro-nota/"),
 'Toluca|Atlas':("Toluca vs Atlas: horario y dónde ver la ida de los cuartos de final del Apertura 2026","Infobae México","https://www.infobae.com/mexico/deportes/2026/11/24/toluca-vs-atlas-horario-y-donde-ver-en-vivo-el-partido-de-ida-de-los-cuartos-de-final-del-apertura-2026/"),
 'Atlético Nacional|Independiente Medellín':("Nacional vs. Medellín por la fecha 2 de cuadrangulares: hora y TV","ESPN","https://espndeportes.espn.com/futbol/colombia/nota/_/id/17556226/nacional-vs-medellin-fecha-2-cuadrangulares-liga-betplay-equipo-fecha-hora-y-tv-en-vivo"),
 'Monterrey|América':("Rayados vs. América: dónde y a qué hora ver la ida de los cuartos de final del Apertura 2026","Publimetro México","https://www.publimetro.com.mx/deportes/2026/11/24/rayados-vs-america-donde-y-a-que-hora-ver-en-vivo-la-ida-de-los-4tos-de-final-del-apertura-2026/"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Barcelona SC|Independiente del Valle','Boca Juniors|Independiente Rivadavia','Atlético Nacional|Independiente Medellín','Atletico MG|Corinthians']
COL.update({'Toluca':'#d50032','Atlas':'#b0001e','Monterrey':'#0a2a66','América':'#f5d000','Atletico MG':'#111111','Corinthians':'#f2f2f2','Santa Fe':'#c8102e','Once Caldas':'#f2f2f2','Boca Juniors':'#00338d','Independiente Rivadavia':'#003f87','Barcelona SC':'#f6d11b','Independiente del Valle':'#0b0b0b','Atlético Nacional':'#007a33','Independiente Medellín':'#c8102e'})
ACIERTOS=[
 ("San José Earthquakes vs Houston Dynamo","2-1","84 % · mar 24 · partido del día","TSN (AP)","https://www.tsn.ca/soccer/mls/article/vieira-and-lowen-score-as-quakes-beat-dynamo-in-game-1/"),
 ("Chapecoense vs Palmeiras","3-0","76 % · mar 24","ESPN","https://www.espn.com/soccer/match/_/gameId/401841335"),
 ("Millonarios vs Bucaramanga","4-1","66 % · mar 24","Infobae","https://www.infobae.com/colombia/2026/11/24/millonarios-vs-atletico-bucaramanga-en-vivo-los-equipos-buscan-sus-primeros-tres-puntos-en-los-cuadrangulares-semifinales-de-la-liga-betplay/"),
 ("América de Cali vs Deportivo Cali","2-1","66 % · mar 24","Noticias Caracol","https://www.noticiascaracol.com/golcaracol/futbol-colombiano/america-con-doblete-de-tomas-angel-gano-el-clasico-y-es-lider-de-su-grupo-2-1-sobre-cali-rg10"),
]
LLEGAN={
 'Monterrey|América':["Monterrey en casa: 16 goles a favor y 11 en contra en 8 partidos (3,4 goles por partido); goleó 6-1 a Juárez","América fuera: 23 a favor y 16 en contra en 9 partidos (4,3 goles por partido)","Rayados llega con dos triunfos seguidos de visita; el América, con 5 partidos sin ganar","Fuente: tablas casa/fuera del portal y Fútbol Total (resultados del Apertura 2026)"],
 'Toluca|Atlas':["Toluca en casa: 22 goles a favor y 11 en contra en 8 partidos (4,1 goles por partido)","Atlas fuera: 17 a favor y 12 en contra en 8 partidos; 4 de sus últimos 5 partidos tuvieron 3 goles o más","En la fase regular, Toluca le ganó 5-2 al Atlas en el Nemesio Díez (12-sep)","Fuente: tablas casa/fuera del portal, Fútbol Total y El Imparcial"],
}

# ===== jueves 26-nov-2026 (rutina diaria, sellado 05:37 ECU) =====
LINK={
 'São Paulo|Remo':("São Paulo recibe a Remo para volver a ganar en el Brasileño","Rádio Itatiaia","https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/brasileirao-serie-a/sao-paulo-recebe-remo-para-voltar-a-vencer-no-brasileiro/"),
 'Pachuca|Guadalajara':("Pachuca vs Chivas: el Rebaño no pierde en el Hidalgo desde 2022","Excélsior","https://www.excelsior.com.mx/deportes/pachuca-vs-chivas-rebano-no-pierde-hidalgo-desde-2022"),
 'León|Cruz Azul':("Cruz Azul va a León sin suspendidos y con una deuda pendiente en la Liga MX","Nación Fútbol","https://www.nacionfutbol.com.mx/liga-mx/cruz-azul/cruz-azul-va-a-leon-sin-suspendidos-y-la-deuda-pendiente-que-tiene-en-liga-mx-20261126.html"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['León|Cruz Azul','Pachuca|Guadalajara','São Paulo|Remo']
COL.update({'São Paulo':'#f2f2f2','Remo':'#0a2a66','Pachuca':'#0a2a66','Guadalajara':'#c8102e','León':'#006a3e','Cruz Azul':'#0047ab'})
ACIERTOS=[
 ("Toluca vs Atlas","2-0","87 % · mié 25","La Opinión","https://laopinion.com/2026/11/25/toluca-da-el-primer-golpe-en-la-liguilla-del-adios-de-mohamed-sobre-el-atlas-2-0/"),
 ("Atlético Nacional vs Independiente Medellín","3-1","77 % · mié 25","Colombia.com","https://www.colombia.com/futbol/liga-colombiana/asi-termino-el-clasico-paisa-entre-nacional-y-medellin-614254"),
 ("Atlético-MG vs Corinthians","1-1","74 % · mié 25 · marcador exacto","CartaCapital","https://www.cartacapital.com.br/esporte/com-um-a-menos-atletico-mg-empata-com-corinthians-na-arena-mrv/"),
 ("Santa Fe vs Once Caldas","3-0","72 % · mié 25","El Universal","https://www.eluniversal.com.co/deportes/2026/11/25/goleada-cardenal-en-el-campin-santa-fe-vence-a-once-caldas-y-se-mete-en-la-pelea-del-grupo-a/"),
 ("Barcelona SC vs Independiente del Valle","1-1","71 % · mié 25 · marcador exacto","Extra","https://www.extra.ec/noticia/deportes/barcelona-sc-independiente-valle-resultado-hexagonal-ligapro-2026-168944.html"),
 ("Boca Juniors vs Independiente Rivadavia","2-0","65 % · mié 25","La Nación","https://www.lanacion.com.ar/deportes/canchallena/boca-juniors-vencio-por-2-0-a-independiente-rivadavia-por-el-torneo-clausura-2026-nid25112026/"),
]
LLEGAN={
 'León|Cruz Azul':["León en casa: 14 goles a favor y 11 en contra en 8 partidos (3,1 goles por partido)","Cruz Azul fuera: 18 a favor y 14 en contra en 9 partidos (3,6 goles por partido); 2.ª mejor ofensiva del torneo (37 goles)","En la fase regular (J15, 1-nov) Cruz Azul ganó 2-1 a León en el Estadio Banorte","Fuente: tablas casa/fuera del portal, Telemundo y SI"],
 'Pachuca|Guadalajara':["Pachuca en casa: 15 a favor y 13 en contra en 8 partidos (3,5 goles por partido); llega con 4 triunfos seguidos","Chivas fuera: 11 a favor y 6 en contra en 8 partidos; invicto de visita en el Apertura (3 victorias y 5 empates)","Salomón Rondón (Pachuca) fue campeón de goleo con 17 goles","Fuente: tablas casa/fuera del portal, Excélsior y López-Dóriga"],
}

# ===== viernes 27-nov-2026 (rutina diaria, sellado 06:04 ECU) =====
LINK={
 'Groningen|Willem II':("Lukkien vuelve al banquillo: el Groningen busca ante el colista Willem II cortar su mala racha","GIC","https://www.gic.nl/sport/lukkien-terug-op-de-bank-fc-groningen-wil-tegen-willem-ii-de-ommekeer-inzetten"),
 'Delfín|Orense':("Orense visita a Delfín en Manta obligado a ganar: ambos con 39 puntos en el descenso","Diario Correo","https://diariocorreo.com.ec/142068/deportes/orense-visita-a-delfin-con-la-consigna-de-los-3-puntos"),
 'Werder Bremen|Borussia Monchengladbach':("En el Werder se habla de Europa por primera vez antes de recibir al colista Gladbach","DeichStube","https://www.deichstube.de/news/werder-bremen-vor-gladbach-spiel-erstmals-europa-live-ticker-borussia-moenchengladbach-liveticker-zr-94610190.html"),
 'Venezia|Bologna':("Venezia-Bologna abre la jornada 13: alineaciones probables y dónde verlo","Tuttosport","https://www.tuttosport.com/news/calcio/serie-a/2026/11/27-152872193/venezia-bologna_probabili_formazioni_e_diretta_dove_si_vede_in_tv_e_streaming"),
 'Brest|Paris FC':("El Paris FC, segundo tras el PSG, visita a un Brest ambicioso en la parte alta","AfricaFootUnited","https://africafootunited.com/brest-paris-fc-le-dauphin-du-psg-defie-un-brest-ambitieux-dans-un-choc-du-haut-de-tableau/"),
 'Nottingham Forest|Chelsea':("Nottingham Forest-Chelsea: ¿agravará el Chelsea su mal momento?","Goal","https://goal.com/es/noticias/nottingham-forest-contra-chelsea-previa-de-la-premier-league-y-todo-lo-que-debes-saber/blt1001c2adc3b5a055"),
 'Levante|Racing de Santander':("Levante y Racing, mismo objetivo con rachas opuestas","Infobae (EFE)","https://www.infobae.com/espana/agencias/2026/11/26/levante-y-racing-mismo-objetivo-con-rachas-opuestas/"),
 'Maritimo|Nacional':("João Henriques (Nacional): el derbi con el Marítimo es un partido diferente y especial","Flashscore (Lusa)","https://www.flashscore.pt/noticias/futebol-liga-portugal-betclic-joao-henriques-nacional-diz-que-derbi-com-maritimo-e-um-jogo-diferente-e-especial/ruEKohYp/"),
 'Deportivo Cuenca|Manta':("Manta FC busca dar el golpe ante Deportivo Cuenca en la fecha 8 del hexagonal de descenso","El Diario","https://www.eldiario.ec/deportes/manta-fc-busca-dar-el-golpe-ante-deportivo-cuenca-en-la-fecha-8-del-hexagonal-de-descenso-26112026/"),
 'Fluminense|Cruzeiro':("El Cruzeiro visita al Fluminense en el Maracaná para asegurar el 3.er puesto","O Tempo","https://www.otempo.com.br/sports/cruzeiro/2026/11/27/cruzeiro-encara-fluminense-maracana-para-confirmar-colocacao-brasileiro"),
 'Deportivo Cali|Bucaramanga':("Cali y Bucaramanga, al borde: la fecha 3 de cuadrangulares define su supervivencia","ClaroSports","https://www.clarosports.com/colombia/liga-bet-play/deportivo-cali-y-bucaramanga-al-borde-de-la-cuerda-floja-la-fecha-3-de-cuadrangulares-define-su-supervivencia/"),
 'Columbus Crew|Inter Miami':("Columbus Crew vs Inter Miami: Messi, obligado a ganar para seguir en los playoffs","ClaroSports","https://www.clarosports.com/us/columbus-crew-vs-inter-miami-con-messi-obligado-a-ganar-para-seguir-en-los-playoffs/"),
 'Millonarios|América de Cali':("Millonarios vs América, fecha 3 de cuadrangulares: horario, TV y claves en El Campín","ESPN Deportes","https://espndeportes.espn.com/futbol/colombia/nota/_/id/17565247/millonarios-vs-america-fecha-3-cuadrangulares-liga-betplay-equipo-fecha-hora-y-tv-en-vivo"),
 'Real Salt Lake|Vancouver Whitecaps':("Tres partidos sin marcar: RSL debe superar la presión del Vancouver para seguir vivo","KSL Sports","https://sports.ksl.com/mls/real-salt-lake/three-matches-zero-goals-rsl-must-solve-vancouvers-press-to-survive/579210"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Columbus Crew|Inter Miami','Nottingham Forest|Chelsea','Millonarios|América de Cali','Delfín|Orense']
COL.update({'Groningen':'#0b8a3e','Willem II':'#c8102e','Delfín':'#1d3f8f','Orense':'#00843d','Werder Bremen':'#1d9053','Borussia Monchengladbach':'#111111',
 'Venezia':'#111111','Bologna':'#a6192e','Brest':'#e30613','Paris FC':'#1a2a5a','Nottingham Forest':'#dd0000','Chelsea':'#034694','Levante':'#1f2f6b','Racing de Santander':'#0b6b3a',
 'Maritimo':'#0b6b3a','Nacional':'#111111','Deportivo Cuenca':'#c8102e','Manta':'#1d5fbf','Fluminense':'#7a1f3d','Cruzeiro':'#1d3f8f','Deportivo Cali':'#0b7a3a','Bucaramanga':'#f6d11b',
 'Columbus Crew':'#fedd00','Inter Miami':'#111111','Millonarios':'#0a2a66','América de Cali':'#c8102e','Real Salt Lake':'#b30838','Vancouver Whitecaps':'#0a2240'})
ACIERTOS=[
 ("León vs Cruz Azul","0-4","84 % · partido del día del jueves 26","Sports Illustrated","https://www.si.com/mx/liga-mx/cruz-azul-aplasta-al-leon-y-pone-un-pie-en-las-semifinales-del-apertura-2026"),
 ("Pachuca vs Guadalajara","2-1","78 % · jue 26","Claro Sports","https://www.clarosports.com/futbol/liga-mx/idrissi-sentencia-a-chivas-pachuca-remonta-con-un-golazo-al-92-y-toma-ventaja-en-la-ida-de-cuartos-de-final/"),
 ("São Paulo vs Remo","3-1","74 % · jue 26","CNN Brasil","https://www.cnnbrasil.com.br/esportes/futebol/sao-paulo/em-despedida-melancolica-sao-paulo-sofre-mas-vence-o-remo-no-morumbis/"),
]
LLEGAN={
 'Groningen|Willem II':["Groningen en casa: 14 goles a favor y 17 en contra en 7 partidos (4,4 goles por partido)","Willem II fuera: 7 a favor y 25 en contra en 7 partidos; es el equipo más goleado a domicilio de la Eredivisie","Willem II es último sin victorias en liga (0-3-10, 42 goles en contra)","Fuente: tablas casa/fuera del portal y Sports Mole"],
 'Levante|Racing de Santander':["Levante en casa: 14 goles a favor y 13 en contra en 6 partidos (4,5 goles por partido)","Racing fuera: 6 a favor y 19 en contra en 6 partidos; solo ganó 1 de sus 6 salidas","El Racing es 7.º con 17 puntos pese a su diferencia de goles de 20-32","Fuente: tablas casa/fuera del portal, Comuniate y Fútbol Total"],
 'Werder Bremen|Borussia Monchengladbach':["Werder en casa: 14 goles a favor y 5 en contra en 5 partidos; 13 de 15 puntos posibles","Gladbach fuera: 5 a favor y 15 en contra en 5 partidos; es colista con 4 puntos","El Werder viene de golear 4-0 al Hamburgo y lidera la Bundesliga en goles a balón parado","Fuente: tablas casa/fuera del portal y Bundesliga.com"],
 'Columbus Crew|Inter Miami':["Columbus en casa (fase regular): 29 a favor y 19 en contra en 17 partidos; ganó sus últimos 4 en casa","Inter Miami fuera: 34 a favor y 28 en contra en 17 partidos (3,6 goles por partido)","Columbus ganó 0-3 el juego 1 en Miami; el Miami juega sin Gonzalo Luján (expulsado)","Fuente: tablas casa/fuera del portal, MLSsoccer.com y 101 Great Goals"],
}

# titular (en español), medio, url — sábado 28-nov-2026 (rutina diaria). Previas abiertas recopiladas el 28-nov; titulares redactados en español a partir de cada medio.
LINK={
 'Real Betis|Rayo Vallecano':('Alineaciones probables y previa del Betis-Rayo Vallecano de la jornada 14','Comuniate','https://www.comuniate.com/partido/26/7/14/betis-rayo-vallecano'),
 'Frosinone|Parma':('Frosinone vs Parma: previa, pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/frosinone/preview/frosinone-vs-parma-prediction-team-news-lineups_609825.html'),
 'Mainz|Union Berlin':('Mainz 05 vs Union Berlin: previa, pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/mainz-05/preview/mainz-vs-union-berlin-prediction-team-news-lineups_609964.html'),
 'Hamburger SV|Bayern Munich':('Hamburger SV vs Bayern Múnich: previa, pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/hamburger-sv/bundesliga-title-race/preview/hamburger-sv-vs-bayern-prediction-team-news-lineups_609927.html'),
 'FC Koln|Elversberg':('FC Köln vs Elversberg: previa, pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/fc-koln/preview/fc-koln-vs-elversberg-prediction-team-news-lineups_609970.html'),
 'Paderborn|Schalke 04':('SC Paderborn vs Schalke 04: previa, pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/schalke-04/preview/sc-paderborn-vs-schalke-prediction-team-news-lineups_609922.html'),
 'Manchester United|Brentford':('Man United-Brentford: cuotas, novedades de plantilla y duda de Bruno Fernandes','RotoWire','https://www.rotowire.com/betting/soccer/game/manchester-united-vs-brentford-odds-2026-11-28-2645312'),
 'Leeds United|Coventry City':('Leeds-Coventry, jornada 12 de la Premier: previa, bajas y pronóstico','Onside','https://onsidearena.com/match/leeds-vs-coventry-city-gw12-117'),
 'Málaga|Athletic Club':('Alineaciones probables y previa del Málaga-Athletic Club de la jornada 14','Comuniate','https://www.comuniate.com/partido/6/14/malaga-athletic-club'),
 'Excelsior|Telstar':('Previa Excelsior–Telstar: pronóstico, noticias de los equipos y alineaciones (Eredivisie J14)','Sports Mole','https://www.sportsmole.co.uk/football/sbv-excelsior/preview/excelsior-vs-telstar-prediction-team-news-lineups_609968.html'),
 'Arouca|Rio Ave':('Previa Arouca–Rio Ave: pronóstico, noticias de los equipos y alineaciones (Liga Portugal J12)','Sports Mole','https://www.sportsmole.co.uk/football/arouca/preview/arouca-vs-rio-ave-prediction-team-news-lineups_609954.html'),
 'Moreirense|Santa Clara':('Moreirense (9º) recibe al cuarto, Santa Clara, sin sus centrales sancionados Pacheco y Emanuel Moreira','Sports Mole','https://www.sportsmole.co.uk/football/moreirense/preview/moreirense-vs-santa-clara-prediction-team-news-lineups_609955.html'),
 'Angers|Lens':('Previa Angers–Lens: pronóstico, noticias de los equipos y alineaciones (Ligue 1 J12)','Sports Mole','https://www.sportsmole.co.uk/football/angers/preview/angers-vs-lens-prediction-team-news-lineups_609963.html'),
 'Universidad Católica|Independiente del Valle':('Católica vs. Independiente del Valle en la fecha 8: duelo de Liga Pro con aire de final anticipada de la Copa Ecuador','El Universo','https://www.eluniverso.com/deportes/futbol/universidad-catolica-vs-independiente-del-valle-por-la-fecha-8-un-duelo-de-liga-pro-con-sabor-a-final-anticipada-de-la-copa-ecuador-2026-nota/'),
 'Torino|Lazio':('Torino vs Lazio: previa, pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/torino/preview/torino-vs-lazio-prediction-team-news-lineups_609919.html'),
 'Ipswich Town|Aston Villa':('Ipswich-Aston Villa: cuotas y novedades; Leif Davis vuelve al once','RotoWire','https://www.rotowire.com/betting/soccer/game/ipswich-town-vs-aston-villa-odds-2026-11-28-2645310'),
 'Elche|Atlético de Madrid':('Alineaciones probables y previa del Elche-Atlético de la jornada 14','Comuniate','https://www.comuniate.com/partido/26/3/14/elche-atletico'),
 'VfB Stuttgart|Eintracht Frankfurt':('Stuttgart vs Eintracht Frankfurt: previa, pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/stuttgart/preview/stuttgart-vs-frankfurt-prediction-team-news-lineups_609969.html'),
 'Charlotte FC|Chicago Fire':('Chicago Fire busca empatar la serie al mejor de 3 en el Juego 2 ante Charlotte FC','Chicago Fire FC (sitio oficial)','https://www.chicagofirefc.com/news/matchday-chicago-fire-fc-looks-to-even-round-one-best-of-3-series-in-game-2-against-charlotte-fc'),
 'PSV|Go Ahead Eagles':('Previa PSV–Go Ahead Eagles: pronóstico, noticias de los equipos y alineaciones (Eredivisie J14)','Sports Mole','https://www.sportsmole.co.uk/football/psv-eindhoven/preview/psv-vs-go-ahead-eagles-prediction-team-news-lineups_609867.html'),
 'Academico Viseu|Alverca':('Previa Académico de Viseu–Alverca: pronóstico, noticias de los equipos y alineaciones (Liga Portugal J12)','Sports Mole','https://www.sportsmole.co.uk/football/academico-de-viseu/preview/viseu-vs-alverca-prediction-team-news-lineups_609957.html'),
 'Macará|LDU Quito':('Así se jugará la fecha 8 de los hexagonales de la Liga Ecuabet en el fin de semana de elecciones seccionales','El Universo','https://www.eluniverso.com/deportes/campeonato-ecuatoriano/asi-se-jugara-la-fecha-8-de-los-hexagonales-principal-y-de-descenso-de-la-liga-ecuabet-en-fin-de-semana-de-elecciones-seccionales-2026-nota/'),
 'Houston Dynamo|San Jose Earthquakes':('Houston Dynamo recibe a San Jose en un Juego 2 que está obligado a ganar en la serie al mejor de 3','OurSports Central (comunicado del Houston Dynamo)','https://www.oursportscentral.com/services/releases/match-preview-houston-dynamo-fc-host-san-jose-earthquakes-for-must-win-game-2-in-the-round-one-best-of-3-series-on-saturday-afternoon/n-6427360'),
 'Inter|Genoa':('Inter de Milán vs Genoa: previa, pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/inter-milan/preview/inter-milan-vs-genoa-prediction-team-news-lineups_609931.html'),
 'Paris Saint-Germain|Lorient':('Previa PSG–Lorient: pronóstico, noticias de los equipos y alineaciones (Ligue 1 J12)','Sports Mole','https://www.sportsmole.co.uk/football/psg/preview/psg-vs-lorient-prediction-team-news-lineups_609863.html'),
 'Le Mans|Lille':('Previa Le Mans–Lille: pronóstico, noticias de los equipos y alineaciones (Ligue 1 J12)','Sports Mole','https://www.sportsmole.co.uk/football/le-mans/preview/le-mans-vs-lille-prediction-team-news-lineups_609967.html'),
 'Le Havre|Strasbourg':('Previa Le Havre–Strasbourg: dos de los equipos en apuros de la Ligue 1 se miden en la J12','Sports Mole','https://www.sportsmole.co.uk/football/le-havre/preview/le-havre-vs-strasbourg-prediction-team-news-lineups_609866.html'),
 'Nice|Troyes':('Previa Niza–Troyes: pronóstico, noticias de los equipos y alineaciones (Ligue 1 J12)','Sports Mole','https://www.sportsmole.co.uk/football/nice/preview/nice-vs-troyes-prediction-team-news-lineups_609865.html'),
 'Real Madrid|Alavés':('Alineaciones probables y previa del Real Madrid-Alavés de la jornada 14','Comuniate','https://www.comuniate.com/partido/8/14/real-madrid-alaves'),
 'Cambuur|Sparta Rotterdam':('Previa Cambuur–Sparta Rotterdam: pronóstico, noticias de los equipos y alineaciones (Eredivisie J14)','Sports Mole','https://www.sportsmole.co.uk/football/cambuur/preview/cambuur-vs-sparta-prediction-team-news-lineups_609937.html'),
 'Guimaraes|Estrela Amadora':('Vitória SC (14º) busca cortar tres partidos sin ganar ante un Estrela que encadena cinco derrotas','Sports Mole','https://www.sportsmole.co.uk/football/vitoria-de-guimaraes/preview/guimaraes-vs-estrela-amadora-prediction-team-news-lineups_609960.html'),
 'Coquimbo Unido|D. Limache':('¿Le alcanza a Limache? Visita a Coquimbo con la Sudamericana en juego','Al Aire Libre','https://www.alairelibre.cl/futbol/campeonato-nacional/limache-coquimbo-previa-sudamericana-fecha-29/'),
 'Barcelona SC|Aucas':('Así se jugará la fecha 8 de los hexagonales: Barcelona SC recibe a Aucas buscando el tercer puesto','El Universo','https://www.eluniverso.com/deportes/campeonato-ecuatoriano/asi-se-jugara-la-fecha-8-de-los-hexagonales-principal-y-de-descenso-de-la-liga-ecuabet-en-fin-de-semana-de-elecciones-seccionales-2026-nota/'),
 'Philadelphia Union|New England Revolution':('Previa: Philadelphia Union vs New England Revolution, pronóstico, novedades y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/philadelphia-union/preview/philadelphia-vs-new-england-prediction-team-news-lineups_609853.html'),
 'Velez Sarsfield|Independiente':('Vélez vs. Independiente, por los cuartos del Clausura: horario, formaciones y dónde verlo en vivo','El Gráfico','https://www.elgrafico.com.ar/articulo/primera-division/104193/velez-vs-independiente-por-los-cuartos-del-clausura-horario-formaciones-y-donde-ver-en-vivo'),
 'Colo-Colo|La Serena':('Colo Colo quiere mantenerse en la punta del campeonato','El Rancagüino','https://www.elrancaguino.cl/2026/11/27/colo-colo-vs-d-la-serena-previa-horario-y-como-llegan-para-la-fecha-29-del-campeonato-chileno/'),
 'FC Cincinnati|Nashville SC':('Previa: FC Cincinnati vs Nashville SC, pronóstico, novedades y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/fc-cincinnati/preview/cincinnati-vs-nashville-prediction-team-news-lineups_609894.html'),
 'Botafogo|Bahia':('Brasileirão: datos y rachas del Botafogo vs Bahia por la 37ª fecha','Flashscore Brasil','https://www.flashscore.com.br/noticias/futebol-brasileirao-serie-a-confira-dados-e-tabus-de-botafogo-x-bahia-pela-37-rodada-do-brasileirao/b74wvX0e/'),
 'Santa Fe|Atlético Nacional':('Santa Fe vs. Nacional: hora, canal y el mensaje de James que calienta el partido de cuadrangulares','Minuto30','https://www.minuto30.com/santa-fe-vs-nacional-hora-canal-y-el-mensaje-de-james-que-calienta-el-partido-de-cuadrangulares/1735630/'),
 'Instituto Cordoba|River Plate':('River buscará pisar fuerte ante Instituto en Córdoba para meterse en las semifinales del Clausura','Infobae','https://www.infobae.com/deportes/2026/11/28/river-plate-buscara-pisar-fuerte-ante-instituto-en-cordoba-para-meterse-en-las-semifinales-del-clausura-hora-tv-y-posibles-formaciones/'),
 'Atlas|Toluca':('Atlas vs Toluca: previa, pronóstico y alineaciones de la vuelta de cuartos','Sports Illustrated (SI en español)','https://www.si.com/es-us/atlas-vs-toluca-previa-predicciones-y-alineaciones-28-11-2026'),
 'Los Angeles FC|St Louis City':('Previa LAFC vs. St. Louis CITY, Juego 2 de la primera ronda de los playoffs de la MLS 2026','LAFC (sitio oficial)','https://www.lafc.com/news/preview-st-louis-city-vs-lafc-game-2-audi-2026-mls-cup-playoffs-round-one-best-of-3-series-november-28'),
 'América|Monterrey':('América vs Monterrey: análisis, pronóstico y alineaciones de la vuelta de cuartos de final','La Crónica de Hoy','https://www.cronica.com.mx/deportes/2026/11/27/america-vs-monterrey-analisis-pronostico-y-alineaciones-de-la-vuelta-de-cuartos-de-final/'),
 'Portland Timbers|FC Dallas':("Portland Timbers afronta un Juego 2 de 'ganar o ganar' ante FC Dallas",'MLSsoccer.com','https://www.mlssoccer.com/playoffs/2026/news/portland-timbers-face-must-win-game-2-vs-fc-dallas'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Universidad Católica|Independiente del Valle','Barcelona SC|Aucas','Instituto Cordoba|River Plate','Leeds United|Coventry City']
COL.update({'FC Koln':'#e3001b','FC Cincinnati':'#f05323','Charlotte FC':'#1a85c8'})
ACIERTOS=[
 ("Groningen vs Willem II","1-1","92,5 % · partido del día del viernes 27","OOG TV","https://www.oogtv.nl/2026/11/fc-groningen-pakt-in-slotfase-punt-tegen-willem-ii/"),
 ("Levante vs Racing de Santander","1-3","88,9 % · vie 27","VAVEL","https://www.vavel.com/es/futbol/2026/11/27/1281009-levante-vs-racing-santander-en-vivo-resultado-goles-y-minuto-a-minuto-en-la-liga.html"),
 ("Werder Bremen vs M'gladbach","3-3","88,7 % · vie 27","news.de","https://www.news.de/sport/860225623/sv-werder-bremen-vs-borussia-moenchengladbach-am-27-11-2026-in-der-bundesliga-26-27-tv-spielbericht-tore-aufstellung-und-tabelle-in-der-zusammenfassung/1/"),
 ("Marítimo vs Nacional","1-2","73,7 % · vie 27","Observador","https://observador.pt/2026/11/27/nacional-vence-em-casa-do-rival-maritimo-mais-de-14-anos-depois/"),
 ("Deportivo Cuenca vs Manta","3-0","71,7 % · vie 27","Studio Fútbol","https://studiofutbol.com.ec/2026/11/27/video-practicamente-descendido-manta-cayo-goleado-de-visitante-ante-el-d-cuenca/"),
]
LLEGAN={
 'Cambuur|Sparta Rotterdam':["Cambuur en casa: 14 goles a favor y 20 en contra en 7 partidos (4,9 goles por partido)","Sparta fuera: 12 a favor y 15 en contra en 6 partidos; encajó 2 o más goles en 11 partidos seguidos","Cambuur ganó 6 de sus últimos 9 partidos; Sparta llega sin Martins Indi (sancionado) tras caer 1-5 con el AZ","Fuente: tablas casa/fuera del portal y Sports Mole"],
 'PSV|Go Ahead Eagles':["PSV en casa: 21 goles a favor y 5 en contra en 6 partidos","Go Ahead Eagles fuera: 10 a favor y 19 en contra en 7 partidos","El líder PSV marcó 4 o más goles en cada una de sus 3 últimas victorias de liga (7-0, 2-5 y 1-4)","Fuente: tablas casa/fuera del portal y Sports Mole"],
 'Portland Timbers|FC Dallas':["Portland en casa (fase regular): 37 a favor y 28 en contra en 17 partidos (3,8 goles por partido)","Dallas fuera: 30 a favor y 28 en contra en 17 partidos (3,5 goles por partido)","Dallas ganó 3-0 el juego 1; Portland está obligado a ganar para forzar el juego 3","Fuente: tablas casa/fuera del portal, Sports Mole y MLSsoccer.com"],
 'VfB Stuttgart|Eintracht Frankfurt':["Stuttgart en casa: 7 a favor y 5 en contra en 4 partidos","Frankfurt fuera: 8 a favor y 13 en contra en 5 partidos; 20 goles recibidos en liga","Frankfurt llega invicto en 4 partidos (3 victorias, 9 goles)","Fuente: tablas casa/fuera del portal y Sports Mole"],
}

# titular (en español), medio, url — domingo 29-nov-2026 (rutina diaria). Previas abiertas recopiladas el 29-nov; titulares redactados en español a partir de cada medio.
# Sin previa propia encontrada (cupo de búsqueda agotado): BRA, COL y MEX → Depor (partidos del día); ARG → Infobae (cronograma de cuartos); CHI → Cooperativa (programación de la fecha 29).
LINK={
 'ADO Den Haag|FC Utrecht':('ADO Den Haag vs FC Utrecht: duelo de la zona baja con Reischl y Alarcon de baja, previa y pronóstico', 'Sports Mole', 'https://www.sportsmole.co.uk/football/ado-den-haag/preview/ado-den-haag-vs-utrecht-prediction-team-news-lineups_610052.html'),
 'Udinese|Fiorentina':('Udinese vs Fiorentina: dos equipos en apuros, Zaniolo en racha y la Viola sin porterías a cero', 'Sports Mole', 'https://www.sportsmole.co.uk/football/udinese/preview/udinese-vs-fiorentina-prediction-team-news-lineups_609951.html'),
 'Everton|Liverpool':('Previa del derbi de Merseyside: Everton vs Liverpool, pronóstico, bajas y alineaciones', 'Sports Mole', 'https://www.sportsmole.co.uk/football/everton/merseyside-derby/preview/everton-vs-liverpool-prediction-team-news-lineups_610053.html'),
 'Valencia|Osasuna':('Valencia vs Osasuna: pronóstico, bajas y posibles alineaciones de la jornada 14 de LaLiga', 'Sports Mole', 'https://www.sportsmole.co.uk/football/valencia/preview/valencia-vs-osasuna-prediction-team-news-lineups_609997.html'),
 'Feyenoord|Ajax':('Feyenoord vs Ajax: el Feyenoord llega a De Klassieker con siete partidos sin ganar, previa y pronóstico', 'Sports Mole', 'https://www.sportsmole.co.uk/football/feyenoord/de-klassieker/preview/feyenoord-vs-ajax-prediction-team-news-lineups_609985.html'),
 'Fortuna Sittard|Heerenveen':('Fortuna Sittard vs Heerenveen: el Heerenveen, con seis victorias seguidas, visita a un Fortuna invicto en siete jornadas', 'Sports Mole', 'https://www.sportsmole.co.uk/football/fortuna-sittard/preview/sittard-vs-heerenveen-prediction-team-news-lineups_610058.html'),
 'Sassuolo|Napoli':('Sassuolo vs Napoli: De Bruyne, baja; el Sassuolo intenta cortar seis derrotas seguidas', 'Sports Mole', 'https://www.sportsmole.co.uk/football/sassuolo/preview/sassuolo-vs-napoli-prediction-team-news-lineups_610038.html'),
 'Auxerre|Marseille':('Auxerre vs Marsella: pronóstico, bajas y alineaciones para la jornada 12 de la Ligue 1', 'Sports Mole', 'https://www.sportsmole.co.uk/football/aj-auxerre/preview/auxerre-vs-marseille-prediction-team-news-lineups_609973.html'),
 'Brighton|Newcastle':('Brighton vs Newcastle: pronóstico, bajas y alineaciones de la jornada 12 de la Premier', 'Sports Mole', 'https://www.sportsmole.co.uk/football/brighton-and-hove-albion/preview/brighton-vs-newcastle-prediction-team-news-lineups_610048.html'),
 'Fulham|Bournemouth':('Fulham vs Bournemouth: pronóstico, bajas y alineaciones de la jornada 12 de la Premier', 'Sports Mole', 'https://www.sportsmole.co.uk/football/fulham/preview/fulham-vs-bournemouth-prediction-team-news-lineups_609982.html'),
 'Crystal Palace|Hull City':('Crystal Palace vs Hull City: pronóstico, bajas y alineaciones de la jornada 12 de la Premier', 'Sports Mole', 'https://www.sportsmole.co.uk/football/crystal-palace/preview/crystal-palace-vs-hull-city-prediction-team-news-lineups_609984.html'),
 'Sunderland|Tottenham':('Sunderland vs Tottenham: pronóstico, bajas y alineaciones de la jornada 12 de la Premier', 'Sports Mole', 'https://www.sportsmole.co.uk/football/sunderland/preview/sunderland-vs-spurs-prediction-team-news-lineups_609983.html'),
 'Freiburg|RB Leipzig':('Freiburg vs RB Leipzig: el tercero de la Bundesliga recibe al equipo más goleador del torneo', 'Sports Mole', 'https://www.sportsmole.co.uk/football/freiburg/preview/freiburg-vs-rb-leipzig-prediction-team-news-lineups_610062.html'),
 'Deportivo La Coruña|Barcelona':('Deportivo vs Barcelona: pronóstico, bajas y alineaciones de la jornada 14 de LaLiga', 'Sports Mole', 'https://www.sportsmole.co.uk/football/barcelona/race-for-the-la-liga-title/preview/deportivo-vs-barcelona-prediction-team-news-lineups_609958.html'),
 'PEC Zwolle|AZ':('PEC Zwolle vs AZ: el Zwolle, invicto en cinco jornadas, recibe a un AZ con tres victorias seguidas', 'Sports Mole', 'https://www.sportsmole.co.uk/football/az/preview/pec-zwolle-vs-az-prediction-team-news-lineups_609994.html'),
 'Toulouse|Rennes':('Toulouse vs Rennes: pronóstico, bajas y alineaciones de la jornada 12 de la Ligue 1', 'Sports Mole', 'https://www.sportsmole.co.uk/football/toulouse/preview/toulouse-vs-rennes-prediction-team-news-lineups_609972.html'),
 'Arsenal|Manchester City':('Arsenal vs Manchester City: pronóstico, bajas y alineaciones del duelo de la jornada 12 de la Premier', 'Sports Mole', 'https://www.sportsmole.co.uk/football/arsenal/preview/arsenal-vs-man-city-prediction-team-news-lineups_609996.html'),
 'Hoffenheim|Augsburg':('Hoffenheim vs Augsburg: Kabak sancionado y Baum castigado a la grada, previa con alineaciones y pronóstico', 'Sports Mole', 'https://www.sportsmole.co.uk/football/hoffenheim/preview/hoffenheim-vs-augsburg-prediction-team-news-lineups_610054.html'),
 'Roma|Monza':('Roma vs Monza: la Roma, invicta y segunda, recibe a un Monza que perdió sus cuatro últimas salidas', 'Sports Mole', 'https://www.sportsmole.co.uk/football/roma/preview/roma-vs-monza-prediction-team-news-lineups_610014.html'),
 'Celta de Vigo|Villarreal':('Celta vs Villarreal: pronóstico, bajas y alineaciones de la jornada 14 de LaLiga', 'Sports Mole', 'https://www.sportsmole.co.uk/football/villarreal/preview/celta-vigo-vs-villarreal-prediction-team-news-lineups_610002.html'),
 'Gil Vicente|Estoril':('Gil Vicente vs Estoril: pronóstico, bajas y alineaciones de la Primeira Liga', 'Sports Mole', 'https://www.sportsmole.co.uk/football/gil-vicente/preview/gil-vicente-vs-estoril-prediction-team-news-lineups_610041.html'),
 'Borussia Dortmund|Bayer Leverkusen':('Borussia Dortmund vs Bayer Leverkusen: el líder invicto recibe al quinto de la Bundesliga', 'Sports Mole', 'https://www.sportsmole.co.uk/football/borussia-dortmund/preview/dortmund-vs-b-leverkusen-prediction-team-news-lineups_610060.html'),
 'NEC|Twente':('NEC vs FC Twente: el NEC busca cortar cinco duelos sin ganar ante el Twente, previa y pronóstico', 'Sports Mole', 'https://www.sportsmole.co.uk/football/nec/preview/nijmegen-vs-fc-twente-prediction-team-news-lineups_610018.html'),
 'Coritiba|Flamengo':('Partidos y resultados del domingo 29 de noviembre de 2026', 'Depor', 'https://depor.com/resultados/2026-11-29/'),
 'Vitória|Santos':('Partidos y resultados del domingo 29 de noviembre de 2026', 'Depor', 'https://depor.com/resultados/2026-11-29/'),
 'Como|Juventus':('Como vs Juventus: el Como, con récord de 26 puntos, recibe a una Juventus sin Yildiz ni Locatelli', 'Sports Mole', 'https://www.sportsmole.co.uk/football/como/preview/como-vs-juventus-prediction-team-news-lineups_610031.html'),
 'Lyon|Monaco':('Lyon vs Mónaco: pronóstico, bajas y alineaciones de la jornada 12 de la Ligue 1', 'Sports Mole', 'https://www.sportsmole.co.uk/football/lyon/preview/lyon-vs-monaco-prediction-team-news-lineups_610042.html'),
 'Real Sociedad|Sevilla':('Real Sociedad vs Sevilla: pronóstico, bajas y alineaciones de la jornada 14 de LaLiga', 'Sports Mole', 'https://www.sportsmole.co.uk/football/real-sociedad/preview/real-sociedad-vs-sevilla-prediction-team-news-lineups_609999.html'),
 'Rosario Central|Barracas Central':('Con cambios de horarios se confirmó el cronograma de cuartos de final del Clausura', 'Infobae', 'https://www.infobae.com/deportes/2026/11/26/con-cambios-de-horarios-se-confirmo-el-cronograma-de-cuartos-de-final-del-torneo-clausura/'),
 'Sport Huancayo|Universitario':('Sport Huancayo recibe a Universitario en la ida de semifinales de la Liga 1 2026', 'Infobae', 'https://www.infobae.com/peru/deportes/2026/11/23/universitario-vs-sport-huancayo-dia-hora-y-canal-tv-del-partido-de-ida-por-semifinales-de-la-liga-1-2026/'),
 'FC Porto|Sporting CP':('Porto vs Sporting de Lisboa: pronóstico, bajas y alineaciones del clásico de la Primeira Liga', 'Sports Mole', 'https://www.sportsmole.co.uk/football/porto/preview/porto-vs-sporting-lisbon-prediction-team-news-lineups_610036.html'),
 'U. Catolica|Huachipato':('La UC recibe a Huachipato en el Claro Arena obligada a ganar tras la goleada en el Monumental', 'ESPN', 'https://www.espn.com.mx/futbol/chile/nota/_/id/17561562/universidad-catolica-vs-huachipato-fecha-29-liga-de-primera-equipo-fecha-y-hora'),
 'Concepcion|U. de Chile':('Programación de la fecha 29 del Campeonato Nacional', 'Cooperativa', 'https://cooperativa.cl/noticias/site/artic/20261114/pags-amp/20261114202443.html'),
 'Corinthians|Grêmio':('Partidos y resultados del domingo 29 de noviembre de 2026', 'Depor', 'https://depor.com/resultados/2026-11-29/'),
 'Mirassol|Athletico-PR':('Partidos y resultados del domingo 29 de noviembre de 2026', 'Depor', 'https://depor.com/resultados/2026-11-29/'),
 'Internacional|Bragantino':('Partidos y resultados del domingo 29 de noviembre de 2026', 'Depor', 'https://depor.com/resultados/2026-11-29/'),
 'Atletico MG|Vasco da Gama':('Partidos y resultados del domingo 29 de noviembre de 2026', 'Depor', 'https://depor.com/resultados/2026-11-29/'),
 'Boca Juniors|Gimnasia LP':('Con cambios de horarios se confirmó el cronograma de cuartos de final del Clausura', 'Infobae', 'https://www.infobae.com/deportes/2026/11/26/con-cambios-de-horarios-se-confirmo-el-cronograma-de-cuartos-de-final-del-torneo-clausura/'),
 'Union La Calera|U. Concepcion':('Programación de la fecha 29 del Campeonato Nacional', 'Cooperativa', 'https://cooperativa.cl/noticias/site/artic/20261114/pags-amp/20261114202443.html'),
 'Everton|OHiggins':("Everton y O'Higgins se miden en Sausalito por la fecha 29", 'El Rancagüino', 'https://www.elrancaguino.cl/2026/11/28/everton-vs-ohiggins-previa-horario-y-como-llegan-para-la-fecha-29-del-campeonato-chileno/'),
 'Audax Italiano|Palestino':('Programación de la fecha 29 del Campeonato Nacional', 'Cooperativa', 'https://cooperativa.cl/noticias/site/artic/20261114/pags-amp/20261114202443.html'),
 'Nublense|Cobresal':('Ñublense recibe a Cobresal en Chillán por la fecha 29', 'El Rancagüino', 'https://www.elrancaguino.cl/2026/11/28/nublense-vs-cobresal-previa-horario-y-como-llegan-para-la-fecha-29-del-campeonato-chileno/'),
 'Independiente Medellín|Once Caldas':('Partidos y resultados del domingo 29 de noviembre de 2026', 'Depor', 'https://depor.com/resultados/2026-11-29/'),
 'Guadalajara|Pachuca':('Partidos y resultados del domingo 29 de noviembre de 2026', 'Depor', 'https://depor.com/resultados/2026-11-29/'),
 'Cruz Azul|León':('Cruz Azul defiende el 4-0 ante León en la vuelta de cuartos del Apertura 2026', 'Claro Sports', 'https://www.clarosports.com/futbol/liga-mx/cruz-azul-vs-leon-liguilla-del-apertura-2026-horario-alineaciones-y-donde-ver-los-cuartos-de-final-de-la-liga-mx/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Feyenoord|Ajax','Arsenal|Manchester City','Borussia Dortmund|Bayer Leverkusen','FC Porto|Sporting CP']
COL.update({'ADO Den Haag': '#1a7a3a', 'FC Utrecht': '#c8102e', 'Udinese': '#111111', 'Feyenoord': '#c8102e', 'Ajax': '#d2122e', 'Fortuna Sittard': '#f6d11b', 'Heerenveen': '#1d4fa0', 'Sassuolo': '#00a752', 'Napoli': '#12a0d7', 'Auxerre': '#ffffff', 'Marseille': '#2faee0', 'Brighton': '#0057b8', 'Newcastle': '#111111', 'Fulham': '#ffffff', 'Bournemouth': '#da291c', 'Crystal Palace': '#1b458f', 'Hull City': '#f5a12d', 'Sunderland': '#d50032', 'Tottenham': '#ffffff', 'Freiburg': '#d50032', 'RB Leipzig': '#ffffff', 'Deportivo La Coruña': '#1d4fa0', 'Barcelona': '#a50044', 'PEC Zwolle': '#1d4fa0', 'AZ': '#e30613', 'Toulouse': '#5b2a86', 'Rennes': '#d50032', 'Arsenal': '#ef0107', 'Manchester City': '#6cabdd', 'Hoffenheim': '#1961b5', 'Augsburg': '#ba3733', 'Roma': '#8e1f2f', 'Monza': '#e30613', 'Celta de Vigo': '#8ac3ee', 'Villarreal': '#ffe667', 'Gil Vicente': '#d50032', 'Estoril': '#ffe600', 'Borussia Dortmund': '#fde100', 'Bayer Leverkusen': '#e32221', 'NEC': '#c8102e', 'Twente': '#d50032', 'Coritiba': '#0b5d34', 'Flamengo': '#c3281e', 'Vitória': '#c8102e', 'Santos': '#f2f2f2', 'Como': '#1d4fa0', 'Juventus': '#111111', 'Lyon': '#ffffff', 'Monaco': '#e30613', 'Real Sociedad': '#1d4fa0', 'Sevilla': '#f4f4f4', 'Rosario Central': '#1d3f8f', 'Barracas Central': '#c8102e', 'Sport Huancayo': '#d50032', 'Universitario': '#f3e6c4', 'FC Porto': '#1d4fa0', 'Sporting CP': '#00843d', 'U. Catolica': '#1d4fa0', 'Huachipato': '#1d3f8f', 'Concepcion': '#5b2a86', 'U. de Chile': '#0b2a8a', 'Corinthians': '#141414', 'Grêmio': '#0d80bf', 'Mirassol': '#f6d30f', 'Athletico-PR': '#c8102e', 'Internacional': '#c8102e', 'Bragantino': '#e8e8e8', 'Atletico MG': '#111111', 'Vasco da Gama': '#111111', 'Boca Juniors': '#103f79', 'Gimnasia LP': '#1d3f8f', 'Union La Calera': '#c8102e', 'U. Concepcion': '#f6d11b', 'Everton': '#1d3f8f', 'OHiggins': '#0aa0d8', 'Audax Italiano': '#00843d', 'Palestino': '#00843d', 'Nublense': '#c8102e', 'Cobresal': '#f28c00', 'Independiente Medellín': '#c8102e', 'Once Caldas': '#ffffff', 'Guadalajara': '#c8102e', 'Pachuca': '#0a2a66', 'Cruz Azul': '#1d5fb8', 'León': '#006a3e'})
ACIERTOS=[
 ('Cambuur vs Sparta Rotterdam', '2-2', '93,6 % · partido del día del sábado 28, marcador exacto', 'Sporza', 'https://sporza.be/nl/sport/voetbal/~3338834/'),
 ('PSV vs Go Ahead Eagles', '4-0', '91,9 % · sáb 28', 'Sporza', 'https://sporza.be/nl/sport/voetbal/~3338834/'),
 ('Portland Timbers vs FC Dallas', '2-2', '87,5 % · sáb 28', 'ABC News', 'https://abcnews.com/Sports/wireStory/dallas-blows-2-goal-lead-beats-portland-5-138510443'),
 ('Stuttgart vs Eintracht Frankfurt', '2-2', '87,3 % · sáb 28', 'Bundesliga.com', 'https://www.bundesliga.com/de/bundesliga/spieltag/2026-2027/11'),
 ('Mainz vs Union Berlin', '2-1', '86,3 % · sáb 28, marcador exacto', 'Bundesliga.com', 'https://www.bundesliga.com/de/bundesliga/spieltag/2026-2027/11'),
]
LLEGAN={
 'Hoffenheim|Augsburg':['Hoffenheim ha ganado sus últimos 4 partidos en casa, tres de ellos marcando exactamente 3 goles (Sports Mole)', 'Augsburg ha perdido sus últimas 3 salidas de Bundesliga (Sports Mole)', 'Los 5 partidos de liga del Hoffenheim en casa esta temporada terminaron con más de 2.5 goles (Wettbasis, https://www.wettbasis.com/sportwetten-tipps/hoffenheim-vs-augsburg-tipp-ki-prognose-quoten-29-11-2026)'],
 'Feyenoord|Ajax':['Feyenoord suma 7 partidos sin ganar en todas las competiciones (Sports Mole)', 'Ajax está invicto en sus 6 salidas de Eredivisie, con 5 victorias (Sports Mole)', 'Feyenoord no deja su portería a cero desde hace 5 partidos (Sports Mole)'],
 'NEC|Twente':['El Twente promedia 3 goles por partido en sus 6 salidas de liga (Sports Mole)', 'El NEC no ha dejado su portería a cero en 2026-27 (Sports Mole)', 'Ambos equipos marcaron en 4 de los últimos 5 NEC-Twente (Sports Mole)'],
 'Freiburg|RB Leipzig':['El Freiburg ganó sus últimos 6 partidos en todas las competiciones (Sports Mole)', 'El RB Leipzig lleva 32 goles en 10 jornadas, la mejor cifra de la Bundesliga (Sports Mole)', 'El Leipzig ganó 6 de sus últimos 7 partidos; su única derrota fue ante el Manchester City (Sports Mole)'],
}


# titular (en español), medio, url — lunes 30-nov-2026 (rutina diaria). Previas abiertas recopiladas el 30-nov; titulares redactados en español a partir de cada medio.
LINK={
 'Lecce|Atalanta':('Atalanta, ahora hace falta el paso adelante: a Lecce para ganar y convencer', 'BergamoNews', 'https://www.bergamonews.it/2026/11/30/prepartita-probabili-formazioni-lecce-atalanta-giornata-13-serie-a-2026-27/941140'),
 'Cagliari|AC Milan':('Cagliari-Milan: alineaciones probables, horario y dónde verlo', 'Tuttosport', 'https://www.tuttosport.com/news/calcio/serie-a/2026/11/30-152892269/cagliari-milan_probabili_formazioni_aggiornate_orario_e_dove_vedere_in_tv_e_streaming_la_serie_a'),
 'Espanyol|Getafe':('Espanyol vs Getafe: pronóstico, bajas y alineaciones de la jornada 14 de LaLiga', 'Sports Mole', 'https://www.sportsmole.co.uk/football/espanyol/preview/espanyol-vs-getafe-prediction-team-news-lineups_610087.html'),
 'Benfica|Famalicao':('Marco Silva anticipa el Benfica-Famalicão: porteros y problemas musculares', 'A Bola', 'https://www.abola.pt/noticias/marco-silva-anteve-o-famalicao-apos-derrota-pesada-2026112914063177479'),
 'Casa Pia|Sporting Braga':('Casa Pia vs Sporting de Braga: previa del cierre de la jornada en Portugal', 'The Football Faithful', 'https://thefootballfaithful.com/casa-pia-vs-sporting-braga-prediction-betting-tips-30-11-2026/'),
 'Mushuc Runa|Técnico Universitario':('Duelo de ambateños por la permanencia en la A', 'El Heraldo', 'https://www.elheraldo.com.ec/duelo-de-ambatenos-por-la-permanencia-en-la-a/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Cagliari|AC Milan','Espanyol|Getafe','Benfica|Famalicao','Mushuc Runa|Técnico Universitario']
COL.update({'Lecce':'#f6d11b','Atalanta':'#1e3c8c','Cagliari':'#9b1b30','AC Milan':'#c8102e','Espanyol':'#0057b8','Getafe':'#1d4fa0','Benfica':'#e30613','Famalicao':'#1d4fa0','Casa Pia':'#111111','Sporting Braga':'#c8102e','Mushuc Runa':'#c8102e','Técnico Universitario':'#f2f2f2'})
ACIERTOS=[
 ('Hoffenheim vs Augsburg', '0-4', '92,4 % · partido del día del domingo 29', 'Bundesliga.com', 'https://www.bundesliga.com/en/bundesliga/news/hoffenheim-augsburg-match-report-highlights-matchday-11-40218'),
 ('ADO Den Haag vs FC Utrecht', '3-4', '91,6 % · dom 29', 'FC Utrecht', 'https://fcutrecht.nl/nieuws/2026/november/fc-utrecht-wint-spektakelstuk-in-den-haag'),
 ('Freiburg vs RB Leipzig', '2-2', '89,3 % · dom 29', 'RB Leipzig', 'https://rbleipzig.com/en/match-news/match-report-sc-freiburg-vs-rb-leipzig-bundesliga-29-november-2026'),
 ('Roma vs Monza', '4-0', '87,5 % · dom 29', 'AC Monza', 'https://www.acmonza.com/en/news/roma-monza-match-report-29112026/'),
 ('Real Sociedad vs Sevilla', '2-4', '80,8 % · dom 29', 'Andalucía Información', 'https://www.andaluciainformacion.es/sevilla/sevilla-deportes/2-4-real-sociedad-sevilla-fc-mayoria-absoluta-sevillista-anoeta/202611292300283552560.html'),
]
LLEGAN={
 'Lecce|Atalanta':['Lecce sumó 1 punto de los últimos 15 (0 ganados, 1 empate, 4 derrotas), con 3 goles a favor y 13 en contra (Oddslot y Vavel)', 'La Atalanta empató 4-4 con el Inter el 22-nov y remontó 3-2 al Borac el 26-nov (ESPN y BergamoNews)', 'La Atalanta ganó sus últimas 3 visitas a Via del Mare por 9-0 en total (Tuttosport)', 'Fuentes: Oddslot, Vavel, ESPN, BergamoNews y Tuttosport'],
}


# titular (en español), medio, url — martes 1-dic-2026 (rutina diaria). Previas abiertas recopiladas el 1-dic; titulares redactados en español a partir de cada medio.
LINK={
 'Coventry City|Ipswich Town':('Coventry vs Ipswich: pronóstico, bajas y alineaciones de la jornada 13 de la Premier League', 'Sports Mole', 'https://www.sportsmole.co.uk/football/coventry-city/preview/coventry-vs-ipswich-prediction-team-news-lineups_610158.html'),
 'Bucaramanga|Deportivo Cali':('Atlético Bucaramanga vs Deportivo Cali: hora y por dónde ver la fecha 4 de los cuadrangulares', 'El País Cali', 'https://www.elpais.com.co/deportes/atletico-bucaramanga-vs-deportivo-cali-hora-y-por-donde-ver-el-juego-de-la-fecha-4-de-los-cuadrangulares-de-la-liga-betplay-3046.html'),
 'América de Cali|Millonarios':('América vs Millonarios, nuevo duelo de grandes en busca de un paso clave en cuadrangulares', 'Gol Caracol', 'https://www.noticiascaracol.com/golcaracol/futbol-colombiano/america-vs-millonarios-nuevo-duelo-de-grandes-en-busca-de-un-paso-clave-en-cuadrangulares-rg10'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['América de Cali|Millonarios','Bucaramanga|Deportivo Cali']
COL.update({'Coventry City':'#6cc3ee','Ipswich Town':'#1c4f9c','Bucaramanga':'#f6d11b','Deportivo Cali':'#0e7a3c','América de Cali':'#c8102e','Millonarios':'#1d3f8f'})
ACIERTOS=[
 ('Lecce vs Atalanta', '1-2', '83 % · partido del día del lunes 30', 'ANSA', 'https://www.ansa.it/sito/notizie/sport/calcio/2026/11/30/serie-a-elmas-e-krstovic-in-gol-latalanta-espugna-lecce-2-1_8f0516b0-8a72-4d42-a086-5788a0af87f2.html'),
 ('Benfica vs Famalicão', '4-0', '77 % · lun 30', 'RTP', 'https://www.rtp.pt/noticias/desporto/benfica-goleia-e-reforca-segundo-lugar_e1782606'),
 ('Casa Pia vs Sporting de Braga', '1-1', '72 % · lun 30, marcador exacto', 'Bola na Rede', 'https://bolanarede.pt/nacional/primeira-liga/jogo-de-loucos-braga-marca-aos-904-e-empata-com-casa-pia-em-rio-maior/'),
 ('Mushuc Runa vs Técnico Universitario', '1-3', '65 % · lun 30', 'Primicias', 'https://www.primicias.ec/deportes/ligapro/tecnico-universitario/mushuc-runa-permanencia-ligapro-delfin-descenso-138362/'),
]
LLEGAN={
 'Coventry City|Ipswich Town':['Coventry es 16.º e Ipswich 15.º, igualados a puntos y a 3 del descenso (Sports Mole)', 'Ipswich no deja su portería a cero desde hace 15 partidos en todas las competiciones y suma 6 sin ganar (Sports Mole)', 'Coventry busca su 3.ª victoria seguida en casa: 10 de sus 13 goles de liga los marcó en su estadio (Sports Mole)', 'Fuentes: Sports Mole y The Hard Tackle'],
}


# titular (en español), medio, url — sábado 5-dic-2026 (rutina diaria). Previas abiertas recopiladas el 5-dic (publicadas entre el 30-nov y el 5-dic); titulares redactados en español a partir de cada medio.
LINK={
 'Chelsea|Liverpool':('Chelsea (9.º) recibe a un Liverpool 3.º que suma 25 puntos', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/premierleaguepredictions/chelsea-vs-liverpool-prediction-05-12-2026/'),
 'Racing de Santander|Deportivo La Coruña':('Racing, en racha (4 triunfos en 5), recibe a un Deportivo que viene de caer 1-5', 'Asesorías Fantasy', 'https://asesoriasfantasy.com/?p=14100'),
 'Monza|Como':('Fàbregas, ante Monza: sin Milla, Jesús Rodríguez ni Kean; Baturina, disponible', 'Napoli Magazine', 'https://www.napolimagazine.com/calcio/articolo/como-fabregas-contro-il-monza-out-milla-rodriguez-e-kean-baturina-e-a-disposizione-04-12-2026'),
 'Augsburg|FC Koln':('Augsburg busca tres victorias seguidas ante un Colonia sin Dallinga', 'Sports Mole', 'https://www.sportsmole.co.uk/football/augsburg/preview/augsburg-vs-fc-koln-prediction-team-news-lineups_610479.html'),
 'Bayer Leverkusen|Borussia Monchengladbach':('Leverkusen, a dos puntos de la cima, recibe al colista Gladbach', 'Sports Mole', 'https://www.sportsmole.co.uk/football/bayer-leverkusen/bundesliga-title-race/preview/b-leverkusen-vs-borussia-mbach-prediction-team-news-lineups_610447.html'),
 'Freiburg|Hoffenheim':('Freiburg, invicto en ocho partidos, recibe a un Hoffenheim en apuros', 'Sports Mole', 'https://www.sportsmole.co.uk/football/freiburg/bundesliga-title-race/preview/freiburg-vs-hoffenheim-prediction-team-news-lineups_610462.html'),
 'RB Leipzig|Mainz':('Leipzig, el ataque más goleador, recibe a un Mainz con 4 derrotas en 5', 'Sports Mole', 'https://www.sportsmole.co.uk/football/rb-leipzig/preview/rb-leipzig-vs-mainz-prediction-team-news-lineups_610487.html'),
 'Union Berlin|Hamburger SV':('Union, siete partidos sin ganar, recibe a un HSV sin gol desde el 6 de noviembre', 'Sports Mole', 'https://www.sportsmole.co.uk/football/union-berlin/preview/union-berlin-vs-hamburger-sv-prediction-team-news-lineups_610456.html'),
 'Aston Villa|Crystal Palace':('Villa recibe a un Palace colista que acumula siete derrotas seguidas en liga', 'KickOff', 'https://www.kickoff.co.uk/english-premier-league-predictions-stats-odds/aston-villa-vs-crystal-palace/'),
 'Bournemouth|Hull City':('Bournemouth, 5.º y con cuatro porterías a cero seguidas en casa, recibe a Hull', 'KickOff', 'https://www.kickoff.co.uk/english-premier-league-predictions-stats-odds/bournemouth-vs-hull/'),
 'Leeds United|Ipswich Town':('Leeds, favorito en Elland Road ante un Ipswich con 12 puntos', "Doc's Sports", 'https://www.docsports.com/free-picks/soccer/2026/leeds-united-vs-ipswich-town-prediction-12-5-2026-soccer-pick-tips-and-odds.html'),
 'Manchester United|Coventry City':('El colista Man United, 19.º con 8 puntos, recibe a un Coventry en alza', 'KickOff', 'https://www.kickoff.co.uk/english-premier-league-predictions-stats-odds/man-united-vs-coventry/'),
 'Rayo Vallecano|Levante':('Rayo, sin su goleador Camello (sancionado), recibe a un Levante en descenso', 'Asesorías Fantasy', 'https://asesoriasfantasy.com/?p=14104'),
 'Willem II|Feyenoord':('El colista Willem II, aún sin ganar, recibe a un Feyenoord con muchas bajas', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/netherlands-eredivisie-predictions/willem-ii-vs-feyenoord-prediction-05-12-2026/'),
 'Nacional|Benfica':('Benfica, con cinco triunfos seguidos, visita a un Nacional 12.º en Madeira', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/portugal-primeira-liga-predictions/nacional-vs-benfica-prediction-05-12-2026/'),
 'Lille|Auxerre':('Lille quiere cortar su racha de dos derrotas ante un Auxerre sin ganar en cinco fechas', 'Mediaterranee', 'https://www.mediaterranee.com/0342026-lille-veut-stopper-sa-serie-de-deux-defaites-face-auxerre-samedi.html'),
 'Frosinone|Inter':('Tras la caída de la Roma, el Inter de Chivu va a Frosinone por el segundo puesto', 'FC Inter 1908', 'https://www.fcinter1908.it/news/rassegna-stampa/inter-chivu-frosinone-sorpasso-roma/'),
 'Nottingham Forest|Brighton':('Brighton, 4.º y sin marcar en tres jornadas, visita a un Forest en apuros', 'KickOff', 'https://www.kickoff.co.uk/english-premier-league-predictions-stats-odds/nottingham-forest-vs-brighton/'),
 'Villarreal|Real Sociedad':('Villarreal recibe a una Real Sociedad tocada tras el 0-4 ante el Real Madrid', 'Asesorías Fantasy', 'https://asesoriasfantasy.com/?p=14117'),
 'Eintracht Frankfurt|Werder Bremen':('Füllkrug y el Bremen, sextos, visitan a un Frankfurt que eliminó al Dortmund', 'Sports Mole', 'https://www.sportsmole.co.uk/football/eintracht-frankfurt/preview/frankfurt-vs-werder-bremen-prediction-team-news-lineups_610457.html'),
 'Sparta Rotterdam|NEC':('Sparta, tercera peor defensa, recibe a NEC en duelo de la zona baja', 'KickOff', 'https://www.kickoff.co.uk/dutch-eredivisie-predictions-stats-odds/s-rotterdam-vs-nec/'),
 'Santa Clara|FC Porto':('El Porto, con pleno de 12 victorias, visita al cuarto Santa Clara en Azores', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/portugal-primeira-liga-predictions/santa-clara-vs-porto-prediction-05-12-2026/'),
 'Manta|Mushuc Runa':('Manta, ya descendido, recibe a un Mushuc Runa que busca asegurar la permanencia', 'Metro Ecuador', 'https://www.metroecuador.com.ec/deportes/2026/12/04/ligapro-donde-y-como-ver-las-jornadas-finales-del-futbol-ecuatoriano-este-fin-de-semana/'),
 'AZ|PSV':('AZ, 4.º, recibe al líder PSV, que llega tras golear 4-0 a Go Ahead Eagles', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/netherlands-eredivisie-predictions/az-vs-psv-prediction-05-12-2026/'),
 'Lens|Le Havre':('Lens recibe a un Le Havre colista que acumula cinco derrotas seguidas', 'RDC Sport', 'https://rdcsport.cd/news/lens-le-havre-enjeux-previsions-decembre-2026'),
 'Monaco|Angers':('Monaco, invicto en casa, recibe a un Angers en zona de descenso', 'RDC Sport', 'https://rdcsport.cd/news/monaco-vs-angers-bilan-confrontations-statistiques'),
 'Paris FC|Le Mans':('Paris FC busca su quinta victoria seguida en casa ante un Le Mans en alza', 'Paris FC (web oficial)', 'https://parisfc.fr/equipe-pro/5-choses-a-savoir-avant-la-reception-du-mans-j13/'),
 'Strasbourg|Lorient':('Strasbourg, sin portería a cero, recibe a un Lorient sólido atrás', 'Sports Mole', 'https://www.sportsmole.co.uk/football/strasbourg/preview/strasbourg-vs-lorient-prediction-team-news-lineups_610410.html'),
 'Napoli|Lecce':("Napoli recibe al Lecce entre dudas: 'se terminó un ciclo', según las voces de la víspera", 'MondoNapoli', 'https://www.mondonapoli.it/rassegna-stampa/2026/12/04/napoli-lecce-rassegna-opinioni-momento-azzurri/'),
 'Brentford|Manchester City':('Brentford, 6.º, recibe al Man City de Haaland, segundo con 26 puntos', 'KickOff', 'https://www.kickoff.co.uk/english-premier-league-predictions-stats-odds/brentford-vs-man-city/'),
 'Barcelona|Celta de Vigo':('El líder Barça, sin Lamine Yamal ni De Jong, recibe a un Celta sin ganar', 'Asesorías Fantasy', 'https://asesoriasfantasy.com/?p=14128'),
 'Fortuna Sittard|PEC Zwolle':('Fortuna Sittard, 7.º con 23 puntos, recibe a un PEC Zwolle 12.º', 'Voetbalwedden.net', 'https://www.voetbalwedden.net/wedstrijden/fortuna-sittard-pec-zwolle/voorbeschouwing'),
 'Sporting Braga|Arouca':('Braga, 8.º y sin Travassos (sancionado), recibe al sexto Arouca', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/portugal-primeira-liga-predictions/braga-vs-arouca-prediction-05-12-2026/'),
 'D. Limache|Concepcion':('Limache y Deportes Concepción, duelo directo por la Sudamericana en Quillota', 'RedGol', 'https://redgol.cl/copa-sudamericana/liga-de-primera-pelea-ultima-fecha-cupos-copa-sudamericana-2027'),
 'Huachipato|Nublense':('Ñublense visita Talcahuano obligado a ganar para ir a la Sudamericana', 'RedGol', 'https://redgol.cl/copa-sudamericana/liga-de-primera-pelea-ultima-fecha-cupos-copa-sudamericana-2027'),
 'La Serena|Audax Italiano':('La Serena-Audax pasa al sábado: en juego el primer cupo internacional serenense', 'RedGol', 'https://redgol.cl/chile/clave-en-la-lucha-por-la-sudamericana-duelo-cambiar-de-programacion'),
 'Palestino|Everton':('Palestino y Everton se juegan un cupo a la Sudamericana 2027 en La Cisterna', 'RedGol', 'https://redgol.cl/copa-sudamericana/liga-de-primera-pelea-ultima-fecha-cupos-copa-sudamericana-2027'),
 'Aucas|Universidad Católica':('Aucas, tercero, recibe a Católica con la Libertadores 2027 en juego', 'El Diario (Ecuador)', 'https://www.eldiario.ec/deportes/a-todo-o-nada-por-la-libertadores-liga-de-quito-y-aucas-juegan-este-sabado-en-horario-unificado-en-quito-04122026/'),
 'LDU Quito|Independiente del Valle':('Liga recibe al campeón IDV obligado a ganar para pelear el último cupo a Libertadores', 'El Diario (Ecuador)', 'https://www.eldiario.ec/deportes/a-todo-o-nada-por-la-libertadores-liga-de-quito-y-aucas-juegan-este-sabado-en-horario-unificado-en-quito-04122026/'),
 'Bucaramanga|Millonarios':('Millonarios, líder invicto, visita a Bucaramanga con la final al alcance', 'ESPN', 'https://www.espn.com.co/futbol/colombia/nota/_/id/17600107/millonarios-vs-bucaramanga-fecha-5-cuadrangulares-liga-betplay-equipo-fecha-hora-y-tv-en-vivo'),
 'Deportivo Cali|América de Cali':('Clásico en Palmaseca: Cali, ya eliminado, quiere frenar a un América obligado a ganar', 'Infobae', 'https://www.infobae.com/colombia/deportes/2026/12/04/deportivo-cali-vs-america-hora-y-canal-de-television-para-ver-el-clasico-vallecaucano-en-los-cuadrangulares-de-la-liga-betplay/'),
 'New England Revolution|Columbus Crew':('Revolution recibe a Columbus en la semifinal del Este, a partido único', 'New England Revolution (web oficial)', 'https://www.revolutionsoccer.net/news/playoffs-preview-revs-take-on-columbus-crew-in-eastern-conference-semifinals-saturday-night'),
 'Cruz Azul|Toluca':('Cruz Azul necesita ganar para remontar el 2-1 ante un Toluca con suplentes', 'Razón y Saber', 'https://www.razonysaber.com/f-utbol-mexicano/cruz-azul-toluca-previa-semifinal-vuelta-5-diciembre-2026/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Chelsea|Liverpool','Barcelona|Celta de Vigo','LDU Quito|Independiente del Valle','Cruz Azul|Toluca']
ACIERTOS=[
 ('Coventry City vs Ipswich Town', '2-0', '86 % · partido del día del martes 1', 'Sports Mole', 'https://www.sportsmole.co.uk/football/coventry-city/result/bta-brace-helps-coventry-repeat-1999-feat-with-ipswich-beating_610303.html'),
 ('Atlético Bucaramanga vs Deportivo Cali', '4-1', '65 % · mar 1', 'Gol Caracol', 'https://www.noticiascaracol.com/golcaracol/futbol-colombiano/asi-quedo-la-tabla-del-el-grupo-b-por-los-cuadrangulares-de-liga-betplay-tras-bucaramanga-4-1-cali'),
]
LLEGAN={
 "Willem II|Feyenoord": [
  "Willem II es último con 4 puntos (0 victorias); Feyenoord 6.º con 26 tras 14 jornadas",
  "Feyenoord no tendrá a Beelen, Bos, Nieuwkoop, St. Juste ni Wessels por lesión",
  "En la jornada 14 Willem II empató 1-1 con Groningen y Feyenoord 1-1 con Ajax en el Klassieker, con penalti fallado por Nacho",
  "Fuente: FootballPredictions.com y tablas oficiales de la liga"
 ],
 "AZ|PSV": [
  "PSV lidera con 32 puntos (48 goles a favor); AZ es 4.º con 27 tras 14 jornadas",
  "PSV goleó 4-0 a Go Ahead Eagles en la última jornada; AZ empató 1-1 con PEC Zwolle con gol tardío de Jordy Clasie",
  "AZ no tendrá a Hornkamp, Resink, Schouten, Smit ni Weslley Patati; PSV pierde a Mauro Junior, Nagalo, Ouaissa, Plea y Jerdy Schouten",
  "Fuente: FootballPredictions.com y tablas oficiales de la liga"
 ],
 "RB Leipzig|Mainz": [
  "Leipzig es 4.º con 22 pts y 34 goles en 11 jornadas, el mejor ataque de la Bundesliga; Mainz es 12.º con 13 pts",
  "Nkunku suma contribuciones de gol en siete partidos seguidos",
  "Mainz ha encajado 23 goles y solo tiene una portería a cero en sus últimos 10 partidos",
  "Fuente: Sports Mole y tablas oficiales de la liga"
 ],
 "Bayer Leverkusen|Borussia Monchengladbach": [
  "Leverkusen es 5.º con 22 pts, a dos del líder; Gladbach es último con 5 pts, a siete de la salvación",
  "Gladbach no ha ganado a Leverkusen en sus 13 duelos de esta década (nueve derrotas)",
  "Leverkusen cayó 5-4 ante Leipzig en la Pokal el miércoles; Gladbach perdió 2-1 ante Darmstadt el martes",
  "Fuente: Sports Mole y tablas oficiales de la liga"
 ]
}


# titular (en español), medio, url — domingo 6-dic-2026 (rutina diaria). Previas abiertas recopiladas el 6-dic (publicadas entre el 30-nov y el 5-dic, algunas actualizadas después); titulares redactados en español a partir de cada medio.
LINK={
 'Heerenveen|Cambuur':('Heerenveen suma seis victorias seguidas en liga y recibe al Cambuur en el derbi frisón', 'Sports Mole', 'https://www.sportsmole.co.uk/football/heerenveen/preview/heerenveen-vs-cambuur-prediction-team-news-lineups_610499.html'),
 'Genoa|Torino':('Genoa y Torino llegan con dos derrotas seguidas; el Toro solo sumó 1 de sus últimos 15 puntos', 'Sports Mole', 'https://www.sportsmole.co.uk/football/genoa/preview/genoa-vs-torino-prediction-team-news-lineups_610502.html'),
 'Osasuna|Elche':('Osasuna (12º, 16 pts) recibe a un Elche 19º con 11 puntos y sin Thomas Lemar', 'Sports Mole', 'https://www.sportsmole.co.uk/football/osasuna/preview/osasuna-vs-elche-prediction-team-news-lineups_610561.html'),
 'Schalke 04|Borussia Dortmund':('Derbi del Ruhr: el líder Dortmund (24 pts) visita a un Schalke 16º con solo 7 puntos', 'Sports Mole', 'https://www.sportsmole.co.uk/football/schalke-04/bundesliga-title-race/preview/schalke-vs-dortmund-prediction-team-news-lineups_610545.html'),
 'Ajax|FC Utrecht':('Ajax, sin Ter Stegen, recibe a un Utrecht que no pierde ante él en sus últimos cuatro duelos de liga', 'Sports Mole', 'https://www.sportsmole.co.uk/football/ajax/preview/ajax-vs-utrecht-prediction-team-news-lineups_610564.html'),
 'Go Ahead Eagles|Twente':('Twente, segundo con 30 puntos y Weghorst en racha, visita a Go Ahead Eagles tras dos derrotas de liga', 'Sportsgambler', 'https://www.sportsgambler.com/betting-tips/football/go-ahead-eagles-vs-twente-prediction-lineups-odds-2026-12-06/'),
 'Everton|Fulham':('Everton suma tres sin ganar y el Fulham seis; los toffees, sin Tarkowski por sanción', 'Sports Mole', 'https://www.sportsmole.co.uk/football/everton/preview/everton-vs-fulham-prediction-team-news-lineups_610516.html'),
 'Newcastle|Sunderland':('Newcastle llega con dos triunfos seguidos; Sunderland, en descenso con 9 puntos y nueve bajas', 'Sports Mole', 'https://www.sportsmole.co.uk/football/newcastle-united/preview/newcastle-vs-sunderland-prediction-team-news-lineups_610519.html'),
 'Lazio|Atalanta':('La Lazio de Gattuso, líder invicta con 35 puntos, recibe a la Atalanta de Sarri, su exentrenador', 'Sports Mole', 'https://www.sportsmole.co.uk/football/lazio/preview/lazio-vs-atalanta-prediction-team-news-lineups_610518.html'),
 'Troyes|Lyon':('Troyes, 15º con 11 puntos, recibe a un Lyon 7º con 20; la previa apuesta por más de 2,5 goles', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/ligue1predictions/troyes-vs-lyon-prediction-06-12-2026/'),
 'Athletic Club|Real Madrid':('El Madrid, a seis puntos del Barça, visita San Mamés; Athletic sin Vivian ni Guruzeta', 'Sports Mole', 'https://www.sportsmole.co.uk/football/real-madrid/preview/athletic-bilbao-vs-real-madrid-prediction-team-news-lineups_610510.html'),
 'Elversberg|VfB Stuttgart':('Elversberg, con tres derrotas seguidas y un 0-5 en Colonia, recibe a un Stuttgart sin Chabot ni Spalt', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/bundesligapredictions/elversberg-vs-stuttgart-prediction-06-12-2026/'),
 'Estrela Amadora|Gil Vicente':('Estrela encadena cuatro derrotas y un empate; Gil Vicente llega 5º con 21 puntos', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/portugal-primeira-liga-predictions/estrela-vs-gil-vicente-prediction-06-12-2026/'),
 'Rio Ave|Casa Pia':('Duelo de colistas: Rio Ave (8 pts) no gana en liga desde el 11 de octubre; Casa Pia sin Khaly', 'Sports Mole', 'https://www.sportsmole.co.uk/football/rio-ave/preview/rio-ave-vs-casa-pia-prediction-team-news-lineups_610558.html'),
 'ADO Den Haag|Excelsior':('ADO, penúltimo con 9 puntos, recibe a un Excelsior que viene de ganar a Feyenoord y Telstar', 'Sportsgambler', 'https://www.sportsgambler.com/betting-tips/football/ado-den-haag-vs-excelsior-prediction-lineups-odds-2026-12-06/'),
 'Rennes|Brest':('Rennes, sin entrenador fijo y sin Samba, recibe a un Brest con cuatro triunfos y valla invicta seguidos', 'Sports Mole', 'https://www.sportsmole.co.uk/football/rennes/preview/rennes-vs-brest-prediction-team-news-lineups_610488.html'),
 'Tottenham|Arsenal':('Derbi del norte de Londres: el líder Arsenal, sin Saka ni Zubimendi, puede irse a siete puntos', 'Sports Mole', 'https://www.sportsmole.co.uk/football/spurs/north-london-derby/preview/spurs-vs-arsenal-prediction-team-news-lineups_610554.html'),
 'Juventus|Udinese':('Juventus, sin Yildiz, Thuram ni el sancionado Kolo Muani, recibe a la Udinese del nuevo DT Zanetti', 'Sports Mole', 'https://www.sportsmole.co.uk/football/juventus/preview/juventus-vs-udinese-prediction-team-news-lineups_610538.html'),
 'Charlotte FC|FC Cincinnati':('Cincinnati, noveno sembrado, llega invicto en playoffs y sin goles recibidos ante Nashville; Charlotte busca su primera final del Este', 'MLS', 'https://www.mlssoccer.com/playoffs/2026/news/charlotte-fc-vs-fc-cincinnati-5-biggest-storylines-for-eastern-conference-semifinal'),
 'Getafe|Valencia':('Getafe y Valencia, empatados a 13 puntos en zona baja; el Valencia, sin Sergi Canós (cruzado)', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/primeradivisionpredictions/getafe-vs-valencia-prediction-06-12-2026/'),
 'Estoril|Guimaraes':('Estoril, colista y sin victorias en liga, suma seis derrotas seguidas ante el Vitória', 'Sports Mole', 'https://www.sportsmole.co.uk/football/estoril-praia/preview/estoril-vs-guimaraes-prediction-team-news-lineups_610559.html'),
 'Deportivo Cuenca|Delfín':('Deportivo Cuenca cierra de local el hexagonal del descenso ante Delfín con promoción 2x1 en entradas', 'El Mercurio', 'https://elmercurio.com.ec/?p=1295425'),
 'Técnico Universitario|Orense':('Técnico (43 pts) y Orense (42) se juegan la permanencia en Ambato: el que gane se salva del descenso', 'El Comercio', 'https://www.elcomercio.com/deportes/futbol/delfin-orense-tecnico-descenso-ecuador-escenarios/'),
 'AC Milan|Parma':('El Milan de Amorim recupera a Modric y Pavlovic ante un Parma penúltimo con solo 8 puntos', 'Sports Mole', 'https://www.sportsmole.co.uk/football/ac-milan/preview/ac-milan-vs-parma-prediction-team-news-lineups_610512.html'),
 'Marseille|Nice':('Gouiri, que marcó en seis partidos seguidos, lidera al Marsella ante un Niza con Wahi en racha', 'Sports Mole', 'https://www.sportsmole.co.uk/football/marseille/preview/marseille-vs-nice-prediction-team-news-lineups_610489.html'),
 'Atlético de Madrid|Real Betis':('Duelo de 3º contra 4º: Atlético (34 pts) recibe al Betis (27) sin Sorloth ni Lookman', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/primeradivisionpredictions/atletico-madrid-vs-betis-prediction-06-12-2026/'),
 'FC Dallas|St Louis City':('Petar Musa, con 22 goles, lidera a un Dallas que barrió a Portland ante el St. Louis campeón de la US Open Cup', 'MLS', 'https://www.mlssoccer.com/playoffs/2026/news/fc-dallas-vs-st-louis-city-5-biggest-storylines-for-western-conference-semifinal'),
 'Famalicao|Academico Viseu':('Famalicao (11º, 13 pts) recibe al Viseu, 7º con 20, que pierde a Anthony Correia por sanción', 'Sports Mole', 'https://www.sportsmole.co.uk/football/famalicao/preview/famalicao-vs-viseu-prediction-team-news-lineups_610560.html'),
 'U. de Chile|Union La Calera':('La Calera, en zona de descenso con 30 puntos, visita en Talca a una U que no le ha ganado en cinco duelos de 2026', 'PrensaFútbol', 'https://www.prensafutbol.cl/u-de-chile-vs-la-calera-hora-los-xi-donde-ver/'),
 'Cobresal|Colo-Colo':('Cobresal, igualado en 30 puntos con La Calera en la lucha por no descender, recibe al campeón Colo-Colo en El Salvador', 'PrensaFútbol', 'https://www.prensafutbol.cl/cobresal-vs-colo-colo-hora-los-xi-donde-verlo/'),
 'OHiggins|Coquimbo Unido':("O'Higgins, obligado a ganar para no descender, recibe en El Teniente a un Coquimbo ya clasificado a Libertadores", 'PrensaFútbol', 'https://www.prensafutbol.cl/ohiggins-coquimb-hor-ver-liga-de-primera/'),
 'U. Concepcion|U. Catolica':('La UdeC, 16.ª con 26 puntos, recibe a una Católica tercera que llega con bajas de Cuevas, García Basso y Mena', 'PrensaFútbol', 'https://www.prensafutbol.cl/univ-concepcion-vs-universidad-catolica-pronostico-apuestas-primera/'),
 'Barcelona SC|Macará':('Barcelona, último del hexagonal con 53 puntos, despide la temporada en el Monumental ante el subcampeón Macará', 'El Universo', 'https://www.eluniverso.com/deportes/campeonato-ecuatoriano/barcelona-sc-vs-macara-precios-de-las-entradas-para-el-partido-de-la-penultima-fecha-del-hexagonal-principal-de-la-liga-ecuabet-nota/'),
 'River Plate|Independiente':('River recibe a Independiente en el Monumental con Driussi en duda por un esguince de tobillo', 'La Página Millonaria', 'https://lapaginamillonaria.com/torneo-clausura/ponzio-mantiene-dos-dudas-la-probable-formacion-de-river-vs-independiente-por-el-torneo-clausura'),
 'Once Caldas|Santa Fe':('Once Caldas, último del Grupo A con 4 puntos, recibe en Palogrande a un Santa Fe que suma 5', 'Claro Sports', 'https://www.clarosports.com/colombia/liga-bet-play/nacional-obligado-a-sumar-en-el-clasico-ante-medellin-las-cuentas-con-las-que-quedaria-eliminado-en-la-fecha-5/'),
 'Independiente Medellín|Atlético Nacional':('Nacional y Medellín llegan igualados con 6 puntos al clásico de la fecha 5 del Grupo A; una derrota puede eliminar al verde', 'Claro Sports', 'https://www.clarosports.com/colombia/liga-bet-play/nacional-obligado-a-sumar-en-el-clasico-ante-medellin-las-cuentas-con-las-que-quedaria-eliminado-en-la-fecha-5/'),
 'Vancouver Whitecaps|San Jose Earthquakes':('Los Whitecaps de récord (74 goles a favor, 34 en contra) reciben en BC Place a un San José que no pasaba de ronda desde 2010', 'MLS', 'https://www.mlssoccer.com/playoffs/2026/news/vancouver-whitecaps-vs-san-jose-earthquakes-5-biggest-storylines-for-western-conference-semifinal'),
 'Rosario Central|Boca Juniors':('Boca, en busca de su cuarto título de 2026, visita a Central en el Gigante de Arroyito con arbitraje de Facundo Tello', 'Canal 26', 'https://www.canal26.com/deportes/2026/12/03/boca-va-por-su-cuarto-titulo-del-2026-cuando-juega-la-semifinal-del-torneo-clausura-ante-rosario-central/'),
 'Guadalajara|Monterrey':('Tras el 0-0 en el BBVA, a Chivas le basta el empate en el Akron; Rayados está obligado a ganar', 'Claro Sports', 'https://www.clarosports.com/us/chivas-vs-monterrey-lo-que-debes-saber-para-el-partido-de-vuelta-y-donde-ver-en-ee-uu/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Tottenham|Arsenal','Athletic Club|Real Madrid','Barcelona SC|Macará','Newcastle|Sunderland']
ACIERTOS=[
 ('AZ vs PSV', '1-2', '91 % · sáb 5', 'NL Times', 'https://nltimes.nl/2026/12/06/psv-stun-az-last-gasp-winner-91st-minute-equaliser'),
 ('RB Leipzig vs Mainz', '1-3', '90 % · sáb 5', 'RB Leipzig', 'https://rbleipzig.com/en/match-news/match-report-rb-leipzig-vs-fsv-mainz-05-bundesliga-5th-december-2026'),
 ('Bayer Leverkusen vs Gladbach', '3-1', '90 % · sáb 5', 'DFB Datencenter', 'https://datencenter.dfb.de/datencenter/bundesliga/2026-27/12-spieltag/bayer-leverkusen-borussia-moenchengladbach-2419458'),
 ('Sparta Rotterdam vs NEC', '0-3', '90 % · sáb 5', 'ESPN', 'https://www.espn.com/soccer/match/_/gameId/401875523'),
 ('Frosinone vs Inter', '4-4', '86 % · sáb 5', 'ESPN', 'https://africa.espn.com/football/match/_/gameId/401875023'),
]
LLEGAN={
 "ADO Den Haag|Excelsior": [
  "ADO Den Haag es 17.º con 9 puntos en 14 jornadas (2G-3E-9P) y perdió 4 de sus últimos 5 de liga; viene de caer 3-4 en casa ante Utrecht (FootballPredictions.com)",
  "Excelsior es 10.º con 17 puntos y llega con dos triunfos seguidos en liga: 3-2 en el campo de Feyenoord y 1-0 a Telstar; el martes cayó en penales ante Willem II en la Copa (FootballPredictions.com / Sportsgambler)",
  "Partido de goles en la historia: el Over 2.5 se dio en 15 de los últimos 20 duelos directos; ADO concede 2,3 goles por partido y KickOff da 71% al Over 2.5 (FootballPredictions.com / KickOff)",
  "Fuentes: FootballPredictions.com, KickOff, Sportsgambler, Flashscore"
 ],
 "Heerenveen|Cambuur": [
  "Heerenveen ganó sus últimos seis partidos de liga, incluido un 5-3 a Feyenoord, y está a cinco puntos del líder PSV (Sports Mole)",
  "Cambuur es 8.º, sumó 11 puntos en sus últimos seis partidos y promedia 2,6 goles por juego en sus últimos 10 de liga (Sports Mole / Sportsgambler)",
  "Ambos ganaron en la Copa a mitad de semana: Heerenveen 3-0 a De Treffers y Cambuur 2-1 en RKC Waalwijk (Sportsgambler)",
  "Fuentes: Sports Mole, Sportsgambler"
 ],
 "Ajax|FC Utrecht": [
  "Ajax es 3.º con 29 puntos, a tres del líder PSV, e invicto en 10 partidos en todas las competiciones (Sports Mole)",
  "Utrecht es 13.º con 15 puntos y ha recibido 40 goles en liga, la segunda peor defensa; 9 de sus últimos 10 partidos de liga tuvieron más de 2,5 goles (Sports Mole / Sportsgambler)",
  "Utrecht no pierde ante Ajax en sus últimos cuatro duelos de liga, con tres victorias (Sports Mole)",
  "Fuentes: Sports Mole, Sportsgambler"
 ],
 "Go Ahead Eagles|Twente": [
  "Twente es 2.º con 30 puntos y la defensa más sólida del grupo de arriba (13 goles en contra en 14 jornadas) (Sportsgambler)",
  "Go Ahead Eagles es 9.º con 17 puntos y perdió sus dos últimos partidos de liga: 0-1 con Fortuna Sittard y 0-4 en PSV (Sportsgambler)",
  "Twente ganó los dos últimos duelos directos, entre ellos un 4-1 en De Adelaarshorst; Weghorst suma 7 goles en sus últimos 10 partidos de liga (Sportsgambler)",
  "Fuentes: Sportsgambler, FootballPredictions.com"
 ],
 "Lazio|Atalanta": [
  "Lazio es líder con 35 puntos (11G-2E), invicta en la Serie A y con 14 partidos sin perder (Sportsgambler / Sports Mole)",
  "Atalanta es 10.ª con 18 puntos pero ganó sus dos últimos de liga (2-1 en Lecce y 1-0 en Monza) y empató 4-4 con el Inter (Sports Mole)",
  "8 de los últimos 10 partidos de la Lazio en casa tuvieron más de 2,5 goles; Krstovic lleva 7 goles en los últimos 10 de liga de la Atalanta (Sportsgambler)",
  "Fuentes: Sports Mole, Sportsgambler"
 ],
 "Juventus|Udinese": [
  "Juventus es 8.ª con 21 puntos y viene de caer 0-3 en Como, aunque ganó 2-1 a Sassuolo en la Coppa Italia el miércoles (Sportsgambler / Sports Mole)",
  "Udinese es 17.ª con 9 puntos, su peor arranque del siglo, y estrena entrenador: Paolo Zanetti reemplazó a Kosta Runjaic (Sports Mole)",
  "Juventus ganó 9 de los últimos 10 duelos y Udinese perdió 8 de sus últimos 9 partidos de liga ante la Juve, marcando solo 2 goles (Sports Mole / Sportsgambler)",
  "Fuentes: Sports Mole, Sportsgambler"
 ],
 "AC Milan|Parma": [
  "Milan es 4.º con 30 puntos y ganó sus últimos cuatro de liga, incluido un 5-1 a Frosinone (Sportsgambler / Sports Mole)",
  "Parma es 19.º con 8 puntos y perdió sus últimos tres de liga: 1-2 con Bologna, 1-5 con Roma y 0-3 en Frosinone (Sportsgambler)",
  "Rabiot suma 6 goles en liga y 10 participaciones de gol en sus últimos ocho partidos; 9 de los últimos 10 partidos del Parma tuvieron más de 2,5 goles (Sports Mole / Sportsgambler)",
  "Fuentes: Sports Mole, Sportsgambler"
 ],
 "Elversberg|VfB Stuttgart": [
  "Elversberg, debutante en la Bundesliga, perdió sus últimos tres partidos de liga y no marca hace dos (0-1 con Freiburg y 0-5 en Colonia) (The Stats Zone)",
  "Stuttgart suma 14 puntos, ocho menos que a esta altura la temporada pasada, pero no pierde en liga hace cuatro y el martes pasó a cuartos de la Copa al ganar 2-1 a Dynamo Dresden (The Stats Zone / FootballPredictions.com)",
  "Elversberg recibió gol en siete partidos seguidos y sus tres victorias en casa tuvieron al menos tres goles; KickOff da 71% al Over 2.5 (The Stats Zone / KickOff)",
  "Fuentes: The Stats Zone, FootballPredictions.com, KickOff, Bundesliga.com"
 ],
 "Rennes|Brest": [
  "Rennes no tiene entrenador permanente y viene de perder 3-2 en Toulouse, pese al doblete en el descuento de Esteban Lepaul (Sports Mole)",
  "Brest ganó sus últimos cuatro partidos de liga sin recibir goles; su arquero Egil Selvik suma cuatro vallas invictas seguidas (Sports Mole / Sportsgambler)",
  "Rennes en casa: 7 victorias, 2 empates y 1 derrota en sus últimos 10, con 2 goles a favor por partido (Sportsgambler)",
  "Fuentes: Sports Mole, Sportsgambler"
 ],
 "Marseille|Nice": [
  "Marsella ganó 4 de sus últimos 5 partidos, el último 2-0 en Auxerre, y Amine Gouiri marcó en seis partidos oficiales seguidos (Sports Mole / Sportsgambler)",
  "Niza goleó 4-1 a Troyes con triplete de Elye Wahi, que suma 9 goles en liga (Sports Mole / Sportsgambler)",
  "Solo un punto separa a ambos en la tabla; el último duelo en el Vélodrome (26-04-2026) terminó 1-1 (Sports Mole / Sportsgambler)",
  "Fuentes: Sports Mole, Sportsgambler"
 ],
 "Charlotte FC|FC Cincinnati": [
  "Charlotte barrió a Chicago Fire con dos 2-1, ambos con goles en tiempo añadido (Biel al 102' y Toklomati) (MLS)",
  "Cincinnati llega 3-0 en playoffs: 3-1 a Orlando y dos 1-0 a Nashville; solo 1 gol recibido pese a encajar 75 en liga regular (MLS)",
  "Cincinnati nunca ganó en Bank of America Stadium (0-2-3); Charlotte es 10-3-4 en casa (FC Cincinnati)",
  "Fuentes: mlssoccer.com, fccincinnati.com"
 ],
 "FC Dallas|St Louis City": [
  "Dallas (2.º del Oeste) eliminó a Portland en dos partidos; Petar Musa suma 22 goles, segundo en la Bota de Oro (MLS)",
  "St. Louis (3.º) superó a LAFC en tres partidos con gol decisivo de Alexandru Mățan; Rafael Navarro lleva 9 goles en 15 partidos desde su llegada (MLS)",
  "St. Louis ganó en octubre la US Open Cup y busca el doblete; Dallas persigue su primera MLS Cup (MLS)",
  "Fuentes: mlssoccer.com"
 ],
 "Vancouver Whitecaps|San Jose Earthquakes": [
  "Vancouver, 1.º del Oeste, cerró 2026 con récords del club: 64 pts, 74 goles a favor y 34 en contra (MLS / Whitecaps FC)",
  "Vancouver eliminó a Real Salt Lake 2-0 y 1-0; Brian White lleva 20 goles y Thomas Müller arrastra una lesión en el isquiotibial (Whitecaps FC / MLS)",
  "San José superó a Houston en tres partidos (2-1, 2-3, 3-1) y pasa de ronda por primera vez desde 2010 (MLS / VAVEL)",
  "Fuentes: mlssoccer.com, whitecapsfc.com, vavel.com"
 ],
 "Guadalajara|Monterrey": [
  "La ida terminó 0-0 en el BBVA; a Chivas, líder general, le basta el empate y Monterrey está obligado a ganar (Claro Sports / TUDN)",
  "Chivas no pierde en sus últimos cuatro duelos oficiales con Rayados (4-2, 3-2, 1-0 y 0-0) y eliminó a Pachuca 4-1 en el Akron (Claro Sports)",
  "Rayados arrastra dudas físicas de Orbelín Pineda, Víctor Guzmán, Ocampos y Rossi; De la Rosa salió con molestias en la ida (Telemundo / Claro Sports)",
  "Fuentes: clarosports.com, tudn.com, telemundo.com"
 ]
}

# ---- Lunes 7-dic-2026 (rutina diaria): previas reales de cada partido ----
_FP2='https://footballpredictions.com/footballpredictions/'
LINK={
 'Venezia|Sassuolo':('El colista Venezia (7 pts) recibe a un Sassuolo que lleva 9 jornadas sin ganar', 'FootballPredictions.com', _FP2+'serieapredictions/venezia-vs-sassuolo-prediction-07-12-2026/'),
 'Fiorentina|Cagliari':('Fiorentina, 16.ª y con dos derrotas seguidas, recibe al Cagliari en el Artemio Franchi', 'Fútbol Total', 'https://futboltotal.futbol/partido/fiorentina-vs-cagliari-serie-a-1550219'),
 'Sevilla|Málaga':('Derbi andaluz: el Sevilla, 5.º con 22 puntos, recibe al colista Málaga, aún sin ganar en liga', 'FootballPredictions.com', _FP2+'primeradivisionpredictions/sevilla-vs-malaga-prediction-07-12-2026/'),
 'Alverca|Moreirense':('Duelo parejo entre el 9.º (Alverca, 15 pts) y el 10.º (Moreirense, 14 pts)', 'FootballPredictions.com', _FP2+'portugal-primeira-liga-predictions/alverca-vs-moreirense-prediction-07-12-2026/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Sevilla|Málaga','Venezia|Sassuolo','Alverca|Moreirense']
COL.update({'Fiorentina':'#5b2a86','Cagliari':'#9b1b30','Venezia':'#111111','Sassuolo':'#00a752','Sevilla':'#f4f4f4','Málaga':'#5ba4d8','Alverca':'#d0021b','Moreirense':'#0b7a3b'})
ACIERTOS=[
 ('Ajax vs FC Utrecht', '4-0', '91 % · dom 6', 'Sportschau', 'https://www.sportschau.de/live-und-ergebnisse/fussball/niederlande-eredivisie/ma12126205/ajax-amsterdam_fc-utrecht/blitztabelle'),
 ('Go Ahead Eagles vs Twente', '3-2', '88 % · dom 6', 'Sportschau', 'https://www.sportschau.de/live-und-ergebnisse/fussball/niederlande-eredivisie/ma12126214/go-ahead-eagles_twente-enschede/blitztabelle'),
 ('Charlotte FC vs FC Cincinnati', '3-1', '88 % · dom 6', 'FC Cincinnati', 'https://www.fccincinnati.com/news/fc-cincinnati-end-2026-mls-cup-playoffs-run-in-3-1-loss-to-charlotte-fc-as-too-many-moments-just-don-t-go-their-way'),
 ('Elversberg vs VfB Stuttgart', '5-2', '87 % · dom 6', 'ZDFheute', 'https://www.zdfheute.de/sport/Bundesliga-26-27/12194068'),
 ('Rennes vs Brest', '4-3', '80 % · dom 6', 'Sportschau', 'https://www.sportschau.de/live-und-ergebnisse/fussball/frankreich-ligue-1/ma12132295/stade-rennais_stade-brest/blitztabelle'),
]
LLEGAN={
 "Fiorentina|Cagliari": [
  "Fiorentina es 16.ª con 9 puntos (2G-3E-8D, 17 goles a favor y 29 en contra) y viene de dos derrotas seguidas sin marcar: 0-3 en Monza y 0-1 en Udine (Fútbol Total)",
  "Cagliari es 12.º con 16 puntos pero solo marcó 10 goles en 13 jornadas y ganó 1 de sus últimos 5 (Fútbol Total)",
  "Los partidos de la Fiorentina promedian 3,3 goles en sus últimos 10, con ambos marcando en el 70 %; De Gea es duda por una lesión en el gemelo (FootballPredictions.com / Calciomercato)",
  "Fuentes: Fútbol Total, FootballPredictions.com, Calciomercato"
 ],
 "Venezia|Sassuolo": [
  "Venezia es último con 7 puntos (2G-1E-10D, 8 goles a favor y 25 en contra) y marca 0,6 goles por partido en sus últimos 10 (Fútbol Total / FootballPredictions.com)",
  "Sassuolo suma 9 puntos en 13 partidos, recibió 31 goles y lleva 9 jornadas sin ganar en liga (Fútbol Total / FootballPredictions.com)",
  "Venezia viene de 0-0 con Bologna; Sassuolo empató 0-0 con Napoli y cayó 2-1 con Juventus en la Coppa Italia (Fútbol Total)",
  "Fuentes: Fútbol Total, FootballPredictions.com"
 ],
 "Sevilla|Málaga": [
  "Sevilla es 5.º con 22 puntos y viene de ganar 4-2 a la Real Sociedad y 8-1 al Atlético Paso en la Copa (Fútbol Total / FootballPredictions.com)",
  "Málaga es colista con 5 puntos, sin victorias en liga (0G-5E-9D) y cuatro derrotas seguidas, la última 3-4 ante el Athletic (FootballPredictions.com / Fútbol Total)",
  "Bajas: en el Sevilla, Carmona, A. González, Marcão y M. Sierra; en el Málaga, Garrido, Lobete y Ochoa (FootballPredictions.com)",
  "Fuentes: FootballPredictions.com, Fútbol Total"
 ],
}

# ---- Martes 8-dic-2026 (rutina diaria): previas reales de cada partido ----
LINK={
 'Universitario|Alianza Lima':('Final de la Liga 1: Universitario recibe a Alianza Lima en el Monumental; en 2026 la U ganó los dos clásicos (1-0 y 2-1)', 'Caretas', 'https://caretas.pe/deportes/universitario-alianza-lima-final-liga-1/'),
 'América de Cali|Bucaramanga':('América necesita ganarle a Bucaramanga y esperar lo que pase en Bogotá para llegar a la final', 'Semana', 'https://www.semana.com/deportes/articulo/millonarios-vs-cali-y-america-vs-bucaramanga-hora-y-canal-para-ver-los-partidos-decisivos/202639/'),
 'Millonarios|Deportivo Cali':('Millonarios, líder del grupo B con 8 puntos, recibe al eliminado Deportivo Cali: ganar lo acerca a la final', 'Infobae', 'https://www.infobae.com/colombia/deportes/2026/12/07/millonarios-vs-deportivo-cali-hora-y-donde-ver-uno-de-los-partidos-que-definira-un-clasificado-a-la-final-de-la-liga-betplay-2026-ii/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Universitario|Alianza Lima','Millonarios|Deportivo Cali','América de Cali|Bucaramanga']
COL.update({'Universitario':'#f2e6c9','Alianza Lima':'#0a1f5c','América de Cali':'#c8102e','Bucaramanga':'#f5c400','Millonarios':'#0a2a66','Deportivo Cali':'#0b7a3a'})
ACIERTOS=[
 ('Fiorentina vs Cagliari', '3-1', '81 % · lun 7', 'AGI', 'https://www.agi.it/sport/news/2026-12-07/fiorentina-cagliari-serie-a-calcio-40341982/'),
 ('Venezia vs Sassuolo', '2-1', '79 % · lun 7', 't-online', 'https://www.t-online.de/sport/live-ticker/fussball/serie-a/sdc_fm-57558/venezia-fc-sassuolo-serie-a-im-liveticker.html'),
 ('Sevilla vs Málaga', '6-1', '72 % · lun 7', 'GidStats', 'https://gidstats.com/es/futbol/la-liga/2026-12-07-1570481-sevilla-malaga/'),
 ('Alverca vs Moreirense', '4-2', '72 % · lun 7', 'Observador', 'https://observador.pt/2026/12/07/alverca-vence-moreirense-por-4-2-na-13-a-jornada-e-sobe-ao-nono-lugar-da-i-liga/'),
]
LLEGAN={
 "Universitario|Alianza Lima": [
  "Final de ida de la Liga 1 2026 en el Monumental (martes 8, 6:00 p. m.); la vuelta es el domingo 13 en Matute (Caretas)",
  "En 2026 Universitario ganó los dos clásicos: 1-0 en el Apertura (gol de Martín Pérez Guedes) y 2-1 en Matute en el Clausura (Valera y Alzugaray; Girotti para Alianza) (Caretas)",
  "Universitario llegó a la final tras vencer 3-1 a Sport Huancayo el 4 de diciembre (Ahora)",
  "Fuentes: Caretas, Ahora"
 ],
 "Millonarios|Deportivo Cali": [
  "Grupo B tras la fecha 5: Millonarios 8 pts (+3), Bucaramanga 8 (+1), América 6 y Cali 3, ya eliminado (Infobae / Publimetro)",
  "Millonarios viene de perder 1-0 en Bucaramanga (gol de Luciano Pons al 50') (Infobae)",
  "Cali pelea un cupo a la Copa Sudamericana por la reclasificación: es 8.º con 65 puntos (Semana)",
  "Fuentes: Infobae, Publimetro, Semana"
 ],
 "América de Cali|Bucaramanga": [
  "América (6 pts) debe ganar y esperar que Millonarios no gane; tiene el «punto invisible» por terminar 2.º en la fase regular (Semana / Infobae)",
  "Bucaramanga (8 pts) clasifica si gana y Millonarios no supera su diferencia de gol (Semana)",
  "América viene de empatar 2-2 con Deportivo Cali en Palmaseca (Publimetro)",
  "Fuentes: Semana, Infobae, Publimetro"
 ],
}

# ---- Miércoles 9-dic-2026 (rutina diaria): previas reales de cada partido ----
LINK={
 'Atlético Nacional|Once Caldas':('Duelo de eliminados en el Atanasio: Nacional cierra un 2026 sin títulos ante Once Caldas', 'ESPN', 'https://espndeportes.espn.com/futbol/colombia/nota/_/id/17615880/nacional-vs-once-caldas-fecha-6-cuadrangulares-liga-betplay-equipo-fecha-hora-y-tv-en-vivo'),
 'Santa Fe|Independiente Medellín':('Medellín llega con un empate a favor y Santa Fe está obligado a ganar en El Campín para ir a la final', 'Diario Occidente', 'https://occidente.co/deportes/medellin-vs-santa-fe-fase-final-grupo-a/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Santa Fe|Independiente Medellín','Atlético Nacional|Once Caldas']
COL.update({'Santa Fe':'#c8102e','Independiente Medellín':'#0a3d91','Atlético Nacional':'#0b8a3c','Once Caldas':'#f2f2f2'})
ACIERTOS=[
 ('América de Cali vs Bucaramanga', '1-2', '75 % · mar 8', 'Gol Caracol', 'https://www.noticiascaracol.com/golcaracol/futbol-colombiano/tabla-de-posiciones-del-grupo-b-de-liga-betplay-2026-ii-bucaramanga-clasifico-a-la-final-so35'),
]
LLEGAN={
 "Santa Fe|Independiente Medellín": [
  "Grupo A tras la fecha 5: Medellín 9 puntos (+1), Santa Fe 8 (+3), Nacional 6 y Once Caldas 4, ya eliminados (Minuto60 / Diario Occidente)",
  "Santa Fe debe ganar en El Campín; a Medellín le alcanza el empate (Win Sports / Diario Occidente)",
  "Santa Fe viene de ganar 1-0 en Manizales (gol de Ómar Fernández Frasica al 38'); Medellín, de ganarle 2-0 el clásico a Nacional con goles de Quintero y Simarra (Minuto60)",
  "Fuentes: Minuto60, Diario Occidente, Win Sports"
 ],
 "Atlético Nacional|Once Caldas": [
  "Los dos ya están eliminados; el partido cuenta para la reclasificación (ESPN / ClaroSports)",
  "Goleadores del semestre: Alfredo Morelos 9 goles en Nacional y Jefry Zapata 6 en Once Caldas (ESPN)",
  "En los cuadrangulares empataron 0-0 en Manizales el 21 de noviembre (ESPN / ClaroSports)",
  "Fuentes: ESPN, ClaroSports"
 ],
}

# ---- Sábado 12-dic-2026 (rutina diaria): previas reales de cada partido ----
LINK={
 'Levante|Alavés':('El Levante, 18.º con 12 puntos y sin ganar en liga desde el 21 de octubre, recibe a un Alavés invicto en cinco', 'Sports Mole', 'https://www.sportsmole.co.uk/football/levante/preview/levante-vs-alaves-prediction-team-news-lineups_610898.html'),
 'Cagliari|Venezia':('El Venezia, 17.º, ha perdido sus seis salidas de la temporada; el Cagliari es 12.º', 'Squawka', 'https://www.squawka.com/en/news/previews/cagliari-vs-venezia-predictions-betting-tips-12-12-26/'),
 'FC Koln|RB Leipzig':('El Leipzig llega a Colonia invicto en sus últimos seis partidos fuera, con cuatro victorias', 'Sports Mole', 'https://www.sportsmole.co.uk/football/fc-koln/preview/fc-koln-vs-rb-leipzig-prediction-team-news-lineups_610963.html'),
 'Borussia Dortmund|Augsburg':('El líder Dortmund (27 puntos) recibe a un Augsburgo que suma cuatro victorias seguidas', 'Sports Mole', 'https://www.sportsmole.co.uk/football/borussia-dortmund/bundesliga-title-race/preview/dortmund-vs-augsburg-prediction-team-news-lineups_610935.html'),
 'Paderborn|Elversberg':('El Elversberg perdió sus últimas cuatro salidas con un global de 12-1 antes de visitar Paderborn', 'Sports Mole', 'https://www.sportsmole.co.uk/football/paderborn/preview/sc-paderborn-vs-elversberg-prediction-team-news-lineups_610933.html'),
 'VfB Stuttgart|Union Berlin':('El Union Berlin, 17.º con 7 puntos, llega con cuatro derrotas seguidas y ocho partidos sin ganar', 'Sports Mole', 'https://www.sportsmole.co.uk/football/stuttgart/preview/stuttgart-vs-union-berlin-prediction-team-news-lineups_610966.html'),
 'Fulham|Brentford':('Derbi del oeste de Londres: el Fulham ha marcado en sus últimas 10 jornadas de Premier', 'Sports Mole', 'https://www.sportsmole.co.uk/football/fulham/west-london-derby/preview/fulham-vs-brentford-prediction-team-news-lineups_610875.html'),
 'Ipswich Town|Newcastle':('El Ipswich, 17.º con 12 puntos, suma ocho jornadas sin ganar antes de recibir al Newcastle', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/premierleaguepredictions/ipswich-vs-newcastle-prediction-12-12-2026/'),
 'Liverpool|Leeds United':('El Liverpool, 3.º con 25 puntos, recibe al Leeds, 5.º con 23', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/premierleaguepredictions/liverpool-vs-leeds-united-prediction-12-12-2026/'),
 'Villarreal|Rayo Vallecano':('El Villarreal suma cinco victorias seguidas y recibe a un Rayo que solo ganó uno de siete partidos fuera', 'Sports Mole', 'https://www.sportsmole.co.uk/football/villarreal/preview/villarreal-vs-rayo-vallecano-prediction-team-news-lineups_610921.html'),
 'FC Utrecht|Fortuna Sittard':('El Utrecht, 14.º y con 44 goles en contra, recibe a un Sittard 7.º que solo perdió tres partidos', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/netherlands-eredivisie-predictions/utrecht-vs-sittard-prediction-12-12-2026/'),
 'Estoril|Santa Clara':('El Estoril, 18.º con 3 puntos en 12 jornadas, recibe a un Santa Clara 4.º con 25', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/portugal-primeira-liga-predictions/estoril-vs-santa-clara-prediction-12-12-2026/'),
 'Paris Saint-Germain|Paris FC':('Derbi de París: el PSG busca su 11.ª victoria seguida ante un Paris FC 3.º con 24 puntos', 'Sports Mole', 'https://www.sportsmole.co.uk/football/psg/ligue-1-title-race/preview/psg-vs-paris-fc-prediction-team-news-lineups_610883.html'),
 'Lecce|Sassuolo':('El Sassuolo iguala su peor racha en la Serie A: 10 partidos sin ganar y solo 9 puntos', 'Sports Mole', 'https://sportsmole.co.uk/football/news/lecce-vs-sassuolo-prediction-team-news-lineups_610920.html'),
 'Manchester City|Chelsea':('El City, 2.º a cuatro puntos del Arsenal, recibe a un Chelsea sin Reece James ni João Pedro', 'Sports Mole', 'https://www.sportsmole.co.uk/football/man-city/preview/man-city-vs-chelsea-prediction-team-news-lineups_610876.html'),
 'Borussia Monchengladbach|Eintracht Frankfurt':('El colista Gladbach, con 5 puntos, recibe a un Frankfurt que lleva siete partidos sin perder', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/bundesligapredictions/monchengladbach-vs-frankfurt-prediction-12-12-2026/'),
 'Málaga|Barcelona':('El líder Barcelona visita al colista Málaga, que aún no ganó en 15 jornadas de LaLiga', 'Sports Mole', 'https://www.sportsmole.co.uk/football/barcelona/race-for-the-la-liga-title/preview/malaga-vs-barcelona-prediction-team-news-lineups_610947.html'),
 'Heerenveen|Go Ahead Eagles':('El Heerenveen, 4.º con 30 puntos, encadena nueve victorias seguidas en todas las competiciones', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/netherlands-eredivisie-predictions/heerenveen-vs-go-ahead-eagles-prediction-12-12-2026/'),
 'Maritimo|Rio Ave':('Marítimo (17.º, 8 puntos) y Rio Ave llegan sin ganar en sus últimos cinco partidos de liga', 'ToffeeWeb', 'https://www.toffeeweb.com/maritimo-v-rio-ave-betting-tips-liga-portugal-12-12-2026/'),
 'Como|Bologna':('El Bolonia llega a Como con siete jornadas sin perder en la Serie A', 'The Stats Zone', 'https://www.thestatszone.com/como-vs-bologna-preview-team-news-prediction-248107'),
 'Nice|Lens':('El Niza (8.º, 20 puntos) recibe a un Lens 11.º que no tendrá a Edouard ni a Nawrocki', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/ligue1predictions/nice-vs-lens-prediction-12-12-2026/'),
 'Angers|Strasbourg':('El Angers, 17.º con 8 puntos, llega con cinco derrotas seguidas ante un Estrasburgo 14.º', 'Sports Mole', 'https://www.sportsmole.co.uk/football/angers/preview/angers-vs-strasbourg-prediction-team-news-lineups_610954.html'),
 'Brest|Troyes':('El Brest, 7.º con 21 puntos y cuatro victorias en sus últimos cinco, recibe a un Troyes 16.º', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/ligue1predictions/brest-vs-troyes-prediction-12-12-2026/'),
 'Le Havre|Le Mans':('El Le Havre, 18.º con 5 puntos y siete bajas, recibe al Le Mans, 13.º con 15', 'ToffeeWeb', 'https://www.toffeeweb.com/le-havre-v-le-mans-betting-tips-ligue-1-12-12-2026/'),
 'PEC Zwolle|Excelsior':('El Zwolle lleva siete partidos de liga sin perder; el Excelsior encaja muchos goles últimamente', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/netherlands-eredivisie-predictions/zwolle-vs-excelsior-prediction-12-12-2026/'),
 'Real Betis|Racing de Santander':('El Betis, 4.º con 30 puntos, no pierde en casa ante el Racing desde mayo de 1998', 'Sports Mole', 'https://www.sportsmole.co.uk/football/betis/preview/betis-vs-racing-prediction-team-news-lineups_610914.html'),
 'Gil Vicente|Sporting CP':('El Sporting, 3.º con 27 puntos, visita al Gil Vicente 5.º sin Eduardo Quaresma, suspendido', 'FootballPredictions.com', 'https://footballpredictions.com/footballpredictions/portugal-primeira-liga-predictions/gil-vicente-vs-sporting-prediction-12-12-2026/'),
 'Orense|Manta':('Manta llega a Machala ya descendido; a Orense le basta no perder por goleada para salvarse', 'Teleamazonas', 'https://www.teleamazonas.com/deportes/futbol/ligapro/manta-fc-desciende-serie-b-delfin-sc-ligapro-2026-135413/'),
 'Delfín|Técnico Universitario':('Delfín necesita golear a Técnico en Jocay y que Orense pierda para seguir en Serie A', 'El Comercio', 'https://www.elcomercio.com/deportes/futbol/delfin-orense-descenso-ecuador-manta-permanencia/'),
 'New England Revolution|Charlotte FC':('Revolution y Charlotte se juegan en Foxborough el pase a la MLS Cup del 18 de diciembre', 'MLSsoccer.com', 'https://www.mlssoccer.com/playoffs/2026/news/eastern-conference-final-your-guide-to-new-england-revolution-vs-charlotte-fc-2026'),
 'Vancouver Whitecaps|St Louis City':('Vancouver, con seis victorias seguidas (récord del club), recibe a St. Louis en la final del Oeste', 'MLSsoccer.com', 'https://www.mlssoccer.com/playoffs/2026/news/western-conference-final-your-guide-to-vancouver-whitecaps-vs-st-louis-city-2026'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Manchester City|Chelsea', 'Málaga|Barcelona', 'Orense|Manta', 'New England Revolution|Charlotte FC']
ACIERTOS=[
 ('Santa Fe vs Independiente Medellín', '2-0', '78 % · mié 9', 'Claro Sports', 'https://www.clarosports.com/colombia/liga-bet-play/santa-fe-vs-independiente-medellin-en-vivo-la-liga-betplay-2026-ii-goles-al-momento-resultado-y-minuto-a-minuto-de-la-fecha-6-de-cuadrangulares/'),
 ('Atlético Nacional vs Once Caldas', '2-2', '72 % · mié 9', 'Diario Occidente', 'https://occidente.co/deportes/james-rodriguez-salvo-a-nacional-con-empate-2-2/'),
]
LLEGAN={
 'FC Utrecht|Fortuna Sittard': ['El Utrecht ha marcado 27 goles y encajado 44 en 15 jornadas; perdió 4 de sus últimos 5 de liga (FootballPredictions.com)', 'En la Copa KNVB ganó 2-5 en Emmen el 3 de diciembre (SportsGambler)', 'El Sittard es 7.º con 24 puntos y empató 0-0 con el Zwolle en la última jornada (FootballPredictions.com)', 'Fuentes: FootballPredictions.com, SportsGambler'],
 'Borussia Monchengladbach|Eintracht Frankfurt': ['Gladbach colista con 5 puntos, 16 goles a favor y 32 en contra (FootballPredictions.com)', 'El Frankfurt suma siete partidos sin perder en todas las competiciones (Sports Mole)', 'Vuelve Robin Hack en el Gladbach; el Frankfurt pierde a su capitán Robin Koch (Sports Mole)', 'Fuentes: FootballPredictions.com, Sports Mole'],
 'Borussia Dortmund|Augsburg': ['Dortmund líder con 27 puntos (8-3-1) y viene de ganar 2-1 al Inter en la Champions (Sports Mole)', 'El Augsburgo, 8.º con 18 puntos y 29 goles a favor, encadena cuatro victorias (Sports Mole)', 'El Dortmund no tendrá al portero Kobel ni a Emre Can (Sports Mole)', 'Fuentes: Sports Mole, FootballPredictions.com'],
 'Heerenveen|Go Ahead Eagles': ['El Heerenveen ganó sus últimos nueve partidos en todas las competiciones y lleva 31 goles en liga (FootballPredictions.com)', 'Los Go Ahead Eagles han encajado 34 goles en 15 jornadas (FootballPredictions.com)', 'Los Eagles vienen de ganar 3-2 al Twente tras perder 4-0 en el campo del PSV (Sports Mole)', 'Fuentes: FootballPredictions.com, Sports Mole'],
}

# ---- Domingo 13-dic-2026 (rutina diaria): previas reales de cada partido ----
_FP='https://footballpredictions.com/footballpredictions/'
LINK={
 'PSV|Telstar':('El líder PSV llega con cinco victorias seguidas; Perišić no volverá hasta 2027', 'FootballPredictions.com', _FP+'netherlands-eredivisie-predictions/psv-vs-telstar-prediction-13-12-2026/'),
 'Lazio|Roma':('Derbi de Roma en la cima: la Roma recupera a Soulé y Malen para visitar a la Lazio', 'FootballPredictions.com', _FP+'serieapredictions/lazio-vs-as-roma-prediction-13-12-2026/'),
 'Atlético de Madrid|Valencia':('El Atlético viene de perder 6-5 con el Betis; el Valencia, de ganar 3-0 al Getafe', 'FootballPredictions.com', _FP+'primeradivisionpredictions/atletico-madrid-vs-valencia-prediction-13-12-2026/'),
 'Willem II|ADO Den Haag':('Duelo de colistas: el Willem II ganó 1-0 al Feyenoord y el ADO perdió 4 de sus últimos 5', 'FootballPredictions.com', _FP+'netherlands-eredivisie-predictions/willem-ii-vs-ado-den-haag-prediction-13-12-2026/'),
 'Groningen|Feyenoord':('El Groningen suma ocho jornadas sin ganar; Hadj-Moussa vuelve con el Feyenoord', 'FootballPredictions.com', _FP+'netherlands-eredivisie-predictions/groningen-vs-feyenoord-prediction-13-12-2026/'),
 'Arsenal|Bournemouth':('El Arsenal viene de empatar con el Tottenham; Evanilson y Alex Scott vuelven en el Bournemouth', 'FootballPredictions.com', _FP+'premierleaguepredictions/arsenal-vs-bournemouth-prediction-13-12-2026/'),
 'Brighton|Everton':('El Brighton, 4.º con 24 puntos, encadena tres empates antes de recibir al Everton', 'ToffeeWeb', 'https://www.toffeeweb.com/brighton-hove-albion-v-everton-betting-tips-premier-league-13-12-2026/'),
 'Sunderland|Nottingham Forest':('El Sunderland perdió tres de sus últimos cuatro partidos antes de recibir al Forest', 'FootballPredictions.com', _FP+'premierleaguepredictions/sunderland-vs-nottingham-forest-prediction-13-12-2026/'),
 'Inter|Torino':('El Inter recibe a un Torino que no gana en sus últimos cinco partidos de liga', 'FootballPredictions.com', _FP+'serieapredictions/inter-vs-torino-prediction-13-12-2026/'),
 'Lorient|Lille':('El Lille pierde a Tiago Santos para el resto de la temporada antes de visitar Lorient', 'FootballPredictions.com', _FP+'ligue1predictions/lorient-vs-lille-prediction-13-12-2026/'),
 'Mainz|Freiburg':('El Friburgo, con tres victorias y dos empates en sus últimos cinco, visita al Mainz', 'FootballPredictions.com', _FP+'bundesligapredictions/mainz-vs-freiburg-prediction-13-12-2026/'),
 'Deportivo La Coruña|Athletic Club':('Vivian, Sannadi y Yuri vuelven a la convocatoria del Athletic para visitar Riazor', 'FootballPredictions.com', _FP+'primeradivisionpredictions/deportivo-vs-athletic-bilbao-prediction-13-12-2026/'),
 'AZ|NEC':('Linssen vuelve de sanción en el NEC; el AZ no tendrá a Oufkir', 'FootballPredictions.com', _FP+'netherlands-eredivisie-predictions/az-vs-nijmegen-prediction-13-12-2026/'),
 'Rennes|Monaco':('El Mónaco pierde a Vanderson por una contractura antes de visitar Rennes', 'FootballPredictions.com', _FP+'ligue1predictions/rennes-vs-monaco-prediction-13-12-2026/'),
 'Coventry City|Aston Villa':('El Aston Villa llega con diez partidos sin perder; Yirenkyi y Amenda, disponibles en el Coventry', 'FootballPredictions.com', _FP+'premierleaguepredictions/coventry-vs-aston-villa-prediction-13-12-2026/'),
 'Hoffenheim|Bayern Munich':('El Bayern visita al Hoffenheim, que no tendrá a Kabak por sanción', 'FootballPredictions.com', _FP+'bundesligapredictions/hoffenheim-vs-bayern-munich-prediction-13-12-2026/'),
 'Parma|Fiorentina':('El Parma llega con cuatro derrotas seguidas y sin Fabbian, expulsado', 'FootballPredictions.com', _FP+'serieapredictions/parma-vs-fiorentina-prediction-13-12-2026/'),
 'Real Sociedad|Getafe':('La Real Sociedad suma cuatro derrotas seguidas; el Getafe, sin Boselli por sanción', 'FootballPredictions.com', _FP+'primeradivisionpredictions/real-sociedad-vs-getafe-prediction-13-12-2026/'),
 'Werder Bremen|Bayer Leverkusen':('El Leverkusen llega con cuatro victorias seguidas; el Werder, con Topp lesionado de rodilla', 'FootballPredictions.com', _FP+'bundesligapredictions/werder-bremen-vs-bayer-leverkusen-prediction-13-12-2026/'),
 'Crystal Palace|Manchester United':('Duelo en la zona baja: el Palace perdió sus últimos cuatro y el United solo ganó el último de cinco', 'FootballPredictions.com', _FP+'premierleaguepredictions/crystal-palace-vs-manchester-united-prediction-13-12-2026/'),
 'Ajax|Cambuur':('El Ajax no pierde en sus últimos cinco partidos; el Cambuur, sin Amofa ni Vink', 'FootballPredictions.com', _FP+'netherlands-eredivisie-predictions/ajax-vs-cambuur-prediction-13-12-2026/'),
 'Independiente del Valle|Barcelona SC':('Independiente, ya campeón, cierra el hexagonal ante un Barcelona que va a la Sudamericana', 'El Mercurio', 'https://elmercurio.com.ec/deportes/2026/12/11/ligapro-ultima-fecha-partidos/'),
 'Napoli|AC Milan':('El Milan llega con cinco victorias seguidas a Nápoles; el Napoli, con varias bajas', 'FootballPredictions.com', _FP+'serieapredictions/napoli-vs-milan-prediction-13-12-2026/'),
 'Lyon|Marseille':('Olympico en Lyon: el Marsella ganó cuatro de sus últimos cinco partidos', 'FootballPredictions.com', _FP+'ligue1predictions/lyon-vs-marseille-prediction-13-12-2026/'),
 'Real Madrid|Osasuna':('El Real Madrid recibe a Osasuna sin Tchouaméni, sancionado', 'FootballPredictions.com', _FP+'primeradivisionpredictions/real-madrid-vs-osasuna-prediction-13-12-2026/'),
 'FC Porto|Estrela Amadora':('El Porto, con cuatro victorias seguidas, recibe a un Estrela que perdió tres de sus últimos cinco', 'FootballPredictions.com', _FP+'portugal-primeira-liga-predictions/porto-vs-estrela-prediction-13-12-2026/'),
 'Universidad Católica|LDU Quito':('Liga de Quito necesita ganar a Católica y que Aucas no gane para ir a la Libertadores', 'El Comercio', 'https://www.elcomercio.com/deportes/futbol/aucas-liga-quito-ultimo-cupo-copa-libertadores-2027-hora/'),
 'Macará|Aucas':('Aucas depende de sí mismo en Ambato para el último cupo a la Libertadores 2027', 'Primicias', 'https://www.primicias.ec/deportes/ligapro/aucas-liga-quito-cupo-copa-libertadores-139160/'),
 'Santa Fe|Bucaramanga':('Final de ida en El Campín: Santa Fe llega con tres victorias y dos empates en sus últimos cinco', 'Claro Sports', 'https://www.clarosports.com/colombia/liga-bet-play/posibles-alineaciones-de-santa-fe-vs-bucaramanga-por-la-final-de-ida-de-la-liga-betplay-2026-ii/'),
 'Guadalajara|Cruz Azul':('Chivas necesita ganar por dos goles en el Akron tras el 2-1 de Cruz Azul en la ida', 'Claro Sports', 'https://www.clarosports.com/futbol/liga-mx/chivas-o-cruz-azul-que-necesitan-para-ser-campeon-o-bicampeon-de-la-liga-mx/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Lazio|Roma', 'Guadalajara|Cruz Azul', 'Universidad Católica|LDU Quito', 'Crystal Palace|Manchester United']
ACIERTOS=[
 ('Málaga vs Barcelona', '0-6', '86 % · sáb 12', 'ESPN', 'https://www.espn.co.uk/football/report/_/gameId/401882770'),
 ('Borussia Dortmund vs Augsburg', '4-2', '89 % · sáb 12', 'ESPN', 'https://www.espn.com/soccer/match/_/gameId/401884709'),
 ('FC Koln vs RB Leipzig', '4-1', '87 % · sáb 12', 'ESPN', 'https://www.espn.com/soccer/match/_/gameId/401884703/rb-leipzig-fc-cologne'),
 ('Manchester City vs Chelsea', '3-3', '81 % · sáb 12', 'Yahoo Sports', 'https://ca.sports.yahoo.com/soccer/premier-league/chelsea-manchester-city-13595985/'),
 ('Levante vs Alavés', '3-3', '84 % · sáb 12', 'Flashscore', 'https://www.flashscore.fr/match/football/alaves-hxt57t2q/levante-G8FL0ShI/'),
 ('Paderborn vs Elversberg', '1-4', '86 % · sáb 12', 'Flashscore', 'https://www.flashscore.de/spiel/fussball/elversberg-6in2Eknb/sc-paderborn-07-G2Op923t/?mid=fwZNHCJq'),
]
LLEGAN={
 'Groningen|Feyenoord': ['El Groningen no gana desde hace ocho jornadas de liga (racha LLLDD)', 'El Feyenoord tampoco llega bien: DLLDL en sus últimos cinco', 'Hadj-Moussa vuelve a la convocatoria del Feyenoord', 'Fuente: FootballPredictions.com'],
 'Werder Bremen|Bayer Leverkusen': ['El Leverkusen ganó sus últimos cuatro partidos (LWWWW)', 'El Werder alterna: WLWDL en sus últimos cinco', 'Werder sin Topp (rodilla); Leverkusen sin Medina, sancionado', 'Fuente: FootballPredictions.com'],
 'Ajax|Cambuur': ['El Ajax no pierde en sus últimos cinco (WDWDW)', 'El Cambuur llega con WLWDL', 'Cambuur sin Amofa ni Vink', 'Fuente: FootballPredictions.com'],
 'Real Madrid|Osasuna': ['El Real Madrid suma WWLWD en sus últimos cinco', 'Osasuna llega con LDWDW', 'Tchouaméni, sancionado, no juega', 'Fuente: FootballPredictions.com'],
}

# ---- Lunes 14-dic-2026 (rutina diaria): previas reales de cada partido ----
_SQ='https://www.squawka.com/en/news/previews/'
LINK={
 'Atalanta|Genoa':('La Atalanta, invicta en cuatro, recibe al Genoa sin Raspadori ni Hien; Krstovic lleva 9 goles', 'Squawka', _SQ+'atalanta-vs-genoa-predictions-betting-tips-14-12-26/'),
 'Juventus|Monza':('La Juventus, sin Yildiz ni Kolo Muani, recibe a un Monza que encaja 20 goles en 7 salidas', 'Squawka', _SQ+'juventus-vs-monza-predictions-betting-tips-14-12-26/'),
 'Hull City|Tottenham':('Hull City–Tottenham cierra la jornada 15 de la Premier el lunes por la noche', 'Squawka', 'https://www.squawka.com/us/news/premier-league/match-preview-hull-city-vs-tottenham-14-12-26-premier-league/'),
 'Espanyol|Celta de Vigo':('El Espanyol, invicto en cinco, recibe a un Celta que no gana desde hace seis jornadas', 'Squawka', _SQ+'espanyol-vs-celta-vigo-predictions-betting-tips-14-12-26/'),
 'Benfica|Sporting Braga':('El Benfica busca su séptima victoria seguida ante un Braga que llega invicto', 'Flashscore', 'https://www.flashscore.pt/noticias/futebol-liga-portugal-betclic-liga-portugal-benfica-e-sc-braga-concentram-atencoes-da-jornada-na-luz/zJpBV85U/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Hull City|Tottenham', 'Benfica|Sporting Braga', 'Espanyol|Celta de Vigo']
ACIERTOS=[
 ('Groningen vs Feyenoord', '6-5', '92 % · dom 13', 'ESPN', 'https://www.espn.co.uk/football/match/_/gameId/401875518'),
 ('Coventry City vs Aston Villa', '0-6', '84 % · dom 13', 'Flashscore', 'https://www.flashscore.nl/wedstrijd/voetbal/aston-villa-W00wmLO0/coventry-city-GOvB22xg/?mid=pfreXNmm'),
 ('Inter vs Torino', '3-3', '84 % · dom 13', 'Diretta', 'https://www.diretta.it/partita/calcio/inter-Iw7eKK25/torino-MZFZnvX4/?mid=27YLzrgn'),
 ('Real Madrid vs Osasuna', '5-0', '88 % · dom 13', 'Flashscore', 'https://www.flashscore.es/partido/futbol/ca-osasuna-ETdxjU8a/real-madrid-W8mj7MDD/?mid=fydcG967'),
 ('Rennes vs Monaco', '4-2', '82 % · dom 13', 'Flashscore', 'https://www.flashscore.com/match/football/monaco-2PIvr8o4/rennes-d2nnj1IE/?mid=fgg0SmTG'),
 ('PSV vs Telstar', '4-1', '84 % · dom 13', 'ESPN', 'https://www.espn.com.au/football/match/_/gameId/401875514'),
]
LLEGAN={
 'Atalanta|Genoa': ['La Atalanta (10.ª, 19 puntos) suma cuatro partidos sin perder, el último un 2-2 en Roma ante la Lazio', 'Marcó en 12 de sus 14 jornadas y encajó en 12 de 14; Krstovic lleva 9 goles', 'El Genoa (11.º, 17 puntos) ganó solo 2 de sus 6 salidas, con 5 goles a favor y 10 en contra', 'Fuente: Squawka'],
 'Juventus|Monza': ['La Juventus ganó 5 de sus 7 partidos en casa: 15 goles a favor y 4 en contra', 'El Monza perdió 6 de sus 7 salidas y encajó 20 goles fuera; 5 de esos 7 partidos tuvieron 4 goles o más', 'Varela lleva 12 de los 22 goles del Monza', 'Fuente: Squawka'],
}

# ---- Martes 15-dic-2026 (rutina diaria, revisado 06:15 ECU): sin partidos de liga hoy en las ligas que sigue el portal -> sin pronósticos.
# Solo copas (Copa del Rey 1/32 y Copa BetPlay, final de ida), fuera del modelo de liga. Aciertos de la portada: lunes 14 (5 de 5 en Over 1.5).
LINK={}; PRED=[]; DEST=[]; LLEGAN={}
ACIERTOS=[
 ('Atalanta vs Genoa', '3-0', '84 % · partido del día · lun 14', 'ANSA', 'https://www.ansa.it/liguria/notizie/2026/12/14/serie-a-atalanta-genoa-3-0_b18809a7-58b3-4ac1-992e-ec2ab0fb66fb.html'),
 ('Juventus vs Monza', '1-2', '84 % · lun 14', 'ANSA', 'https://www.ansa.it/sito/notizie/sport/calcio/2026/12/14/serie-a-juventus-monza-1-2_b4090189-9010-47a2-a45a-c25d081db051.html'),
 ('Benfica vs Sporting Braga', '3-2', '73 % · lun 14', 'zerozero', 'https://www.zerozero.pt/noticias/2026-12-14-benfica-sc-braga-cronica/1287621'),
 ('Hull City vs Tottenham', '2-0', '68 % · lun 14', 'Sky Sports', 'https://www.skysports.com/football/news/13623680/hull-city-2-0-tottenham-spurs-errors-gift-tigers-win-to-move-up-to-sixth-in-the-premier-league'),
 ('Espanyol vs Celta de Vigo', '1-1 · marcador exacto', '68 % · lun 14', 'ESPN', 'https://www.espn.com/soccer/match/_/gameId/401882772'),
]

# ---- Miércoles 16-dic-2026 (rutina diaria, sellado 05:34 ECU): 1 partido de liga, la final de vuelta de la Liga BetPlay 2026-II.
# Over 1.5 67,7 % (GOLES OPTIMISTAS): ningún partido llega a 80 % -> PRED vacío. Aciertos de la portada: lunes 14 (última jornada con pronósticos; el martes 15 no hubo).
LINK={
 'Bucaramanga|Santa Fe': ('Bucaramanga vs. Santa Fe: fecha, hora y dónde ver la final de vuelta de la Liga BetPlay 2026','Publimetro','https://www.publimetro.co/deportes/2026/12/14/bucaramanga-vs-santa-fe-fecha-hora-y-donde-ver-la-final-de-vuelta-de-la-liga-betplay-2026/'),
}
PRED=[]
DEST=['Bucaramanga|Santa Fe']
LLEGAN={
 'Bucaramanga|Santa Fe': ['Bucaramanga ganó la ida 2-0 en El Campín (goles de Fabry Castro y Emerson Batalla): es campeón si gana, empata o pierde por un gol', 'Santa Fe necesita ganar por 3 o más; si gana por 2, la final va a penales', 'Santa Fe informó una lesión muscular (isquiotibial izquierdo) de Omar Fernández Frasica, en duda para la vuelta', 'Fuentes: Publimetro y Minuto60'],
}

# ---- Jueves 17-dic-2026 (rutina diaria, revisado 05:50 ECU): sin partidos de liga hoy en las ligas que sigue el portal -> sin pronósticos.
# Solo copas (Copa del Rey 1/32, UEFA Conference League jornada 6, Carabao Cup), fuera del modelo de liga. Aciertos de la portada: miércoles 16 (1 de 1 en Over 1.5).
LINK={}; PRED=[]; DEST=[]; LLEGAN={}
ACIERTOS=[
 ('Bucaramanga vs Santa Fe', '1-3', '68 % · partido del día · mié 16', 'Gol Caracol', 'https://www.noticiascaracol.com/golcaracol/futbol-colombiano/bucaramanga-vs-santa-fe-en-vivo-minuto-a-minuto-de-la-final-de-la-liga-betplay-ii-2026-so35'),
]

# ---- Viernes 18-dic-2026 (rutina diaria, sellado 05:29 ECU): 4 partidos de liga (Serie A jornada 16, Bundesliga jornada 14 y la final de la MLS Cup).
# Los 4 tienen Over 1.5 de 80 % o más. Aciertos de la portada: miércoles 16 (última jornada con pronósticos; el jueves 17 no hubo partidos de liga).
LINK={
 'Frosinone|Lazio':('Frosinone vs Lazio: previa, novedades y alineaciones probables','Sports Mole','https://www.sportsmole.co.uk/football/lazio/preview/frosinone-vs-lazio-prediction-team-news-lineups_611296.html'),
 'Bayern Munich|Werder Bremen':('Bayern Múnich vs Werder Bremen: previa, bajas y alineaciones de la jornada 14','Khel Now','https://khelnow.com/football/bayern-munich-vs-werder-bremen-preview-bundesliga-202612'),
 'Lecce|Inter':('Lecce vs Inter: previa, novedades y alineaciones probables','Sports Mole','https://sportsmole.co.uk/football/lecce/preview/lecce-vs-inter-milan-prediction-team-news-lineups_611304.html'),
 'Vancouver Whitecaps|New England Revolution':('MLS Cup 2026: la guía de Vancouver Whitecaps vs New England Revolution','MLSsoccer.com','https://www.mlssoccer.com/news/mls-cup-2026-your-guide-to-vancouver-whitecaps-vs-new-england-revolution'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Vancouver Whitecaps|New England Revolution','Frosinone|Lazio','Lecce|Inter']
COL.update({'Vancouver Whitecaps':'#f4f4f4','New England Revolution':'#0a2240'})
ACIERTOS=[
 ('Bucaramanga vs Santa Fe', '1-3', '68 % · partido del día · mié 16', 'Gol Caracol', 'https://www.noticiascaracol.com/golcaracol/futbol-colombiano/bucaramanga-vs-santa-fe-en-vivo-minuto-a-minuto-de-la-final-de-la-liga-betplay-ii-2026-so35'),
]
LLEGAN={
 'Bayern Munich|Werder Bremen': ['El Bayern (4.º) perdió 3-1 en Hoffenheim y cortó una racha de 27 partidos de liga sin perder', 'Ganó sus últimos 4 duelos ante el Werder por 15-0 en el global; sin Kane ni Musiala (lesionados) ni Kimmich (sancionado)', 'El Werder no gana hace 3 partidos, pierde a Friedl por sanción y Füllkrug lleva 11 goles', 'Fuentes: Khel Now y SoccerNews'],
 'Lecce|Inter': ['El Inter (2.º, 34 puntos) marcó 3 goles o más en sus últimos 4 partidos de liga', 'Pero encajó 9 en los últimos 3 (4-4, 4-4 y 3-3); sin Calhanoglu, Zielinski ni Carlos Augusto', 'El Lecce (15.º, 13 puntos) perdió sus últimos 5 partidos de liga en casa, récord negativo del club', 'Fuentes: Football Whispers, SoccerNews y Sports Mole'],
 'Frosinone|Lazio': ['La Lazio es líder invicta: 12 victorias y 3 empates en 15 jornadas, y marcó en todas', 'El Frosinone (6.º) hizo 2 goles o más en sus últimos 7 partidos de liga en casa', 'Raimondo lleva 8 goles; Noslin, 7. Monterisi (Frosinone) está sancionado', 'Fuentes: Football Whispers, SoccerNews y Sports Mole'],
 'Vancouver Whitecaps|New England Revolution': ['Vancouver llega con 7 victorias seguidas, récord del club, y 64 puntos en la temporada regular', 'Brian White: 20 goles en liga y 3 en playoffs; Carles Gil (New England): 13 goles y 13 asistencias', 'New England está invicto en sus últimos 6 partidos ante Vancouver', 'Fuentes: MLSsoccer.com y Sports Mole'],
}

# ---- Sábado 19-dic-2026 (rutina diaria, sellado 05:28 ECU): 20 partidos de liga (Premier, LaLiga, Serie A, Bundesliga y Eredivisie).
# 13 con Over 1.5 de 80 % o más. Liga Portugal sin pronóstico (PJ por verificar). Aciertos de la portada: viernes 18.
LINK={
 'Brentford|Newcastle':('Brentford vs Newcastle: previa, novedades y alineaciones probables','Sports Mole','https://www.sportsmole.co.uk/football/brentford/preview/brentford-vs-newcastle-prediction-team-news-lineups_611338.html'),
 'Sevilla|Racing de Santander':('Sevilla vs Racing de Santander: previa, novedades y alineaciones probables','Sports Mole','https://sportsmole.co.uk/football/sevilla/preview/sevilla-vs-racing-prediction-team-news-lineups_611385.html'),
 'Sassuolo|Parma':('Sassuolo vs Parma: previa del derbi emiliano, novedades y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/sassuolo/preview/sassuolo-vs-parma-prediction-team-news-lineups_611375.html'),
 'Augsburg|Paderborn':('Augsburg vs Paderborn: previa, cuotas y alineaciones probables','FootballPredictions.com','https://footballpredictions.com/footballpredictions/bundesligapredictions/augsburg-vs-paderborn-prediction-19-12-2026/'),
 'Bayer Leverkusen|Eintracht Frankfurt':('Leverkusen vs Eintracht Frankfurt: previa, novedades y alineaciones probables','Sports Mole','https://sportsmole.co.uk/football/eintracht-frankfurt/bundesliga-title-race/preview/b-leverkusen-vs-frankfurt-prediction-team-news-lineups_611373.html'),
 'Elversberg|Hamburger SV':('Elversberg vs Hamburgo: previa, novedades y alineaciones probables','Sports Mole','https://www.sportsmole.co.uk/football/elversberg/preview/elversberg-vs-hamburger-sv-prediction-team-news-lineups_611372.html'),
 'Mainz|FC Koln':('Mainz vs Colonia: previa, cuotas y alineaciones probables','FootballPredictions.com','https://footballpredictions.com/footballpredictions/bundesligapredictions/mainz-vs-koln-prediction-19-12-2026/'),
 'Bournemouth|Coventry City':('Bournemouth vs Coventry City: previa y alineaciones probables','Squawka','https://www.squawka.com/ca/news/premier-league/match-preview-bournemouth-vs-coventry-city-19-12-26-premier-league/'),
 'Leeds United|Fulham':('Leeds United vs Fulham: previa, novedades y alineaciones probables','Sports Mole','https://sportsmole.co.uk/football/leeds-united/preview/leeds-vs-fulham-prediction-team-news-lineups_611335.html'),
 'Manchester City|Hull City':('Manchester City vs Hull City: previa, novedades y alineaciones probables','Sports Mole','https://sportsmole.co.uk/football/man-city/preview/man-city-vs-hull-city-prediction-team-news-lineups_611331.html'),
 'Valencia|Espanyol':('Valencia vs Espanyol: previa, novedades y alineaciones probables','Sports Mole','https://www.sportsmole.co.uk/football/valencia/preview/valencia-vs-espanyol-prediction-team-news-lineups_611406.html'),
 'Excelsior|AZ':('Excelsior vs AZ: previa, cuotas y alineaciones probables','Sportsgambler','https://www.sportsgambler.com/betting-tips/football/excelsior-vs-az-alkmaar-prediction-lineups-odds-2026-12-19/'),
 'AC Milan|Como':('Milan vs Como: previa, novedades y alineaciones probables','Sports Mole','https://www.sportsmole.co.uk/football/ac-milan/preview/ac-milan-vs-como-prediction-team-news-lineups_611313.html'),
 'Liverpool|Tottenham':('Liverpool vs Tottenham: previa, novedades y alineaciones probables','Sports Mole','https://www.sportsmole.co.uk/football/liverpool/preview/liverpool-vs-spurs-prediction-team-news-lineups_611388.html'),
 'Osasuna|Villarreal':('Osasuna vs Villarreal: previa, novedades y alineaciones probables','Sports Mole','https://www.sportsmole.co.uk/football/osasuna/preview/osasuna-vs-villarreal-prediction-team-news-lineups_611384.html'),
 'RB Leipzig|Borussia Dortmund':('RB Leipzig vs Dortmund: previa y pronóstico de la jornada 14','Tips.GG','https://tips.gg/article/rb-leipzig-vs-borussia-dortmund-19-12-2026/'),
 'Fortuna Sittard|Sparta Rotterdam':('Fortuna Sittard vs Sparta Rotterdam: previa, cuotas y alineaciones','FootballPredictions.com','https://footballpredictions.com/footballpredictions/netherlands-eredivisie-predictions/sittard-vs-sparta-rotterdam-prediction-19-12-2026/'),
 'Roma|Juventus':('Roma vs Juventus: previa, novedades y alineaciones probables','Sports Mole','https://sportsmole.co.uk/football/roma/preview/roma-vs-juventus-prediction-team-news-lineups_611389.html'),
 'Barcelona|Real Sociedad':('Barcelona vs Real Sociedad: previa, novedades y alineaciones probables','Sports Mole','https://www.sportsmole.co.uk/football/barcelona/race-for-the-la-liga-title/preview/barcelona-vs-real-sociedad-prediction-team-news-lineups_611360.html'),
 'FC Utrecht|Heerenveen':('Utrecht vs Heerenveen: previa, cuotas y alineaciones probables','FootballPredictions.com','https://footballpredictions.com/footballpredictions/netherlands-eredivisie-predictions/utrecht-vs-heerenveen-prediction-19-12-2026/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Liverpool|Tottenham','Roma|Juventus','Barcelona|Real Sociedad','RB Leipzig|Borussia Dortmund']
ACIERTOS=[
 ('Frosinone vs Lazio', '2-6', '84 % · vie 18', 'ESPN', 'https://www.espn.com/soccer/match/_/gameId/401875016/lazio-frosinone'),
 ('Lecce vs Inter', '1-5', '86 % · vie 18', 'VAVEL', 'https://www.vavel.com/en-us/soccer/2026/12/18/1284302-us-lecce-vs-inter-milan-live-latest-score-goals-and-serie-a-updates.html'),
 ('Bayern Múnich vs Werder Bremen', '2-0', '89 % · partido del día · vie 18', 'ESPN', 'https://www.espn.com/soccer/report/_/gameId/401884700'),
]
LLEGAN={
 'FC Utrecht|Heerenveen': ['El Heerenveen es 3.º con 33 puntos y ganó sus últimos 9 partidos de liga (el último, 3-0 al Go Ahead Eagles)', 'El Utrecht es 13.º con 18 puntos y recibió 44 goles en 16 partidos (2,75 por partido)', 'Utrecht sin Jensen, Jonathans ni Ohio; en el Heerenveen son duda Meerveld y Willemsen', 'Fuente: FootballPredictions.com'],
 'Barcelona|Real Sociedad': ['El Barcelona es líder con 48 puntos (16 victorias en 17 jornadas) y llega con 11 victorias seguidas en todas las competiciones', 'En el Camp Nou suma 24 de 27 puntos; la última jornada ganó 6-0 en Málaga', 'La Real Sociedad (6.ª) perdió 5 de sus 8 partidos fuera; Oskarsson lleva 8 goles', 'Fuentes: Sports Mole y FootballPredictions.com'],
 'Bayer Leverkusen|Eintracht Frankfurt': ['El Leverkusen es 2.º con 28 puntos, a dos del Dortmund, y ganó sus últimos 5 partidos de liga', 'Tiene el 2.º mejor ataque (32 goles), pero ya recibió 19', 'El Frankfurt (6.º) no gana en sus últimas 5 visitas de liga; Koch y Höjlund están lesionados', 'Fuentes: Sports Mole y FootballPredictions.com'],
 'Elversberg|Hamburger SV': ['El Elversberg (8.º) viene de ganar 4-1 en Paderborn y 5-2 al Stuttgart; ganó 4 de sus 6 partidos en casa', 'Pero ya recibió 27 goles, el registro más alto de los 11 primeros', 'El Hamburgo (14.º) perdió 3-1 con el Schalke y 3 de sus últimas 4 salidas', 'Fuentes: Sports Mole y Sportsgambler'],
 'Excelsior|AZ': ['El Excelsior (8.º, 20 puntos) encadena 3 victorias de liga, la última 2-0 en Zwolle', 'El AZ (5.º, 27 puntos) perdió sus dos últimos partidos: 0-1 con el NEC y 1-2 con el PSV', 'Al AZ le faltan Hornkamp, Oufkir, Resink, Schouten y Smit; Meerdink lleva 7 goles', 'Fuentes: FootballPredictions.com y Sportsgambler'],
 'Fortuna Sittard|Sparta Rotterdam': ['El Sparta (15.º, 13 puntos) recibe 2,5 goles por partido de visita y perdió 3-0 con el NEC', 'El Fortuna Sittard (7.º, 24 puntos) no gana hace 3 jornadas', 'Sittard sin Bayram, Brittijn, Romeny ni Zand (sancionado); Sparta sin Brouwer ni Quintero', 'Fuente: FootballPredictions.com'],
}

# ---- Domingo 20-dic-2026 (rutina diaria, sellado 05:37 ECU): 22 partidos de liga (Premier, LaLiga, Serie A, Bundesliga, Eredivisie y Liga Portugal).
# 16 con Over 1.5 de 80 % o más (redondeado). Sin pronóstico: Feyenoord–Twente, Nacional–Moreirense y Santa Clara–Vitória SC. Aciertos de la portada: sábado 19.
LINK={
 'NEC|ADO Den Haag':('NEC vs ADO Den Haag - guía del partido, análisis de datos y clasificación','Sports Mole','https://www.sportsmole.co.uk/football/eredivisie/nec-vs-ado-den-haag_game_264719.html'),
 'Fiorentina|Bologna':('Fiorentina vs Bologna - pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://sportsmole.co.uk/football/fiorentina/preview/fiorentina-vs-bologna-prediction-team-news-lineups_611461.html'),
 'Rayo Vallecano|Málaga':('Rayo Vallecano vs Málaga: pronósticos y consejos de apuestas — el local debería superar al colista','Squawka','https://www.squawka.com/en/news/previews/rayo-vallecano-vs-malaga-predictions-betting-tips-20-12-26/'),
 'Cambuur|Groningen':('Cambuur vs Groningen - pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://sportsmole.co.uk/football/cambuur/preview/cambuur-vs-groningen-prediction-team-news-lineups_611454.html'),
 'Nottingham Forest|Everton':('Nottingham Forest vs Everton - pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://sportsmole.co.uk/football/nottingham-forest/preview/nottm-forest-vs-everton-prediction-team-news-lineups_611466.html'),
 'Brighton|Ipswich Town':('Brighton vs Ipswich Town: estadísticas y alineaciones','Squawka','https://www.squawka.com/us/news/premier-league/match-preview-brighton-vs-ipswich-town-20-12-26-premier-league/'),
 'Sunderland|Crystal Palace':('Sunderland vs Crystal Palace - pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/sunderland/preview/sunderland-vs-crystal-palace-prediction-team-news-lineups_611492.html'),
 'Venezia|Monza':('Venezia vs Monza: pronóstico, consejos de apuestas, cuotas y alineaciones (20 dic 2026)','FootballPredictions.com','https://footballpredictions.com/footballpredictions/serieapredictions/venezia-vs-monza-prediction-20-12-2026/'),
 'Torino|Cagliari':('Torino vs Cagliari - pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://sportsmole.co.uk/football/torino/preview/torino-vs-cagliari-prediction-team-news-lineups_611477.html'),
 'Freiburg|VfB Stuttgart':('Freiburg vs Stuttgart: pronósticos y consejos de apuestas — Matanović encabezará el ataque','Squawka','https://www.squawka.com/en/news/previews/freiburg-vs-stuttgart-predictions-betting-tips-20-12-26/'),
 'Celta de Vigo|Atlético de Madrid':('Celta de Vigo vs Atlético de Madrid – pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://sportsmole.co.uk/football/atletico-madrid/preview/celta-vigo-vs-atletico-prediction-team-news-lineups_611495.html'),
 'Go Ahead Eagles|Ajax':('Go Ahead Eagles vs Ajax - pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://sportsmole.co.uk/football/go-ahead-eagles/preview/go-ahead-eagles-vs-ajax-prediction-team-news-lineups_611449.html'),
 'Arsenal|Manchester United':('Arsenal vs Manchester United – pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/arsenal/preview/arsenal-vs-man-utd-prediction-team-news-lineups_611440.html'),
 'Union Berlin|Hoffenheim':('Union Berlin vs Hoffenheim – pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://sportsmole.co.uk/football/union-berlin/preview/union-berlin-vs-hoffenheim-prediction-team-news-lineups_611472.html'),
 'Genoa|Udinese':('Genoa vs Udinese – pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/genoa/preview/genoa-vs-udinese-prediction-team-news-lineups_611432.html'),
 'Alavés|Elche':('Alavés vs Elche – pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/elche/preview/alaves-vs-elche-prediction-team-news-lineups_611474.html'),
 'Getafe|Levante':('Getafe vs Levante – pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/levante/preview/getafe-vs-levante-prediction-team-news-lineups_611448.html'),
 'Estrela Amadora|Maritimo':('Estrela Amadora vs Marítimo – pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://www.sportsmole.co.uk/football/estrela-amadora/preview/estrela-amadora-vs-maritimo-prediction-team-news-lineups_611480.html'),
 'Schalke 04|Borussia Monchengladbach':('Schalke 04 vs Mönchengladbach: consejos de apuestas, cuotas y alineaciones (20 dic 2026)','FootballPredictions.com','https://footballpredictions.com/footballpredictions/bundesligapredictions/schalke-04-vs-monchengladbach-prediction-20-12-2026/'),
 'PSV|PEC Zwolle':('PSV vs Zwolle: consejos de apuestas, cuotas y alineaciones (20 dic 2026)','FootballPredictions.com','https://footballpredictions.com/footballpredictions/netherlands-eredivisie-predictions/psv-vs-zwolle-prediction-20-12-2026/'),
 'Atalanta|Napoli':('Atalanta vs Napoli – pronóstico, noticias de los equipos y alineaciones','Sports Mole','https://sportsmole.co.uk/football/atalanta-bc/preview/atalanta-vs-napoli-prediction-team-news-lineups_611483.html'),
 'Deportivo La Coruña|Real Madrid':('Deportivo vs Real Madrid: consejos de apuestas, cuotas y alineaciones (20 dic 2026)','FootballPredictions.com','https://footballpredictions.com/footballpredictions/primeradivisionpredictions/deportivo-vs-real-madrid-prediction-20-12-2026/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Arsenal|Manchester United','Atalanta|Napoli','Deportivo La Coruña|Real Madrid','Celta de Vigo|Atlético de Madrid']
ACIERTOS=[
 ('Barcelona vs Real Sociedad', '3-0', '91 % · sáb 19', 'ESPN', 'https://www.espn.com/soccer/report/_/gameId/401882762'),
 ('Leverkusen vs Eintracht Frankfurt', '4-1', '90 % · sáb 19', 'Football Web Pages', 'https://www.footballwebpages.co.uk/german-bundesliga/20261219'),
 ('Sevilla vs Racing de Santander', '4-0', '84 % · sáb 19', 'Infobae', 'https://www.infobae.com/espana/agencias/2026/12/19/4-0-el-sevilla-se-divierte-y-golea-a-un-racing-irreconocible/'),
 ('Sassuolo vs Parma', '4-1', '82 % · sáb 19', 'ESPN', 'https://www.espn.com/soccer/match/_/gameId/401874973'),
]
LLEGAN={
 'Cambuur|Groningen': ['El Cambuur (12.º, 19 puntos) y el Groningen (9.º, 20) están separados por un punto', 'El Groningen viene de ganar 6-5 al Feyenoord; Van Bergen y Willumsson suman 24 de sus 38 goles', 'El Cambuur pierde a Amofa, Vink y Baouf (sancionado); el Groningen, a Janse, Hernes y Mosselaar', 'Fuentes: Sports Mole y FootballPredictions.com'],
 'Go Ahead Eagles|Ajax': ['El Ajax es 2.º con 35 puntos, a tres del PSV, y suma 17 puntos fuera de casa', 'Arokodare y Brandt llevan 9 goles cada uno; Tengstedt, 9 goles y 3 asistencias en el Go Ahead', 'Al Ajax le faltan Blind, Dolberg, Edvardsen, Mokio y Wijndal', 'Fuentes: Sports Mole y FootballPredictions.com'],
 'Freiburg|VfB Stuttgart': ['El Friburgo es 3.º con 27 puntos (28 goles a favor, 14 en contra)', 'El Stuttgart es 10.º con 17 puntos y ya recibió 23 goles', 'Matanović (8 goles) es duda por una lesión en el pie; el Stuttgart no tiene a Chabot ni a Hendriks', 'Fuentes: Squawka y FootballPredictions.com'],
 'PSV|PEC Zwolle': ['El PSV es líder con 38 puntos y encadena 5 victorias de liga, la última 4-1 al Telstar', 'El PEC Zwolle es 14.º con 17 puntos y pierde a Fichtinger para toda la temporada', 'Al PSV le faltan Mauro Júnior, Mijnans, Nagalo, Ouaissa, Pléa y Schouten', 'Fuentes: FootballPredictions.com y bet365 News'],
}

# ---- Lunes 21-dic-2026 (rutina diaria, sellado 05:36 ECU): 3 partidos de liga (Premier League, LaLiga y Liga Portugal).
# 3 con Over 1.5 de 80 % o más (redondeado). Sin pronóstico: Famalicão–FC Porto (Famalicão con 13 PJ en la base). Aciertos de la portada: domingo 20.
LINK={
 'Rio Ave|Benfica':('Rio Ave vs Benfica: análisis del experto y posibles alineaciones (21 de diciembre de 2026)','RatingBet','https://ratingbet.com/predictions/rio-ave-vs-benfica-prediction-expert-analysis-possible-lineups-december-21-2026/'),
 'Chelsea|Aston Villa':('Chelsea vs Aston Villa: pronóstico y alineaciones (21-12-26)','Squawka','https://www.squawka.com/ca/news/premier-league/match-preview-chelsea-vs-aston-villa-21-12-26-premier-league/'),
 'Athletic Club|Real Betis':('Athletic – Betis: dónde ver y a qué hora (lunes 21 de diciembre)','Sport-Flash','https://www.sport-flash.com/sports/football/es/events/laliga-2026-2027/athletic-club-real-betis'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Chelsea|Aston Villa','Athletic Club|Real Betis','Rio Ave|Benfica']
ACIERTOS=[
 ('Cambuur vs Groningen', '1-2', '93 % · partido del día · dom 20', 'Football Web Pages', 'https://www.footballwebpages.co.uk/dutch-eredivisie/fixtures-results/december'),
 ('Freiburg vs Stuttgart', '2-1', '88 % · dom 20', 't-online', 'https://www.t-online.de/sport/live-ticker/fussball/bundesliga/sdc_fm-59408/freiburg-stuttgart-bundesliga-im-liveticker.html'),
 ('Atalanta vs Napoli', '2-2', '84 % · dom 20', 'AGI', 'https://www.agi.it/sport/news/2026-12-20/atalanta-napoli-gol-40524213/'),
 ('Union Berlin vs Hoffenheim', '1-5', '83 % · dom 20', 'ESPN', 'https://www.espn.com/soccer/match/_/gameId/401884694'),
 ('NEC vs ADO Den Haag', '3-0', '83 % · dom 20', 'Football Web Pages', 'https://www.footballwebpages.co.uk/dutch-eredivisie/fixtures-results/december'),
 ('Brighton vs Ipswich Town', '4-0', '82 % · dom 20', 'Football Web Pages', 'https://www.footballwebpages.co.uk/premier-league/20261219'),
]
LLEGAN={
 'Chelsea|Aston Villa': ['Chelsea es 8.º con 23 puntos (30 goles a favor, 27 en contra); Aston Villa 9.º con 22 (27 a favor, 23 en contra)', 'Chelsea marca 2,4 goles por partido en casa; Villa, 2,3 fuera', 'Villa viene de golear 0-6 al Coventry; Chelsea empató 3-3 en el Etihad', 'Fuente: Squawka'],
 'Rio Ave|Benfica': ['Benfica es 2.º con 37 puntos (12 victorias en 14 jornadas), a 3 del Porto', 'Benfica marca 2,9 goles por partido; Pavlidis lleva 16', 'Rio Ave es 15.º con 12 puntos y recibe 1,9 goles por partido', 'Fuentes: ESPN y RatingBet'],
}

# ---- Martes 22-dic-2026 (rutina diaria, sellado 05:33 ECU): 2 partidos de Liga Portugal (jornada 15).
# 1 con Over 1.5 de 80 % o más (Sporting CP–Estoril). Aciertos de la portada: domingo 21.
LINK={
 'Sporting Braga|Academico Viseu':('Braga vs Académico de Viseu: pronóstico, bajas y alineaciones (jornada 15)','Sports Mole','https://www.sportsmole.co.uk/football/braga/preview/braga-vs-viseu-prediction-team-news-lineups_611573.html'),
 'Sporting CP|Estoril':('Sporting vs Estoril: previa de la jornada 15 en el José Alvalade','Futbol24','https://www.futbol24.com/pt/apostas-palpites/previa/22-12-2026-sporting-gd-estoril-dica/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Sporting CP|Estoril','Sporting Braga|Academico Viseu']
ACIERTOS=[
 ('Chelsea vs Aston Villa', '0-2', '88 % · partido del día · dom 21', 'GidStats', 'https://gidstats.com/football/premier-league/2026-12-21-1557521-chelsea-vs-aston-villa/'),
 ('Rio Ave vs Benfica', '2-5', '85 % · dom 21', 'GidStats', 'https://gidstats.com/es/futbol/liga-portugal/2026-12-21-1575578-rio-ave-benfica/'),
 ('Athletic Club vs Real Betis', '2-1', '80 % · dom 21', 'GidStats', 'https://gidstats.com/es/futbol/la-liga/2026-12-21-1570494-athletic-club-real-betis/'),
]
LLEGAN={
 'Sporting CP|Estoril': ['Sporting es 3.º con 30 puntos (31 goles a favor y 15 en contra en 14 partidos)', 'Estoril es último (18.º) con 6 puntos y perdió sus 6 partidos fuera', 'Sporting viene de ganar 0-4 en Gil Vicente; Estoril, de su primera victoria (2-0 al Santa Clara)', 'Fuentes: Futbol24 y Sportschau'],
 'Sporting Braga|Academico Viseu': ['Braga (7.º) y Académico de Viseu (8.º) empatan a 21 puntos', 'Braga marcó en sus 6 partidos de liga en casa; viene de perder 3-2 en Benfica', 'Viseu lleva 4 partidos de liga sin ganar y pierde a Luis Silva por sanción', 'Fuentes: Sports Mole y SportyTrader'],
}

# ---- Viernes 25-dic-2026, Navidad (rutina diaria, revisado 05:31 ECU): sin partidos de liga hoy en las ligas que sigue el portal -> sin pronósticos. Ayer 24 tampoco hubo. ACIERTOS = última jornada auditada (martes 22).
# Solo Escocia (ligas inferiores), Liga Portugal 2 y Super League de Grecia, fuera del modelo. Aciertos de la portada: martes 22 (2 de 2 en Over 1.5).
LINK={}; PRED=[]; DEST=[]; LLEGAN={}
ACIERTOS=[
 ('Sporting CP vs Estoril', '3-1', '81 % · partido del día · mar 22', 'Golo FM', 'https://golo.fm/destaque/i-liga-sporting-vira-resultado-e-mantem-distancias-para-benfica-e-fc-porto/'),
 ('Sporting Braga vs Academico Viseu', '3-2', '77 % · mar 22', 'Sport.ua', 'https://sport.ua/online/110137-braga-akademiku-de-vizeu-2026-12-22'),
]

# ---- Sábado 26-dic-2026, Boxing Day (rutina diaria, sellado 05:31 ECU): 7 partidos de la Premier League (jornada 17).
# 1 con Over 1.5 de 80 % o más (Tottenham–Bournemouth, partido del día). El viernes 25 no hubo partidos: ACIERTOS = última jornada auditada (martes 22).
LINK={
 'Aston Villa|Leeds United':('Aston Villa vs Leeds United: pronóstico, bajas y alineaciones (jornada 17)','Sports Mole','https://www.sportsmole.co.uk/football/aston-villa/preview/aston-villa-vs-leeds-prediction-team-news-lineups_611728.html'),
 'Everton|Sunderland':('Everton vs Sunderland: pronóstico, bajas y alineaciones del Boxing Day','Sports Mole','https://sportsmole.co.uk/football/everton/relegation-battle/preview/everton-vs-sunderland-prediction-team-news-lineups_611715.html'),
 'Fulham|Brighton':('Fulham vs Brighton: pronóstico, bajas y alineaciones en Craven Cottage','Sports Mole','https://www.sportsmole.co.uk/football/fulham/relegation-battle/preview/fulham-vs-brighton-prediction-team-news-lineups_611716.html'),
 'Ipswich Town|Brentford':('Ipswich Town vs Brentford: pronóstico, bajas y alineaciones en Portman Road','Sports Mole','https://sportsmole.co.uk/football/ipswich-town/preview/ipswich-vs-brentford-prediction-team-news-lineups_611724.html'),
 'Tottenham|Bournemouth':('Tottenham vs Bournemouth: pronóstico, bajas y alineaciones (jornada 17)','Sports Mole','https://sportsmole.co.uk/football/spurs/preview/spurs-vs-bournemouth-prediction-team-news-lineups_611718.html'),
 'Hull City|Liverpool':('Hull City vs Liverpool: la previa de Opta para el Boxing Day','Opta Analyst','https://theanalyst.com/articles/hull-city-liverpool-prediction-premier-league-preview-12-2026'),
 'Newcastle|Manchester City':('Newcastle vs Manchester City: pronóstico, bajas y alineaciones en St. James\' Park','Sports Mole','https://sportsmole.co.uk/football/man-city/preview/newcastle-vs-man-city-prediction-team-news-lineups_611725.html'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Newcastle|Manchester City','Hull City|Liverpool','Aston Villa|Leeds United']
ACIERTOS=[
 ('Sporting CP vs Estoril', '3-1', '81 % · partido del día · mar 22', 'Golo FM', 'https://golo.fm/destaque/i-liga-sporting-vira-resultado-e-mantem-distancias-para-benfica-e-fc-porto/'),
 ('Sporting Braga vs Academico Viseu', '3-2', '77 % · mar 22', 'Sport.ua', 'https://sport.ua/online/110137-braga-akademiku-de-vizeu-2026-12-22'),
]
LLEGAN={
 'Tottenham|Bournemouth': ['Tottenham es 12.º con 20 puntos (17 goles a favor y 17 en contra en 16 partidos) y lleva 4 partidos de liga sin ganar', 'Bournemouth suma 23 puntos (22 a favor y 22 en contra) y ha recibido 15 goles en 7 partidos fuera', 'Evanilson lleva 6 goles y 5 asistencias; a Tottenham le faltan Xavi Simons, Odobert, Mudryk, Adarabioyo y Savio', 'Fuentes: Squawka, Sports Mole y 101 Great Goals'],
}

# ---- Domingo 27-dic-2026 (rutina diaria, sellado 05:32 ECU): 3 partidos de la Premier League (cierre de la jornada 17) y Santa Clara–Estrela (Liga Portugal, J16).
# 3 con Over 1.5 de 80 % o más (Coventry–Chelsea, partido del día; Man United–Forest; Santa Clara–Estrela). ACIERTOS = sábado 26 (Premier, Boxing Day).
LINK={
 'Coventry City|Chelsea':('Coventry vs Chelsea: el regreso de Palmer y João Pedro, y una defensa local que recibe 17 goles en casa','Football365','https://www.football365.com/match-preview/coventry-vs-chelsea-prediction-returning-stars-to-give-visitors-all-three-points'),
 'Santa Clara|Estrela Amadora':('Santa Clara – Estrela da Amadora: previa y pronóstico de la jornada 16 de la Liga Portugal','Sport.ua','https://sport.ua/uk/news/937304-santa-klara-eshtrela-amadora-prognoz-i-anons-na-match-16-go-turu-primeyri'),
 'Manchester United|Nottingham Forest':('Manchester United vs Nottingham Forest: pronóstico, bajas y alineaciones (jornada 17)','Sports Mole','https://www.sportsmole.co.uk/football/man-utd/preview/man-utd-vs-nottm-forest-prediction-team-news-lineups_611802.html'),
 'Crystal Palace|Arsenal':('Crystal Palace vs Arsenal: pronóstico, bajas y alineaciones en Selhurst Park','Sports Mole','https://www.sportsmole.co.uk/football/arsenal/preview/crystal-palace-vs-arsenal-prediction-team-news-lineups_611801.html'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Coventry City|Chelsea','Crystal Palace|Arsenal','Manchester United|Nottingham Forest']
COL.update({'Estrela Amadora':'#1a7f3c'})
ACIERTOS=[
 ('Fulham vs Brighton', '0-4', '76 % · sáb 26', 'Naija News', 'https://www.naijanews.com/2026/12/26/premier-league-boxing-day-results-villa-brighton-spurs-win-aluko-makes-history/'),
 ('Newcastle vs Manchester City', '1-2', '79 % · sáb 26', 'Main Event Times', 'https://maineventtimes.com/football/boxing-day/'),
 ('Everton vs Sunderland', '0-2', '78 % · sáb 26', 'Naija News', 'https://www.naijanews.com/2026/12/26/premier-league-boxing-day-results-villa-brighton-spurs-win-aluko-makes-history/'),
 ('Hull City vs Liverpool', '1-1', '74 % · marcador exacto · sáb 26', 'theScore', 'https://www.thescore.com/epl/event/98428'),
 ('Aston Villa vs Leeds United', '2-0', '72 % · sáb 26', '101 Great Goals', 'https://www.101greatgoals.com/match-reports/aston-villa-leeds-united-report-result-goals-jackson-gruev-own-goal/'),
]
LLEGAN={
 'Coventry City|Chelsea': ['Coventry es 15.º con 16 puntos: 17 goles a favor y 34 en contra; en casa recibió 17 goles en 8 partidos', 'Chelsea es 10.º con 23 puntos y 30 goles a favor; fuera recibió 14 goles en 7 partidos', 'Vuelven Cole Palmer y João Pedro (5 goles en 6 titularidades); Colwill, suspendido', 'Fuentes: Football365 y Squawka'],
}

# ---- Martes 29-dic-2026 (rutina diaria, sellado 05:34 ECU): 3 partidos de la Premier League (jornada 18) y Benfica–Sporting (Liga Portugal, J16).
# 1 con Over 1.5 de 80 % o más (Benfica–Sporting, 79,7 → 80 %, partido del día). La rutina del 28 no corrió y el lunes 28 no hubo pronósticos: ACIERTOS = domingo 27.
LINK={
 'Hull City|Leeds United':('Hull City vs Leeds: pronóstico, bajas y alineaciones (jornada 18)','Sports Mole','https://www.sportsmole.co.uk/football/hull-city/preview/hull-city-vs-leeds-prediction-team-news-lineups_611875.html'),
 'Tottenham|Brighton':('Tottenham vs Brighton: la mejor defensa y el ataque más goleador de la Premier visitan a los Spurs','Sports Mole','https://www.sportsmole.co.uk/football/spurs/preview/spurs-vs-brighton-prediction-team-news-lineups_611902.html'),
 'Everton|Manchester City':('Everton vs Manchester City: pronóstico, bajas y alineaciones (jornada 18)','Sports Mole','https://www.sportsmole.co.uk/football/everton/title-race/preview/everton-vs-man-city-prediction-team-news-lineups_611903.html'),
 'Benfica|Sporting CP':('Benfica – Sporting: ocho triunfos seguidos de las águilas ante el último derbi de 2026','Sports Mole','https://www.sportsmole.co.uk/football/benfica/preview/benfica-vs-sporting-lisbon-prediction-team-news-lineups_611907.html'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Everton|Manchester City','Tottenham|Brighton','Hull City|Leeds United']
ACIERTOS=[
 ('Coventry City vs Chelsea', '1-3', '85 % · partido del día · dom 27', '101 Great Goals', 'https://www.101greatgoals.com/match-reports/coventry-1-3-chelsea-report-result-goals-joao-pedro/'),
 ('Santa Clara vs Estrela Amadora', '4-0', '81 % · dom 27', 'Observador', 'https://observador.pt/2026/12/27/santa-clara-regressa-aos-triunfos-na-i-liga-com-goleada-ao-estrela-da-amadora/'),
 ('Manchester United vs Nottingham Forest', '2-0', '84 % · dom 27', '101 Great Goals', 'https://www.101greatgoals.com/match-reports/manchester-united-2-0-nottingham-forest-report-result-goals/'),
 ('Crystal Palace vs Arsenal', '1-1', '79 % · marcador exacto · dom 27', '101 Great Goals', 'https://www.101greatgoals.com/match-reports/crystal-palace-1-1-arsenal-report-result-goals/'),
]
LLEGAN={
 'Benfica|Sporting CP': ['Benfica es segundo con 40 puntos, el ataque más goleador (46 goles) y 8 victorias seguidas en la Liga; 12 triunfos seguidos en la Luz', 'Sporting es tercero, a 7 puntos: ganó sus 3 últimas jornadas y perdió solo 1 de 7 partidos de liga fuera', 'Pavlidis lleva 18 goles (8 en los últimos 5 partidos); Benfica no deja su arco en cero hace 4 partidos', 'Fuentes: Sports Mole, Observador y Notícias ao Minuto'],
}

# ---- Miércoles 30-dic-2026 (rutina diaria, sellado 05:37 ECU): 7 partidos de la Premier League (jornada 18). Estoril–Alverca (Liga Portugal) sin pronóstico.
# 4 con Over 1.5 de 80 % o más (Crystal Palace–Bournemouth, partido del día; Man United–Sunderland; Coventry–Brentford; Ipswich–Chelsea). ACIERTOS = martes 29.
LINK={
 'Coventry City|Brentford':('Coventry vs Brentford: pronóstico, bajas y alineaciones, primer duelo de ambos en la Premier','Sports Mole','https://www.sportsmole.co.uk/football/coventry-city/relegation-battle/preview/coventry-vs-brentford-prediction-team-news-lineups_611967.html'),
 'Crystal Palace|Bournemouth':('Crystal Palace vs Bournemouth: pronóstico, estadísticas y alineaciones (jornada 18)','Squawka','https://www.squawka.com/us/news/premier-league/match-preview-crystal-palace-vs-bournemouth-30-12-26-premier-league/'),
 'Fulham|Arsenal':('Fulham vs Arsenal: el líder visita a un Fulham que lleva tres derrotas sin marcar','Sports Mole','https://www.sportsmole.co.uk/football/arsenal/preview/fulham-vs-arsenal-prediction-team-news-lineups_611947.html'),
 'Manchester United|Sunderland':('Manchester United vs Sunderland: pronóstico, bajas y alineaciones en Old Trafford','Sports Mole','https://www.sportsmole.co.uk/football/man-utd/relegation-battle/preview/man-utd-vs-sunderland-prediction-team-news-lineups_611977.html'),
 'Newcastle|Nottingham Forest':('Newcastle vs Nottingham Forest: pronóstico, bajas y alineaciones (jornada 18)','Sports Mole','https://sportsmole.co.uk/football/newcastle-united/preview/newcastle-vs-nottm-forest-prediction-team-news-lineups_611954.html'),
 'Aston Villa|Liverpool':('Aston Villa vs Liverpool: 13 partidos invicto ante el cuarto de la tabla','Sports Mole','https://www.sportsmole.co.uk/football/aston-villa/top-four-race/preview/aston-villa-vs-liverpool-prediction-team-news-lineups_611993.html'),
 'Ipswich Town|Chelsea':('Ipswich vs Chelsea: el colista recibe a un Chelsea pendiente de João Pedro','Sports Mole','https://www.sportsmole.co.uk/football/ipswich-town/relegation-battle/preview/ipswich-vs-chelsea-prediction-team-news-lineups_611973.html'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Aston Villa|Liverpool','Fulham|Arsenal','Crystal Palace|Bournemouth','Ipswich Town|Chelsea']
ACIERTOS=[
 ('Benfica vs Sporting CP', '3-1', '80 % · partido del día · mar 29', 'zerozero', 'https://www.zerozero.pt/noticias/2026-12-29-benfica-sporting-cronica/1297329'),
 ('Tottenham vs Brighton', '1-1', '72 % · marcador exacto · mar 29', 'ESPN', 'https://www.espn.com/soccer/report/_/gameId/401879186'),
 ('Hull City vs Leeds United', '0-5', '67 % · mar 29', 'Sky Sports', 'https://www.skysports.com/football/hull-city-vs-leeds-united/report/559619'),
]
LLEGAN={
 'Crystal Palace|Bournemouth': ['Crystal Palace es 19.º con 13 puntos: 23 goles a favor y 39 en contra; en casa recibió 18 en 8 partidos', 'Bournemouth es 12.º con 23 puntos (22 a favor y 23 en contra) y recibió 16 goles en 8 partidos fuera', 'Palace pierde a Mateta (5 goles); Evanilson y Tavernier llevan 6 goles cada uno', 'Fuentes: Squawka, Sportsgambler y The Football Faithful'],
 'Manchester United|Sunderland': ['Man United es 17.º, a 1 punto del descenso, y viene de dos triunfos seguidos en casa (2-0 a Forest)', 'Sunderland perdió sus 4 últimas visitas de liga con 10-1 en contra', 'Bruno Fernandes igualó las 19 asistencias de Henry en 2003; United sin Ugarte, Sesko, Baleba ni Yoro', 'Fuente: Sports Mole'],
 'Coventry City|Brentford': ['Coventry perdió 11 de 17 partidos y recibió 37 goles, la segunda peor defensa', 'Coventry lleva 4 partidos sin ganar (13 goles en contra en ese tramo)', 'Brentford es 7.º; Lewis-Potter lleva 5 goles y Rudoni (Coventry) 4 goles y 3 asistencias', 'Fuentes: Sports Mole y SoccerNews'],
 'Ipswich Town|Chelsea': ['Ipswich es último con 13 puntos y lleva 11 partidos de liga sin ganar; no marcó en 4 de sus últimos 5', 'Chelsea: 33 goles a favor; João Pedro lleva 8 goles en 8 partidos de liga, en duda por la rodilla', 'Chelsea tiene solo 1 arco en cero en sus últimos 8 partidos de liga', 'Fuente: Sports Mole'],
}

# ---- Jueves 31-dic-2026 (rutina diaria, revisado 05:35 ECU): Nochevieja sin partidos de las ligas del portal (solo Saudi Pro League, A-League, Liga de Gales, Taça de Portugal y amistosos de México, fuera del modelo). Sin pronósticos.
# ACIERTOS = miércoles 30 (Premier League, cierre de la jornada 18): 7 de 7 en Over 1.5.
LINK={}
PRED=[]
DEST=[]
ACIERTOS=[
 ('Crystal Palace vs Bournemouth', '0-2', '85 % · partido del día · mié 30', 'myfootballfacts', 'https://www.myfootballfacts.com/match/english-premier-league-2026-2027-crystal-palace-vs-bournemouth-2026-12-30/'),
 ('Manchester United vs Sunderland', '2-0', '83 % · mié 30', 'myfootballfacts', 'https://www.myfootballfacts.com/match/english-premier-league-2026-2027-man-utd-vs-sunderland-2026-12-30/'),
 ('Coventry City vs Brentford', '1-3', '81 % · mié 30', 'myfootballfacts', 'https://www.myfootballfacts.com/match/english-premier-league-2026-2027-coventry-city-vs-brentford-2026-12-30/'),
 ('Ipswich Town vs Chelsea', '0-4', '80 % · mié 30', 'myfootballfacts', 'https://www.myfootballfacts.com/match/english-premier-league-2026-2027-ipswich-town-vs-chelsea-2026-12-30/'),
 ('Aston Villa vs Liverpool', '2-5', '76 % · mié 30', '3news', 'https://3news.com/sports/football/premier-league-results-30-december-2026'),
 ('Newcastle vs Nottingham Forest', '2-2', '77 % · mié 30', 'myfootballfacts', 'https://www.myfootballfacts.com/match/english-premier-league-2026-2027-newcastle-vs-nottingham-forest-2026-12-30/'),
 ('Fulham vs Arsenal', '1-2', '73 % · mié 30', 'myfootballfacts', 'https://www.myfootballfacts.com/match/english-premier-league-2026-2027-fulham-vs-arsenal-2026-12-30/'),
]
LLEGAN={}

# ---- Viernes 1-ene-2027 (rutina diaria, sellado 05:27 ECU): Año Nuevo, solo juega la Premier League (J19: Leeds United–Everton, 15:00 ECU).
# Over 1.5 73 % (GOLES OPTIMISTAS): no hay partidos de 80 % o más. Ayer (jueves 31) no jugó ninguna liga del portal: ACIERTOS = miércoles 30 (última jornada auditada, 7 de 7).
LINK={
 'Leeds United|Everton':('Leeds busca su quinto triunfo seguido en casa ante un Everton que no gana desde noviembre','AfricaSoccer','https://africasoccer.com/leeds-united-seek-fifth-straight-home-league-win-against-struggling-everton/'),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Leeds United|Everton']
LLEGAN={
 'Leeds United|Everton': ['Leeds es 5.º con 30 puntos (27 goles a favor y 14 en contra) y sigue invicto en Elland Road: solo 4 goles recibidos en 8 partidos en casa', 'Everton es 14.º con 19 puntos (18 a favor y 25 en contra), ganó 1 de sus 9 visitas y lleva 8 partidos de liga sin ganar', 'Calvert-Lewin lleva 11 goles en la Premier; Leeds viene de golear 0-5 en Hull; Everton recupera a Grealish', 'Fuentes: Sports Mole, AfricaSoccer y Fútbol Total'],
}

# ---- Sábado 2-ene-2027 (rutina diaria, sellado 05:33 ECU): 22 partidos — Premier League J19 (7), LaLiga J18 (4), Serie A J17 (5), Ligue 1 J15 (5) y Liga Portugal (Sporting CP–Santa Clara).
# 10 con Over 1.5 de 80 % o más; partido del día Roma–Frosinone (87,5 → 88 %). ACIERTOS = viernes 1 (Leeds 3-1 Everton, partido del día).
_SM='https://www.sportsmole.co.uk/football/'
LINK={
 'Cagliari|Genoa':("Osmajic, de 9 titular en el Genoa de De Rossi; el Cagliari con 4-4-2 y duda de Ostigard","TuttoMercatoWeb","https://www.tuttomercatoweb.com/probabili-formazioni/cagliari-genoa-probabili-formazioni-osmajic-centravanti-titolare-de-rossi-2308623"),
 'Brighton|Manchester United':("Brighton, tercero e invicto en seis jornadas, recibe a un United que busca su tercer triunfo seguido","Sports Mole",_SM+"man-utd/preview/brighton-vs-man-utd-prediction-team-news-lineups_612221.html"),
 'Rayo Vallecano|Atlético de Madrid':("El Atlético, tercero, abre 2027 en Vallecas con Julián Álvarez de vuelta","Sports Mole","https://sportsmole.co.uk/football/atletico-madrid/preview/rayo-vallecano-vs-atletico-prediction-team-news-lineups_612211.html"),
 'Torino|Venezia':("El Torino recibe a un Venezia penúltimo que suma solo 1 punto fuera de casa","Sports Mole",_SM+"torino/preview/torino-vs-venezia-prediction-team-news-lineups_612190.html"),
 'Fiorentina|Lazio':("La líder Lazio, 17 partidos invicta, visita a una Fiorentina que no ha dejado el arco en cero","Sports Mole","https://sportsmole.co.uk/football/fiorentina/preview/fiorentina-vs-lazio-prediction-team-news-lineups_612159.html"),
 'Arsenal|Ipswich Town':("El líder Arsenal, 13 partidos invicto, recibe al colista Ipswich, que suma 12 sin ganar","Sports Mole",_SM+"arsenal/preview/arsenal-vs-ipswich-prediction-team-news-lineups_612161.html"),
 'Brentford|Crystal Palace':("Brentford, sexto, ante un Palace en zona de descenso y sin Mateta","Sports Mole",_SM+"brentford/preview/brentford-vs-crystal-palace-prediction-team-news-lineups_612172.html"),
 'Liverpool|Coventry City':("Liverpool, con bajas, parte como favorito ante un Coventry que perdió 4 de sus últimos 5","ToffeeWeb","https://www.toffeeweb.com/liverpool-v-coventry-city-betting-tips-premier-league-02-01-2027/"),
 'Nottingham Forest|Fulham':("Forest, sin Chris Wood, recibe a un Fulham que perdió 4 de sus últimos 5","ToffeeWeb","https://www.toffeeweb.com/nottingham-forest-v-fulham-betting-tips-premier-league-02-01-2027/"),
 'Sunderland|Hull City':("Sunderland, sin Brobbey ni Alderete, ante un Hull con dos sancionados","ToffeeWeb","https://www.toffeeweb.com/sunderland-v-hull-city-betting-tips-premier-league-02-01-2027/"),
 'Levante|Valencia':("Derbi valenciano de urgencia: el Levante, 18.º y sin ganar desde octubre, recibe al Valencia","Sports Mole",_SM+"valencia/preview/levante-vs-valencia-prediction-team-news-lineups_612216.html"),
 'Brest|Marseille':("El sólido Brest recibe a un Marsella segundo y goleador fuera de casa","Sports Mole",_SM+"brest/preview/brest-vs-marseille-prediction-team-news-lineups_612137.html"),
 'Roma|Frosinone':("La Roma, sin Gasperini en el banquillo y con tres derrotas seguidas, recibe a la sorpresa Frosinone","Sports Mole",_SM+"roma/preview/roma-vs-frosinone-prediction-team-news-lineups_612120.html"),
 'Bournemouth|Aston Villa':("Villa busca reaccionar tras el 2-5 ante Liverpool y sin Mings, en casa de un Bournemouth que volvió a ganar","Sports Mole","https://sportsmole.co.uk/football/bournemouth/preview/bournemouth-vs-aston-villa-prediction-team-news-lineups_612193.html"),
 'Real Sociedad|Osasuna':("Una Real irregular recibe a un Osasuna sin Boyomo ni Moncayola y con tres derrotas seguidas","Sports Mole",_SM+"real-sociedad/preview/real-sociedad-vs-osasuna-prediction-team-news-lineups_612219.html"),
 'Monza|AC Milan':("El Milan arranca 2027 en Monza sin Loftus-Cheek y con Rabiot entre algodones","TuttoMercatoWeb","https://www.tuttomercatoweb.com/probabili-formazioni/monza-milan-probabili-formazioni-rabiot-verra-rischiato-corsa-sostituirlo-2308644"),
 'Espanyol|Barcelona':("El líder Barça, 12 triunfos seguidos, visita a un Espanyol invicto en 7 jornadas","Sports Mole",_SM+"barcelona/barcelona-derby/preview/espanyol-vs-barcelona-prediction-team-news-lineups_612204.html"),
 'Monaco|Nice':("Derbi de la Costa Azul: Mónaco, invicto en casa, recibe a un Niza a tres puntos","Sports Mole",_SM+"as-monaco/preview/monaco-vs-nice-prediction-team-news-lineups_612134.html"),
 'Troyes|Rennes':("Troyes, cerca del descenso, recibe al Rennes más goleador de la liga y con 4 triunfos seguidos","Sports Mole",_SM+"troyes/preview/troyes-vs-rennes-prediction-team-news-lineups_612133.html"),
 'Toulouse|Angers':("Toulouse, favorito ante un Angers que perdió sus últimas 4 salidas y estrena técnico","The Stats Zone","https://www.thestatszone.com/toulouse-vs-angers-preview-team-news-prediction-258096"),
 'Lorient|Auxerre':("El Lorient de la mejor defensa recibe a un Auxerre sin ganar en 7 jornadas","Sports Mole",_SM+"lorient/preview/lorient-vs-auxerre-prediction-team-news-lineups_612138.html"),
 'Sporting CP|Santa Clara':("Sporting, tercero y tras caer 3-1 ante Benfica, recibe a un Santa Clara con dos sancionados","ToffeeWeb","https://www.toffeeweb.com/sporting-cp-v-santa-clara-betting-tips-liga-portugal-02-01-2027/"),
}
PRED=[f"{p['local']}|{p['visita']}" for p in sorted(_P,key=lambda p:-p['over15']) if not p.get('sin') and round(p['over15'],1)>=79.5]
DEST=['Espanyol|Barcelona','Fiorentina|Lazio','Brighton|Manchester United','Rayo Vallecano|Atlético de Madrid']
ACIERTOS=[
 ('Leeds United vs Everton', '3-1', '73 % · partido del día · vie 1', 'Sports Mole', 'https://www.sportsmole.co.uk/football/premier-league/leeds-united-vs-everton_game_264938.html'),
]
LLEGAN={
 'Roma|Frosinone': ['Roma es 4.ª con 33 puntos (41 goles a favor y 17 en contra) y ganó los 6 duelos de Serie A ante el Frosinone', 'Frosinone, 7.º con 27 puntos, marcó 37 goles (16 en los primeros 30 minutos) y tuvo Over 2.5 en sus últimos 5 partidos', 'Roma llega con 3 derrotas seguidas y sin Gasperini en el banquillo (sancionado); Malen, goleador de la liga', 'Fuentes: Sports Mole y Goal Italia'],
 'Troyes|Rennes': ['Rennes es 6.º con 23 puntos y el ataque más goleador de la Ligue 1 (32 goles), con 4 victorias seguidas', 'Troyes es 14.º con 14 puntos (13 a favor y 24 en contra) y tiene el 3.er peor registro como local', 'Lepaul lleva 12 goles en la temporada', 'Fuentes: Sports Mole y footballpredictions.com'],
 'Fiorentina|Lazio': ['Lazio lidera la Serie A con 5 puntos de ventaja y 17 partidos invicta; ganó 6-2 en Frosinone', 'Fiorentina tiene 12 puntos en 16 jornadas, 34 goles en contra y ningún arco en cero en la temporada', 'Zaccagni busca marcar en su cuarto partido de liga seguido', 'Fuente: Sports Mole'],
}
