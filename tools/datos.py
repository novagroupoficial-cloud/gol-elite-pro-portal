# Tablas casa/fuera — sábado 2-ene-2027 (bloque SAB02: Leeds 3-1 Everton del vie 1-ene) · antes: martes 22-dic-2026 (bloque MAR22: dom 21-dic) · lunes 14-dic-2026 (bloque LUN14 al final) · antes: domingo 13-dic-2026 (bloque DOM13) · antes: sábado 12-dic-2026 (bloque SAB12) · antes: miércoles 9-dic-2026 (bloque MIE09) · antes: martes 8-dic-2026 (bloque MAR08) · antes: lunes 7-dic-2026 (bloque LUN07) · antes: domingo 6-dic-2026 (bloque DOM06) · antes: sábado 5-dic-2026 (bloque SAB05) · antes: martes 1-dic-2026 (bloque LUN30) · antes: lunes 30-nov-2026 (bloque DOM29) · antes: domingo 29-nov-2026 (bloque SAB28) · antes: sábado 28-nov-2026 (bloques VIE27 y POR completa al final) · antes: lunes 23-nov-2026 (bloque DOM23 al final: dom 22-nov) · antes: domingo 22-nov-2026 (bloque DOM22 al final: vie 20 y sáb 21-nov) · antes: miércoles 18-nov-2026 (BRA ValorFinal tras 34ª + PER fecha 17 parcial; bloque MIE18 al final) · antes: lunes 2-nov-2026 (bloque DOM01 con el domingo 1-nov) · antes: miércoles 21-oct-2026 (bloque MAR20 con el martes 20 y Cincinnati-Columbus) · antes: martes 20-oct-2026 (bloque LUN19 con el lunes 19 y Monterrey-Pachuca) · antes: lunes 19-oct-2026 (antes de los partidos del día, incluye todo hasta el domingo 18-oct; bloque DOM18 al final): equipo: (PJ, GF, GC)
# Datos manuales (el Dashboard Gol 4.0 aún no expone /api/dia). Fuente de cada liga en su comentario.
L={}
# BRA: base tools/datos.py (valorfinal tabelas-por-recorte, tras 30ª rodada + Mirassol 2-0 Internacional 16/10) + 4 partidos del sábado 17/10 (31ª rodada): Botafogo 1-0 Chapecoense, Atletico MG 1-0 Coritiba, Athletico-PR 0-2 Palmeiras, São Paulo 1-0 Vasco da Gama. Fuentes: https://ptd.verdao.net/brasileirao-2026-resultados-de-sabado-pela-31a-rodada-classificacao-atualizada/ · https://www.supervasco.com/noticias/tabela-atualizada-da-serie-a-apos-os-jogos-deste-sabado-18-da-rodada-31-457982.html · https://365scores.com/pt-br/news/magazine/sao-paulo-vence-vasco-sobe-tabela-brasileirao · calendario https://valorfinal.com.br/brasileirao/2026/rodada-31 . Cotejada equipo por equipo (40/40 filas idénticas) con https://valorfinal.com.br/brasileirao/tabelas-por-recorte (lectura 18/10/2026 06:30). Corte: sábado 17/10/2026 incluido (pendientes 31ª: 4 de hoy + Corinthians–Vitória lun 19/10). 304 partidos · control: PJ 304=304, GF casa 465 = GC fuera 465, GC casa 342 = GF fuera 342
L['BRA']=dict(casa={'Flamengo':(15, 29, 10),'Palmeiras':(15, 28, 10),'Fluminense':(15, 28, 14),'Athletico-PR':(16, 27, 15),'Atletico MG':(16, 27, 17),'Vitória':(15, 22, 12),'São Paulo':(16, 25, 13),'Cruzeiro':(15, 26, 16),'Bahia':(15, 23, 14),'Grêmio':(15, 23, 17),'Mirassol':(16, 23, 21),'Bragantino':(15, 24, 17),'Vasco da Gama':(15, 21, 18),'Santos':(15, 22, 20),'Botafogo':(16, 26, 22),'Coritiba':(15, 20, 20),'Corinthians':(15, 15, 16),'Internacional':(15, 18, 17),'Remo':(15, 19, 20),'Chapecoense':(14, 19, 33)},
 fuera={'Flamengo':(15, 29, 15),'Palmeiras':(16, 26, 12),'Bahia':(15, 21, 22),'Athletico-PR':(15, 22, 22),'Cruzeiro':(15, 20, 28),'Santos':(15, 24, 25),'Coritiba':(16, 18, 29),'Bragantino':(15, 14, 18),'Atletico MG':(15, 15, 18),'Botafogo':(15, 18, 26),'Fluminense':(15, 20, 23),'Internacional':(16, 15, 23),'Corinthians':(15, 16, 22),'Vasco da Gama':(15, 15, 25),'Mirassol':(15, 13, 23),'Remo':(15, 14, 28),'São Paulo':(15, 11, 22),'Chapecoense':(16, 11, 29),'Grêmio':(15, 9, 23),'Vitória':(15, 11, 32)})
# ARG: base tools/datos.py (fechas 1-12 + Huracán 1-2 Gimnasia LP, jue 15/10 = 1er partido de la fecha 13; 181 partidos) + 7 partidos de la fecha 13 (los medios la llaman 'Fecha 13'): vie 16/10 Defensa y Justicia 0-1 Instituto, Boca 2-1 Talleres; sáb 17/10 Banfield 0-1 Argentinos, Platense 0-1 Lanús, Ind. Rivadavia 2-2 Tigre, Atl. Tucumán 2-3 Rosario Central, Vélez 1-0 Gimnasia Mendoza. Fuentes: https://unitel.bo/noticias/agencias/resultados-de-la-decimotercera-fecha-del-torneo-clausura-argentino-y-posiciones-AE24207502 (AFP) · https://www.noticiasdebariloche.com.ar/resultados-posiciones-y-como-sigue-la-fecha-13-del-torneo-clausura-central-gano-y-es-puntero-de-la-b-con-argentinos/ · https://442.perfil.com/noticias/futbol/boca-vs-talleres-por-el-torneo-clausura-2026.phtml · https://elgrafico.com.ar/articulo/1038/103382/la-cima-de-la-zona-a-en-juego-defensa-y-justicia-e-instituto-se-miden-en-varela . Corte: sábado 17/10/2026 incluido (pendientes fecha 13: 4 de hoy + 3 del lun 19/10). 188 partidos · control: PJ 188=188, GF casa 235 = GC fuera 235, GC casa 191 = GF fuera 191
L['ARG']=dict(casa={'Sarmiento':(6, 10, 6),'Belgrano':(6, 8, 6),'Defensa y Justicia':(7, 11, 4),'Gimnasia Mendoza':(6, 9, 3),'Racing Club':(7, 8, 11),'Velez Sarsfield':(7, 10, 5),'Huracan':(7, 6, 4),'Platense':(7, 5, 11),'Estudiantes Rio Cuarto':(6, 2, 5),'Newells Old Boys':(6, 8, 4),'River Plate':(7, 9, 7),'Lanus':(7, 8, 6),'Atletico Tucuman':(7, 6, 10),'Estudiantes LP':(6, 12, 3),'Deportivo Riestra':(6, 7, 6),'San Lorenzo':(6, 4, 4),'Banfield':(6, 7, 10),'Rosario Central':(6, 10, 4),'Argentinos Juniors':(5, 10, 4),'Barracas Central':(6, 4, 4),'Gimnasia LP':(6, 10, 7),'Instituto Cordoba':(6, 11, 5),'Talleres Cordoba':(7, 5, 10),'Independiente Rivadavia':(6, 14, 9),'Central Cordoba SdE':(6, 5, 8),'Independiente':(6, 3, 9),'Boca Juniors':(6, 11, 3),'Tigre':(6, 4, 4),'Union Santa Fe':(6, 11, 10),'Aldosivi':(6, 7, 9)},
 fuera={'Argentinos Juniors':(8, 7, 7),'Rosario Central':(7, 10, 7),'Aldosivi':(6, 6, 11),'Central Cordoba SdE':(6, 5, 8),'Gimnasia LP':(7, 9, 11),'Instituto Cordoba':(7, 9, 5),'Banfield':(7, 7, 9),'Union Santa Fe':(6, 6, 11),'Tigre':(7, 9, 11),'Talleres Cordoba':(6, 7, 10),'Barracas Central':(6, 6, 5),'San Lorenzo':(6, 1, 7),'Independiente Rivadavia':(7, 3, 12),'Independiente':(6, 8, 3),'Boca Juniors':(7, 10, 11),'Gimnasia Mendoza':(7, 6, 10),'Sarmiento':(6, 11, 12),'Racing Club':(5, 5, 8),'Estudiantes Rio Cuarto':(6, 4, 11),'Deportivo Riestra':(6, 2, 6),'River Plate':(5, 6, 6),'Platense':(6, 7, 8),'Velez Sarsfield':(6, 8, 8),'Huracan':(6, 6, 8),'Atletico Tucuman':(6, 6, 3),'Newells Old Boys':(6, 3, 5),'Estudiantes LP':(6, 3, 10),'Belgrano':(6, 6, 1),'Lanus':(6, 8, 3),'Defensa y Justicia':(6, 7, 8)})
# ENG: datos.py (J1-J6 hasta 12-oct-2026, 60 PJ) + 5 partidos de la J7 del sáb 17-oct (Everton 0-2 Chelsea, Brentford 1-2 Liverpool, Fulham 1-0 Hull City, Manchester City 3-2 Ipswich Town, Newcastle United 0-1 Aston Villa) según https://www.sportsmole.co.uk/football/premier-league/2026-27/ (resultados + Home/Away Table 2026-27, que coincide equipo por equipo con la suma) y futboltotal.futbol (data/2026-10-17/resultados-en-vivo.json); Tottenham–Coventry de la J7 es el lun 19-oct (https://www.footballwebpages.co.uk/premier-league/20261019, tabla actualizada sáb 17-oct 19:25 con 65 PJ) · corte: sáb 17-oct-2026 · 65 partidos · control: PJ 65=65, GF casa 102 = GC fuera 102, GC casa 87 = GF fuera 87
L['ENG']=dict(casa={'Coventry City':(3, 4, 7),'Liverpool':(3, 2, 5),'Crystal Palace':(3, 6, 8),'Hull City':(3, 4, 2),'Manchester United':(3, 6, 4),'Aston Villa':(3, 3, 5),'Chelsea':(3, 11, 6),'Ipswich Town':(3, 4, 4),'Sunderland':(3, 1, 4),'Arsenal':(3, 7, 2),'Fulham':(4, 6, 7),'AFC Bournemouth':(3, 3, 4),'Leeds United':(3, 5, 2),'Manchester City':(4, 11, 6),'Nottingham Forest':(3, 0, 2),'Brighton & Hove Albion':(3, 8, 1),'Everton':(4, 5, 4),'Newcastle United':(4, 6, 6),'Tottenham Hotspur':(3, 2, 5),'Brentford':(4, 8, 3)},
 fuera={'Newcastle United':(3, 4, 8),'Manchester City':(3, 8, 1),'Nottingham Forest':(3, 5, 6),'Everton':(3, 3, 3),'Tottenham Hotspur':(3, 1, 4),'Brentford':(3, 5, 5),'AFC Bournemouth':(3, 4, 9),'Fulham':(3, 1, 3),'Brighton & Hove Albion':(3, 10, 4),'Leeds United':(3, 3, 3),'Manchester United':(3, 3, 5),'Liverpool':(4, 7, 3),'Crystal Palace':(3, 3, 4),'Sunderland':(3, 5, 8),'Coventry City':(3, 1, 4),'Arsenal':(3, 3, 3),'Ipswich Town':(4, 7, 11),'Hull City':(4, 4, 5),'Aston Villa':(4, 4, 6),'Chelsea':(4, 6, 7)})
# GER: datos.py (46 PJ hasta vie 16-oct) + 6 partidos del sáb 17-oct, J6 (Bayern Munich 6-1 RB Leipzig, Union Berlin 0-0 Borussia Dortmund, Hamburger SV 1-0 VfB Stuttgart, Werder Bremen 2-2 SC Paderborn, Schalke 04 0-1 Mainz 05, Elversberg 4-3 Augsburg) según https://www.sportsmole.co.uk/football/bundesliga/2026-27/ (resultados + Home/Away Table 2026-27, que coincide equipo por equipo con la suma) y futboltotal.futbol (data/2026-10-17/resultados-en-vivo.json); restan de la J6 solo los 2 del dom 18-oct · corte: sáb 17-oct-2026 · 52 partidos · control: PJ 52=52, GF casa 120 = GC fuera 120, GC casa 73 = GF fuera 73
L['GER']=dict(casa={'Augsburg':(3, 7, 4),'Bayern Munich':(3, 18, 2),'Bayer Leverkusen':(2, 6, 0),'Borussia Dortmund':(3, 7, 2),'Borussia Monchengladbach':(2, 6, 8),'Eintracht Frankfurt':(3, 4, 6),'Elversberg':(3, 8, 7),'1. FC Koln':(3, 6, 4),'SC Freiburg':(3, 11, 2),'Hamburger SV':(3, 3, 6),'Hoffenheim':(3, 6, 7),'Mainz 05':(3, 4, 7),'RB Leipzig':(3, 14, 0),'SC Paderborn':(3, 3, 4),'Schalke 04':(3, 0, 1),'VfB Stuttgart':(2, 4, 2),'Union Berlin':(4, 5, 6),'Werder Bremen':(3, 8, 5)},
 fuera={'Augsburg':(3, 9, 8),'Bayern Munich':(3, 4, 3),'Bayer Leverkusen':(3, 8, 8),'Borussia Dortmund':(3, 4, 2),'Borussia Monchengladbach':(3, 1, 10),'Eintracht Frankfurt':(3, 6, 10),'Elversberg':(3, 4, 4),'1. FC Koln':(3, 2, 7),'SC Freiburg':(2, 3, 2),'Hamburger SV':(3, 3, 9),'Hoffenheim':(2, 3, 6),'Mainz 05':(3, 10, 3),'RB Leipzig':(3, 2, 11),'SC Paderborn':(3, 2, 5),'Schalke 04':(3, 4, 6),'VfB Stuttgart':(4, 4, 8),'Union Berlin':(2, 0, 11),'Werder Bremen':(3, 4, 7)})
# ESP: base tools/datos.py (79 partidos, J1-J8 + Deportivo 1-1 Levante 16-oct) + 4 partidos del sáb 17-oct (J9) verificados en https://www.footballwebpages.co.uk/spanish-la-liga/fixtures-results/october (temporada 2026-2027): Espanyol 0-1 Atletico Madrid, Real Betis 2-5 Barcelona (también https://futboltotal.futbol/partido/real-betis-vs-barcelona-laliga-1570413), Valencia 0-0 Athletic Club, Villarreal 0-0 Elche (también https://futboltotal.futbol/partido/villarreal-vs-elche-la-liga-2026-10-17 y https://www.footballwebpages.co.uk/match/2026-2027/spanish-la-liga/villarreal/elche/593533). Corte: sáb 17-oct-2026 final; no hay más partidos entre el corte y hoy (Getafe-Rayo es lun 19-oct) = 83 partidos · control: PJ 83=83, GF casa 140 = GC fuera 140, GC casa 111 = GF fuera 111
L['ESP']=dict(casa={'Alaves':(5, 10, 5),'Sevilla':(4, 5, 7),'Racing Santander':(4, 9, 7),'Espanyol':(5, 6, 7),'Deportivo La Coruna':(5, 6, 5),'Atletico Madrid':(4, 10, 3),'Valencia':(5, 2, 9),'Real Madrid':(4, 13, 2),'Celta Vigo':(4, 7, 5),'Barcelona':(4, 17, 4),'Rayo Vallecano':(3, 6, 4),'Real Betis':(5, 10, 7),'Athletic Club':(4, 5, 4),'Getafe':(4, 4, 2),'Elche':(4, 4, 11),'Osasuna':(4, 2, 3),'Malaga':(4, 3, 5),'Levante':(3, 10, 9),'Real Sociedad':(4, 5, 6),'Villarreal':(4, 6, 6)},
 fuera={'Getafe':(4, 0, 8),'Rayo Vallecano':(4, 5, 12),'Villarreal':(5, 7, 7),'Levante':(5, 2, 7),'Elche':(5, 7, 6),'Malaga':(4, 1, 8),'Real Betis':(4, 6, 7),'Real Sociedad':(4, 7, 9),'Osasuna':(4, 6, 15),'Athletic Club':(3, 2, 2),'Alaves':(3, 2, 3),'Sevilla':(4, 8, 5),'Celta Vigo':(4, 1, 1),'Real Madrid':(4, 6, 6),'Racing Santander':(4, 4, 16),'Barcelona':(5, 22, 5),'Deportivo La Coruna':(4, 7, 7),'Espanyol':(4, 5, 5),'Atletico Madrid':(5, 9, 5),'Valencia':(4, 4, 6)})
# ITA: base tools/datos.py (61 partidos, J1-J6 + Frosinone 4-2 Sassuolo 16-oct, de https://www.soccerstats.com/homeaway.asp?league=italy) + 3 partidos del sáb 17-oct (J7, temporada 2026/27): Venezia 1-0 Napoli (https://futboltotal.futbol/partido/venezia-vs-napoli-serie-a-1550156), Bologna 1-3 Inter (https://futboltotal.futbol/partido/bologna-vs-inter-serie-a-1550149), Roma 2-0 Genoa (https://futboltotal.futbol/partido/as-roma-vs-genoa-serie-a-1550148 y https://www.sportytrader.com/en/results-live/roma-genoa-8522160/); cotejados con la jornada 7 en https://www.fantacalcio.it/serie-a/calendario/7/2026-27/monza-cagliari/18020. Corte: sáb 17-oct-2026 final (excluye Udinese-Lecce en juego hoy; Monza-Cagliari y Parma-Torino son lun 19-oct) = 64 partidos · control: PJ 64=64, GF casa 101 = GC fuera 101, GC casa 84 = GF fuera 84
L['ITA']=dict(casa={'Inter':(4, 15, 6),'Frosinone':(4, 9, 5),'Atalanta':(4, 7, 4),'Roma':(4, 10, 3),'Juventus':(3, 5, 1),'Lazio':(3, 6, 3),'Sassuolo':(3, 6, 4),'AC Milan':(2, 5, 0),'Napoli':(3, 5, 2),'Como':(2, 2, 1),'Parma':(3, 3, 3),'Cagliari':(3, 2, 2),'Genoa':(4, 4, 8),'Monza':(2, 4, 4),'Torino':(3, 3, 5),'Lecce':(3, 4, 8),'Bologna':(4, 4, 7),'Udinese':(3, 2, 4),'Fiorentina':(3, 2, 6),'Venezia':(4, 3, 8)},
 fuera={'Lazio':(3, 5, 1),'Cagliari':(3, 4, 1),'Roma':(3, 6, 0),'Como':(4, 7, 5),'AC Milan':(4, 6, 5),'Napoli':(4, 5, 5),'Inter':(3, 6, 3),'Frosinone':(3, 4, 4),'Juventus':(3, 4, 4),'Torino':(3, 4, 4),'Bologna':(3, 2, 3),'Udinese':(3, 7, 9),'Lecce':(3, 2, 4),'Fiorentina':(3, 5, 8),'Sassuolo':(4, 6, 10),'Monza':(4, 5, 11),'Genoa':(3, 1, 5),'Atalanta':(2, 1, 4),'Venezia':(3, 3, 8),'Parma':(3, 1, 7)})
# FRA: base tools/datos.py (soccerstats homeaway.asp?league=france, 2026/27, J1-J6 + Le Mans-Toulouse vie 16-oct = 55 partidos) + 3 partidos sab 17-oct (J7) sumados a mano: Strasbourg 1-3 Paris Saint-Germain (https://futboltotal.futbol/partido/strasbourg-vs-paris-saint-germain-ligue-1-2026-10-17), Troyes 1-3 Lens (https://futboltotal.futbol/partido/estac-troyes-vs-lens-ligue-1-2026-10-17 ; https://news.footeo.com/2026/10/17/troyes-lens-1-3-victoire-convaincante-mais-trois-blesses-pour-lens-avant-la-ligue-des-champions-15023), Lille 1-1 Brest (https://futboltotal.futbol/partido/lille-vs-stade-brestois-29-ligue-1-2026-10-17 ; https://www.flashscore.fr/actualites/lille-arrache-le-nul-a-domicile-contre-brest-et-continue-de-stagner/v1tFxrZQ/); solo 3 partidos L1 el sab 17-oct (https://www.sport-flash.com/sports/football/it/calendar/2026-10-17/ligue-1-2026-2027). Corte: sab 17-oct-2026 fin de jornada (antes de Angers-Marseille dom 18-oct 08:00 ECU) = 58 partidos · control: PJ 58=58, GF casa 93 = GC fuera 93, GC casa 77 = GF fuera 77
L['FRA']=dict(casa={'Rennes':(4, 10, 5),'Nice':(4, 5, 3),'Lyon':(3, 8, 2),'Paris FC':(3, 5, 1),'Monaco':(3, 6, 3),'Lille':(4, 6, 3),'Lens':(3, 7, 4),'Auxerre':(3, 4, 4),'Le Mans':(4, 6, 8),'Brest':(3, 7, 4),'Strasbourg':(3, 4, 5),'Lorient':(3, 4, 4),'Marseille':(3, 7, 5),'Paris Saint-Germain':(2, 4, 3),'Angers':(3, 3, 4),'Toulouse':(3, 3, 5),'Le Havre':(3, 1, 3),'Troyes':(4, 3, 11)},
 fuera={'Paris Saint-Germain':(5, 10, 6),'Monaco':(3, 4, 2),'Toulouse':(4, 9, 6),'Lille':(3, 4, 2),'Lyon':(3, 3, 2),'Brest':(4, 6, 6),'Paris FC':(3, 3, 3),'Lorient':(3, 2, 2),'Angers':(3, 4, 6),'Marseille':(3, 2, 3),'Strasbourg':(4, 8, 10),'Rennes':(2, 2, 5),'Troyes':(3, 2, 5),'Lens':(4, 7, 7),'Le Havre':(3, 3, 5),'Le Mans':(3, 4, 7),'Nice':(2, 0, 4),'Auxerre':(3, 4, 12)})
# MEX: base L['MEX'] de tools/datos.py (https://www.soccerstats.com/homeaway.asp?league=mexico, hasta J11 + 3 partidos del vie 16-oct: Necaxa-Atlas, Xolos-Puebla, Atlante-Pumas; 100 partidos) + 5 partidos del sáb 17-oct (J12): Santos 5-0 Querétaro (https://amexi.com.mx/deportes/santos-laguna-golea-5-0-queretaro-apertura-2026/), Chivas 1-1 Tigres (https://www.vavel.com/en-us/soccer/2026/10/17/1275489-chivas-vs-tigres-live-updates-liga-mx.html), León 3-5 América (https://www.foxsports.com.mx/2026/10/17/leon-3-5-america-resumen-del-partido-y-goles-del-partido-de-la-jornada-12-apertura-2026-liga-mx/), Toluca 1-1 San Luis (https://vavel.com/mx/futbol-mexicano/2026/10/17/1275492-toluca-vs-san-luis-en-vivo-y-en-directo-liga-mx.html), Cruz Azul 5-0 Juárez (https://futboltotal.futbol/partido/cruz-azul-vs-fc-juarez-liga-mx-2026-10-18). Jornada 12 completa hasta el sábado (calendario: https://www.excelsior.com.mx/deportes/liga-mx-dias-horarios-y-canales-jornada-12-apertura-2026); falta solo Monterrey-Pachuca (dom 18). Corte: sáb 17-oct. 105 partidos · control: PJ 105=105, GF casa 168 = GC fuera 168, GC casa 147 = GF fuera 147
L['MEX']=dict(casa={'Leon':(6, 12, 9),'Tijuana':(7, 10, 6),'America':(5, 11, 3),'Tigres UANL':(5, 9, 5),'Monterrey':(5, 11, 6),'Cruz Azul':(7, 17, 12),'Toluca':(6, 16, 9),'Guadalajara':(6, 10, 7),'Queretaro':(5, 7, 6),'Santos Laguna':(6, 8, 3),'Puebla':(5, 6, 6),'Atlante':(6, 7, 9),'Pumas UNAM':(6, 9, 11),'Atlas':(6, 6, 9),'Necaxa':(7, 8, 14),'A. San Luis':(6, 7, 10),'Juarez':(6, 5, 11),'Pachuca':(5, 9, 11)},
 fuera={'Queretaro':(6, 8, 7),'Atlas':(6, 13, 9),'Toluca':(6, 10, 7),'Pachuca':(6, 9, 3),'Guadalajara':(6, 9, 5),'America':(6, 16, 11),'Puebla':(7, 6, 7),'Cruz Azul':(5, 10, 9),'Pumas UNAM':(6, 10, 9),'A. San Luis':(6, 9, 11),'Leon':(6, 6, 8),'Santos Laguna':(6, 9, 13),'Atlante':(6, 6, 10),'Monterrey':(5, 6, 9),'Tijuana':(4, 5, 8),'Necaxa':(5, 7, 11),'Tigres UANL':(7, 5, 11),'Juarez':(6, 3, 20)})
# USA: base L['USA'] de tools/datos.py (https://www.soccerstats.com/homeaway.asp?league=usa, 435 partidos hasta jue 15-oct) + 14 partidos del sáb 17-oct (sin partidos MLS el vie 16): Philadelphia 2-2 Charlotte (https://www.inquirer.com/soccer/philadelphia-union-charlotte-fc-score-bruno-damiani-20261017.html), Minnesota 3-2 St. Louis (https://lanacion.com.ar/deportes/canchallena/minnesota-united-fc-vencio-3-2-a-st-louis-city-sc-por-la-mls-nid17102026), y en https://futboltotal.futbol/2026-10-18 : Atlanta 1-3 Miami, NE 1-0 Chicago, NYRB 0-2 Toronto, Orlando 4-1 DC, NYCFC 1-1 LAFC (https://futboltotal.futbol/partido/new-york-city-fc-vs-los-angeles-fc-mls-2026-10-18), Austin 1-2 Vancouver, Houston 2-2 Dallas, SKC 1-3 RSL, LA Galaxy 2-2 San Diego, Portland 0-0 Colorado, SJ 1-1 Nashville, Seattle 1-1 Montreal. 28 de 30 equipos jugaron el sábado; falta Cincinnati-Columbus (dom 18). Corte: sáb 17-oct. 449 partidos · control: PJ 449=449, GF casa 827 = GC fuera 827, GC casa 633 = GF fuera 633
L['USA']=dict(casa={'Nashville SC':(15, 45, 12),'St. Louis City':(15, 34, 19),'Los Angeles FC':(15, 29, 13),'Colorado Rapids':(15, 28, 15),'Vancouver':(15, 35, 14),'New England':(15, 27, 16),'Charlotte':(15, 29, 16),'Chicago Fire':(15, 28, 19),'Real Salt Lake':(15, 28, 21),'Houston Dynamo':(15, 19, 14),'Orlando City':(15, 30, 20),'Dallas':(14, 26, 20),'Inter Miami':(15, 41, 26),'Philadelphia':(15, 27, 16),'Cincinnati':(13, 36, 27),'Portland':(15, 31, 25),'Seattle':(15, 24, 21),'Toronto':(16, 34, 32),'Columbus Crew':(15, 22, 17),'LA Galaxy':(16, 22, 20),'San Diego':(15, 35, 27),'SJ Earthquakes':(15, 26, 23),'DC United':(15, 20, 26),'Austin':(15, 21, 21),'New York RB':(15, 22, 29),'CF Montreal':(15, 19, 21),'New York City':(15, 27, 22),'Atlanta United':(15, 21, 29),'Minnesota United':(15, 19, 20),'Sporting KC':(15, 22, 32)},
 fuera={'Inter Miami':(15, 32, 25),'SJ Earthquakes':(15, 26, 19),'Dallas':(16, 29, 27),'Vancouver':(15, 28, 17),'Nashville SC':(15, 19, 11),'Philadelphia':(15, 34, 32),'St. Louis City':(15, 22, 22),'Chicago Fire':(15, 24, 25),'New England':(15, 22, 25),'Houston Dynamo':(15, 22, 25),'Charlotte':(15, 24, 29),'Minnesota United':(15, 28, 35),'New York RB':(15, 17, 27),'Seattle':(15, 15, 16),'New York City':(15, 16, 19),'Atlanta United':(15, 16, 22),'LA Galaxy':(15, 21, 32),'Los Angeles FC':(16, 19, 20),'DC United':(14, 17, 25),'Austin':(15, 17, 35),'Cincinnati':(15, 24, 41),'Orlando City':(15, 28, 50),'San Diego':(15, 18, 29),'Columbus Crew':(14, 22, 30),'Portland':(15, 20, 31),'Toronto':(14, 12, 23),'Sporting KC':(15, 14, 43),'Colorado Rapids':(15, 13, 26),'CF Montreal':(15, 17, 39),'Real Salt Lake':(15, 17, 27)})
# NED: base L['NED'] de tools/datos.py (https://www.sportsmole.co.uk/football/eredivisie/2026-27/, 73 partidos hasta vie 16-oct incl. Heerenveen-Excelsior) + 3 partidos del sáb 17-oct (programa: https://www.fcupdate.nl/voetbalcompetities/nederland/eredivisie/programma-uitslagen): ADO Den Haag 2-1 PSV (https://sporza.be/nl/sport/voetbal/~3338868/), Telstar 3-4 Feyenoord (https://www.voetbalzone.nl/nieuws/feyenoord-wint-knotsgekke-zevenklapper-op-bezoek-bij-telstar/blt50d85c1c2cc47b9a), Sparta 3-2 Willem II (https://voetbalprimeur.nl/nieuws/2148090/sparta-doet-goede-zaken-en-verslaat-willem-ii.html). Corte: sáb 17-oct. 76 partidos · control: PJ 76=76, GF casa 135 = GC fuera 135, GC casa 153 = GF fuera 153
L['NED']=dict(casa={'FC Twente':(4, 9, 3),'PSV':(4, 13, 4),'AZ':(4, 9, 3),'Feyenoord':(4, 11, 4),'Go Ahead Eagles':(4, 11, 6),'FC Groningen':(4, 9, 6),'Heerenveen':(5, 7, 5),'Ajax':(5, 11, 9),'Fortuna Sittard':(4, 5, 9),'FC Utrecht':(4, 8, 14),'Excelsior':(4, 5, 10),'Cambuur':(4, 6, 13),'NEC':(4, 5, 8),'Sparta Rotterdam':(5, 8, 12),'Telstar':(5, 8, 15),'ADO Den Haag':(4, 6, 9),'Willem II':(4, 3, 10),'PEC Zwolle':(4, 1, 13)},
 fuera={'FC Twente':(4, 7, 5),'PSV':(5, 14, 8),'AZ':(4, 9, 5),'Feyenoord':(5, 20, 6),'Go Ahead Eagles':(4, 8, 11),'FC Groningen':(4, 11, 8),'Heerenveen':(4, 8, 6),'Ajax':(3, 11, 1),'Fortuna Sittard':(4, 9, 6),'FC Utrecht':(4, 6, 11),'Excelsior':(5, 11, 8),'Cambuur':(4, 5, 6),'NEC':(4, 8, 6),'Sparta Rotterdam':(4, 8, 10),'Telstar':(4, 2, 3),'ADO Den Haag':(5, 5, 11),'Willem II':(5, 6, 16),'PEC Zwolle':(4, 5, 8)})
# PER: base = tools/datos.py L['PER'] (101 partidos, corte vie 16-oct: soccerstats https://www.soccerstats.com/latest.asp?league=peru2 hasta 12-oct + Sport Huancayo 2-1 Cusco FC y Los Chankas 2-1 ADT del 16-oct) + 3 partidos del sáb 17-oct (fecha 12 Clausura) sumados a mano: Juan Pablo II 2-0 Sport Boys, Melgar 4-2 Deportivo Garcilaso, Alianza Lima 3-1 Atlético Grau (fuentes: https://depor.com/futbol-peruano/descentralizado/acumulado-liga-1-2026-peru-en-vivo-tabla-de-posiciones-en-directo-resultados-de-fecha-12-torneo-clausura-alianza-lima-universitario-sporting-cristal-noticia/ ; https://rpp.pe/futbol/descentralizado/alianza-lima-vs-atletico-grau-en-vivo-l1max-como-ver-desde-tu-celular-fecha-12-torneo-clausura-2026-partidos-de-hoy-noticia-1712979 ; https://www.infobae.com/peru/deportes/2026/10/17/juan-pablo-ii-vencio-2-0-a-sport-boys-en-chongoyape-goles-y-resumen-del-triunfo-papal-por-torneo-clausura-2026/ ; https://www.infobae.com/peru/deportes/2026/10/18/melgar-hace-respetar-arequipa-y-sigue-luchando-en-liga-1-2026-remonto-a-deportivo-garcilaso-para-vencerlo-4-2-por-el-torneo-clausura/). Corte: sáb 17-oct-2026 incluido = fechas 1-11 completas + 5/9 de la fecha 12; 104 partidos (faltan los 4 de hoy dom 18-oct). · control: PJ 104=104, GF casa 180 = GC fuera 180, GC casa 128 = GF fuera 128
L['PER']=dict(casa={'Sporting Cristal':(5, 15, 2),'Deportivo Garcilaso':(6, 16, 5),'Alianza Atlético':(5, 12, 5),'Sport Boys':(6, 11, 5),'Atlético Grau':(6, 8, 3),'Cusco FC':(6, 13, 5),'Alianza Lima':(7, 12, 6),'Juan Pablo II':(6, 14, 2),'Sport Huancayo':(6, 10, 7),'Universitario':(5, 10, 6),'Melgar':(6, 13, 9),'Los Chankas':(6, 10, 12),'Comerciantes Unidos':(5, 8, 8),'Cienciano':(5, 5, 6),'ADT':(6, 5, 8),'CD Moquegua':(6, 5, 11),'UTC':(6, 5, 11),'FC Cajamarca':(6, 8, 17)},
 fuera={'Sport Huancayo':(6, 9, 7),'Universitario':(6, 11, 12),'Melgar':(6, 9, 4),'FC Cajamarca':(5, 10, 7),'Juan Pablo II':(6, 9, 11),'Alianza Lima':(5, 7, 6),'Deportivo Garcilaso':(6, 4, 6),'Alianza Atlético':(6, 11, 13),'Sporting Cristal':(6, 6, 8),'Cienciano':(6, 9, 12),'Cusco FC':(6, 8, 13),'Comerciantes Unidos':(6, 10, 11),'Sport Boys':(6, 4, 7),'Atlético Grau':(6, 7, 13),'CD Moquegua':(5, 2, 8),'Los Chankas':(6, 3, 13),'ADT':(6, 3, 15),'UTC':(5, 6, 14)})
# COL: base = tools/datos.py L['COL'] (128 partidos; soccerstats https://www.soccerstats.com/homeaway.asp?league=colombia2 re-consultada 18-oct-2026: muestra Clausura 2026, 128/190 y cifras idénticas a la base; último resultado 14-oct Junior 1-1 Pereira y Bucaramanga 1-1 Águilas; Millonarios-Once Caldas 14-oct y Santa Fe-Jaguares 15-oct aplazados; nada el vie 16-oct) + 3 partidos del sáb 17-oct sumados a mano: Boyacá Chicó 1-4 Atlético Nacional (https://www.eluniversal.com.co/deportes/2026/10/17/atletico-nacional-se-afianza-en-lo-alto-de-la-liga-betplay-tras-goleada-a-boyaca-chico/ ; https://www.futbolperuano.com/futbol-internacional/colombia/resultados), Millonarios 4-1 Jaguares (https://www.futbolred.com/futbol-colombiano/liga-betplay/millonarios-golea-4-1-a-jaguares-con-doblete-de-estupinan-en-el-nemesio-camacho-274074 ; https://www.winsports.co/futbol-colombiano/noticias/millonarios-arrasa-con-jaguares-en-un-duelo-dominado-resumen-471534), Independiente Medellín 0-2 Once Caldas (https://www.futbolred.com/futbol-colombiano/liga-betplay/independiente-medellin-0-2-once-caldas-el-blanco-blanco-asalto-el-atanasio-girardot-con-goles-de-zapata-y-barrios-274083 ; https://www.winsports.co/futbol-colombiano/noticias/once-caldas-sorprende-y-vence-2-0-a-independiente-medellin-resumen-471567). Programación fecha 15 (sáb 17 a mar 20-oct): https://www.vanguardia.com/deportes/futbol/2026/10/17/liga-betplay-2026-ii-programacion-de-la-fecha-15-con-bucaramanga-america-como-uno-de-los-partidos-destacados/ . Corte: sáb 17-oct-2026 incluido; 131/190 partidos. · control: PJ 131=131, GF casa 187 = GC fuera 187, GC casa 156 = GF fuera 156
L['COL']=dict(casa={'América de Cali':(7, 17, 5),'Deportivo Cali':(6, 13, 4),'Independiente Medellín':(8, 10, 10),'Santa Fe':(7, 10, 7),'Tolima':(7, 9, 7),'Cúcuta':(6, 11, 6),'Atlético Nacional':(5, 8, 3),'Bucaramanga':(6, 10, 6),'Boyacá Chicó':(7, 9, 8),'Águilas Doradas':(6, 10, 7),'Once Caldas':(6, 9, 7),'Llaneros':(6, 8, 7),'Internacional de Bogotá (ex La Equidad)':(7, 10, 11),'Jaguares de Córdoba':(7, 10, 12),'Millonarios':(6, 10, 3),'Junior':(7, 10, 9),'Fortaleza':(7, 8, 11),'Alianza (ex Alianza Petrolera)':(8, 9, 17),'Pasto':(6, 3, 7),'Deportivo Pereira':(6, 3, 9)},
 fuera={'Bucaramanga':(6, 11, 5),'Millonarios':(9, 13, 10),'Atlético Nacional':(7, 17, 8),'América de Cali':(6, 8, 4),'Deportivo Cali':(7, 7, 5),'Santa Fe':(5, 9, 5),'Independiente Medellín':(6, 11, 9),'Tolima':(7, 8, 9),'Once Caldas':(8, 9, 9),'Deportivo Pereira':(7, 5, 9),'Cúcuta':(7, 5, 13),'Águilas Doradas':(7, 7, 11),'Alianza (ex Alianza Petrolera)':(5, 5, 9),'Fortaleza':(6, 6, 8),'Llaneros':(7, 7, 10),'Internacional de Bogotá (ex La Equidad)':(7, 6, 9),'Pasto':(6, 6, 11),'Junior':(6, 9, 14),'Boyacá Chicó':(6, 2, 15),'Jaguares de Córdoba':(6, 5, 14)})
# ECU: base = tools/datos.py L['ECU'] = fase regular completa 240/240 (soccerstats https://www.soccerstats.com/homeaway.asp?league=ecuador re-consultada 18-oct-2026: sigue mostrando solo 240/240, cifras idénticas) + 19 partidos de la FASE FINAL (hexagonal título, cuadrangular Sudamericana, hexagonal descenso) sumados a mano, local primero. Fecha 1 (18-21 sep; Barcelona SC-IDV APLAZADO, sin nueva fecha https://www.elcomercio.com/deportes/futbol/barcelona-independiente-valle-reprogramado-ecuador-causas-partidos-fecha/): Aucas 1-2 Macará (Chillogallo; https://www.primicias.ec/deportes/ligapro/aucas/envivo-macara-fecha1-primer-hexagonal-resultado-ver-partido-tv-132838/), Guayaquil City 1-1 Leones del Norte, Emelec 1-2 Libertad (https://elcrackdeportes.com/2026/09/macara-libertad-emelec-tabla-posiciones-hexagonales-cuadrangular-ligapro ; https://www.primicias.ec/deportes/ligapro/emelec/envivo-libertadfc-fecha1-cuadrangular-resultado-ver-partido-tv-132862/), Técnico Universitario 1-1 Delfín (Ambato; https://kchcomunicacion.com/2026/09/20/rivales-directos-delfin-se-lleva-un-valioso-empate-ante-tecnico-universitario-en-el-bellavista/), Deportivo Cuenca 1-1 Mushuc Runa (https://elmercurio.com.ec/deportes/2026/09/20/deportivo-cuenca-empata-mushuc-runa-hexagonal-permanencia/), LDU Quito 2-1 Universidad Católica (Casa Blanca; https://kchcomunicacion.com/?p=544864), Manta 2-1 Orense (Jocay; https://www.primicias.ec/deportes/ligapro/manta/envivo-orense-fecha1-hexagonal-descenso-resultado-ver-partido-tv-132845/). Fecha 2 (9-11 oct; https://elcrackdeportes.com/2026/10/queda-tabla-posiciones-hexagonales-cuadrangular-ldu-barcelona-ligapro-idv ; https://www.ecuraices.com/deporte/liga-pro-fases-finales-resultados/ ; https://www.extra.ec/noticia/deportes/asi-queda-tabla-posiciones-ligapro-fecha-semana-164528.html): Libertad 3-0 Leones del Norte, Delfín 3-2 Mushuc Runa, Independiente del Valle 2-1 Aucas, Manta 1-0 Técnico Universitario, Guayaquil City 3-2 Emelec, Universidad Católica 0-1 Macará, Orense 0-0 Deportivo Cuenca, LDU Quito 2-1 Barcelona SC. Fecha 3 hasta sáb 17-oct (https://elcrackdeportes.com/2026/10/aucas-liga-quito-tabla-posiciones-hexagonales-cuadrangular-ligapro): Deportivo Cuenca 2-1 Técnico Universitario (vie 16; https://www.primicias.ec/deportes/ligapro/cuenca/envivo-tecnico-universitario-fecha3-hexagonal-descenso-resultado-ver-partido-tv-134903/), Libertad 4-0 Guayaquil City (https://www.metroecuador.com.ec/deportes/2026/10/17/libertad-goleo-4-0-a-guayaquil-city-y-acaricia-la-clasificacion-a-la-copa-sudamericana-2027/), Macará 1-0 Independiente del Valle (https://kchcomunicacion.com/2026/10/17/el-campeon-debera-esperar-macara-vencio-1-0-a-independiente-del-valle-en-ambato/), Aucas 1-1 LDU Quito (https://www.expreso.ec/deportes/aucas-vs-liga-quito-empate-1-1-superclasico-capitalino-ligapro-2026-299789.html). Verificación cruzada: PJ y DG acumulados de los 16 equipos tras F1+F2 coinciden con la tabla de Teleamazonas del 12-oct (https://www.teleamazonas.com/deportes/futbol/ligapro/ligapro-2026-hexagonales-cuadrangular-tabla-posiciones-130180/). Corte: sáb 17-oct-2026 incluido; 259 partidos (240 regular + 19 fase final). Pendientes: Barcelona-IDV (F1) y Mushuc Runa-Orense (lun 19-oct). · control: PJ 259=259, GF casa 341 = GC fuera 341, GC casa 251 = GF fuera 251
L['ECU']=dict(casa={'Independiente del Valle':(16, 38, 16),'Universidad Católica':(16, 37, 15),'Barcelona SC':(15, 22, 10),'Macará':(16, 24, 14),'Emelec':(16, 18, 15),'Libertad':(17, 27, 15),'Aucas':(17, 21, 19),'Guayaquil City':(17, 20, 16),'Mushuc Runa':(15, 16, 14),'Leones del Norte':(15, 18, 13),'LDU Quito':(17, 17, 13),'Orense':(16, 23, 22),'Delfín':(16, 13, 12),'Técnico Universitario':(16, 19, 22),'Deportivo Cuenca':(17, 18, 20),'Manta':(17, 10, 15)},
 fuera={'Independiente del Valle':(16, 37, 19),'Aucas':(16, 15, 14),'LDU Quito':(16, 19, 14),'Macará':(17, 21, 20),'Universidad Católica':(16, 15, 15),'Deportivo Cuenca':(16, 10, 19),'Leones del Norte':(17, 14, 23),'Guayaquil City':(16, 17, 27),'Mushuc Runa':(17, 22, 28),'Libertad':(16, 15, 20),'Barcelona SC':(16, 11, 17),'Técnico Universitario':(17, 11, 24),'Orense':(16, 14, 27),'Emelec':(16, 10, 24),'Manta':(15, 10, 28),'Delfín':(16, 10, 22)})

# ===== Actualización lun 19-oct-2026 (05:45 ECU): partidos del DOMINGO 18-oct sumados a mano (local en casa, visitante fuera), cada uno con su fuente.
# Resultados del refresco horario (data/2026-10-18/resultados-en-vivo.json) + Udinese 0-3 Lecce. Cobertura del domingo verificada por liga:
# ENG J7: 4 del domingo (Tottenham–Coventry es hoy) · ESP J9: 4 (Getafe–Rayo es hoy) · ITA J7: 4 incl. Udinese–Lecce (Monza–Cagliari y Parma–Torino son hoy)
# BRA 31ª: 4 (Corinthians–Vitória es hoy) · ARG fecha 13: 4 (Newell's–Central Córdoba, Sarmiento–Barracas y Riestra–Unión son hoy)
# COL fecha 15: 4 del domingo (programación https://www.vanguardia.com/deportes/futbol/2026/10/17/liga-betplay-2026-ii-programacion-de-la-fecha-15-con-bucaramanga-america-como-uno-de-los-partidos-destacados/; Pasto–Alianza hoy, 3 el martes)
# ECU fase final fecha 3: 3 del domingo (Mushuc Runa–Orense es hoy). Corte nuevo: dom 18-oct-2026 final.
DOM18=[
 ('ESP','Osasuna',2,0,'Racing Santander'),  # https://www.lanacion.com.ar/deportes/canchallena/osasuna-vencio-2-0-a-racing-de-santander-por-la-liga-de-espana-2026-nid18102026/
 ('ENG','AFC Bournemouth',2,0,'Sunderland'),  # https://futboltotal.futbol/partido/bournemouth-vs-sunderland-premier-league-2026-10-18
 ('ENG','Brighton & Hove Albion',5,0,'Crystal Palace'),  # https://futboltotal.futbol/partido/brighton-vs-crystal-palace-premier-league-2026-10-18
 ('ENG','Leeds United',1,1,'Manchester United'),  # https://futboltotal.futbol/partido/leeds-vs-manchester-united-premier-league-2026-10-18
 ('ITA','Fiorentina',1,3,'Como'),  # https://futboltotal.futbol/partido/fiorentina-vs-como-serie-a-2026-10-18
 ('ESP','Celta Vigo',2,1,'Alaves'),  # https://futboltotal.futbol/partido/celta-vigo-vs-alaves-la-liga-2026-10-18
 ('ENG','Nottingham Forest',0,1,'Arsenal'),  # https://futboltotal.futbol/partido/nottingham-forest-vs-arsenal-premier-league-2026-10-18
 ('ITA','AC Milan',3,2,'Atalanta'),  # https://futboltotal.futbol/partido/ac-milan-vs-atalanta-serie-a-1550147
 ('ESP','Malaga',2,5,'Real Sociedad'),  # https://futboltotal.futbol/partido/malaga-vs-real-sociedad-la-liga-2026-10-18
 ('ECU','Delfín',4,2,'Manta'),  # https://www.eldiario.ec/deportes/delfin-sc-vencio-4-2-a-manta-fc-en-el-clasico-mantense-y-toma-aire-en-el-hexagonal-por-la-permanencia-18102026
 ('ARG','Racing Club',1,1,'Independiente'),  # https://www.losandes.com.ar/deportes/racing-e-independiente-empataron-1-1-un-apasionante-clasico-avellaneda-n6010706
 ('ITA','Juventus',0,3,'Lazio'),  # https://www.vavel.com/en-us/soccer/2026/10/18/1275823-juventus-vs-lazio-live-score-serie-a-calcio.html
 ('ESP','Real Madrid',4,1,'Sevilla'),  # https://futboltotal.futbol/partido/real-madrid-vs-sevilla-la-liga-2026-10-18
 ('BRA','Fluminense',1,2,'Santos'),  # https://futboltotal.futbol/partido/fluminense-vs-santos-brasileirao-2026-10-18
 ('ECU','Leones del Norte',1,3,'Emelec'),  # https://www.fotmob.com/nl/matches/emelec-vs-leones-del-norte/c0m6mzqx
 ('BRA','Grêmio',2,4,'Cruzeiro'),  # https://futboltotal.futbol/partido/gremio-vs-cruzeiro-campeonato-brasileno-de-serie-a-2026-10-18
 ('COL','Águilas Doradas',2,1,'Tolima'),  # https://www.noticiascaracol.com/golcaracol/futbol-colombiano/asi-quedo-la-tabla-de-posiciones-de-la-liga-betplay-ii-2026-tras-aguilas-doradas-2-1-tolima-so35
 ('ARG','Estudiantes LP',1,2,'San Lorenzo'),  # https://futboltotal.futbol/partido/partido-estudiantes-lp-vs-san-lorenzo-liga-profesional-argentina-2026-10-18
 ('ARG','Estudiantes Rio Cuarto',2,1,'Aldosivi'),  # https://futboltotal.futbol/partido/partido-estudiantes-de-rio-cuarto-vs-aldosivi-liga-profesional-argentina-2026-10-18
 ('COL','Bucaramanga',1,1,'América de Cali'),  # https://www.vanguardia.com/deportes/futbol/2026/10/18/atletico-bucaramanga-y-america-de-cali-empataron-en-el-montanini-en-el-clasico-de-la-fecha-15-de-la-liga-betplay/
 ('BRA','Bahia',0,3,'Flamengo'),  # https://futboltotal.futbol/partido/partido-bahia-vs-flamengo-campeonato-brasileno-de-serie-a-2026-10-18
 ('ECU','Barcelona SC',1,1,'Universidad Católica'),  # https://studiofutbol.com.ec/2026/10/18/video-barcelona-sc-rescato-un-empate-en-un-final-de-infarto-ante-catolica/
 ('BRA','Remo',1,1,'Bragantino'),  # https://futboltotal.futbol/partido/remo-vs-rb-bragantino-campeonato-brasileno-de-serie-a-2026-10-18
 ('COL','Llaneros',1,0,'Santa Fe'),  # https://futboltotal.futbol/partido/llaneros-vs-santa-fe-primera-a-2026-10-18
 ('ARG','Belgrano',0,3,'River Plate'),  # https://futboltotal.futbol/partido/belgrano-cordoba-vs-river-plate-liga-profesional-argentina-2026-10-19
 ('COL','Deportivo Cali',0,0,'Junior'),  # https://futboltotal.futbol/partido/deportivo-cali-vs-junior-primera-a-2026-10-19
 ('ITA','Udinese',0,3,'Lecce'),  # https://futboltotal.futbol/partido/udinese-vs-lecce-serie-a-2026-10-18
]
for _lg,_a,_ga,_gb,_b in DOM18:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización mar 20-oct-2026 (rutina diaria): partidos del LUNES 19-oct y Monterrey-Pachuca (dom 18, faltaba en MEX), local en casa, visitante fuera.
# Lunes 19: resultados del refresco horario (data/2026-10-19/resultados-en-vivo.json), cada uno con su fuente. Corte nuevo: lun 19-oct-2026 final.
LUN19=[
 ('MEX','Monterrey',2,1,'Pachuca'),  # https://futboltotal.futbol/partido/monterrey-vs-pachuca-liga-mx-2026-10-19 · https://livesoccer.planetsport.com/live/soccer/match-detail/mexico-liga-mx-apertura-monterrey-vs-cf-pachuca/2026-10-19/3291764/teamhistory (dom 18, 19:00 CDMX)
 ('ITA','Monza',4,0,'Cagliari'),  # https://sport.quotidiano.net/calcio/monza/monza-cagliari-4-0-i-brianzoli-calano-il-poker-contro-i-sardi-d048db81
 ('ITA','Parma',0,3,'Torino'),  # https://futboltotal.futbol/partido/parma-vs-torino-serie-a-2026-10-19
 ('ENG','Tottenham Hotspur',3,1,'Coventry City'),  # https://futboltotal.futbol/partido/tottenham-vs-coventry-premier-league-2026-10-19
 ('ESP','Getafe',1,1,'Rayo Vallecano'),  # https://futboltotal.futbol/partido/getafe-vs-rayo-vallecano-la-liga-2026-10-19
 ('ECU','Mushuc Runa',1,1,'Orense'),  # https://www.eldiario.ec/deportes/reparto-de-puntos-en-echaleche-mushuc-runa-igualo-con-orense-en-el-torneo-por-la-permanencia-en-la-a-19102026
 ('ARG','Newells Old Boys',2,1,'Central Cordoba SdE'),  # https://www.lanacion.com.ar/deportes/canchallena/newells-old-boys-vencio-por-2-1-a-central-cordoba-santiago-del-estero-por-el-torneo-clausura-2026-nid19102026/
 ('ARG','Sarmiento',1,1,'Barracas Central'),  # https://www.lanacion.com.ar/deportes/canchallena/sarmiento-y-barracas-central-empataron-1-1-por-el-torneo-clausura-2026-nid19102026/
 ('BRA','Corinthians',1,1,'Vitória'),  # https://www.cnnbrasil.com.br/esportes/brasileirao/corinthians-empata-com-vitoria-e-evita-nona-derrota-seguida-no-brasileirao/
 ('ARG','Deportivo Riestra',1,1,'Union Santa Fe'),  # https://futboltotal.futbol/partido/deportivo-riestra-vs-union-santa-fe-liga-profesional-argentina-2026-10-20
 ('COL','Pasto',0,1,'Alianza (ex Alianza Petrolera)'),  # https://futboltotal.futbol/partido/deportivo-pasto-vs-alianza-petrolera-primera-a-2026-10-20
]
for _lg,_a,_ga,_gb,_b in LUN19:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización mié 21-oct-2026 (rutina diaria 05:2x ECU): partidos del MARTES 20-oct (resultados del refresco horario, data/2026-10-20/resultados-en-vivo.json, 8/8 terminados con fuente)
# + Cincinnati 0-2 Columbus Crew (MLS, dom 18-oct, faltaba en USA). Corte nuevo: mar 20-oct-2026 final. Local en casa, visitante fuera.
MAR20=[
 ('COL','Deportivo Pereira',2,0,'Boyacá Chicó'),  # https://eldeportivo.com.co/futbol-colombiano/liga-betplay/deportivo-pereira-toma-respiro-vencer-boyaca-chico/
 ('COL','Internacional de Bogotá (ex La Equidad)',2,1,'Fortaleza'),  # https://eldeportivo.com.co/futbol-colombiano/liga-betplay/internacional-impone-fortaleza-derbi-de-bogota/
 ('COL','Cúcuta',1,0,'Atlético Nacional'),  # https://www.vavel.com/colombia/futbol-colombiano/2026/10/20/1276182-cucuta-vs-nacional-en-vivo-liga-betplay.html
 ('COL','Millonarios',1,1,'Once Caldas'),  # https://futboltotal.futbol/partido/millonarios-vs-once-caldas-primera-a-2026-10-21
 ('MEX','Guadalajara',1,0,'Necaxa'),  # https://www.clarosports.com/futbol/liga-mx/chivas-vence-a-necaxa-con-un-autogol-y-escala-al-segundo-lugar-del-apertura-2026/
 ('MEX','A. San Luis',2,1,'Queretaro'),  # https://eltiempomx.com/noticia/2026/san-luis-vence-2-1-a-queretaro-en-el-clasico-de-la-57.html
 ('MEX','Juarez',0,1,'Atlante'),  # https://www.foxsports.com.mx/2026/10/20/juarez-vs-atlante-hoy-resumen-goles-y-resultado-0-1-de-liga-mx-en-la-jornada-13-apertura-2026/
 ('MEX','Tigres UANL',0,2,'Leon'),  # https://www.sdpnoticias.com/deportes/tigres-se-sigue-hundiendo-en-la-liga-mx-tras-perder-con-leon/
 ('USA','Cincinnati',0,2,'Columbus Crew'),  # https://futboltotal.futbol/partido/fc-cincinnati-vs-columbus-crew-mls-2026-10-19 (dom 18-oct, 17:00 Nueva York, jornada 30)
]
for _lg,_a,_ga,_gb,_b in MAR20:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización vie 23-oct-2026 (rutina diaria recuperada por el refresco de las 16:1x ECU; la de 05:24 del 22 y del 23 no corrió): partidos del MIÉRCOLES 21-oct, local en casa, visitante fuera.
# MEX J13 (cierre de la fecha doble; no hubo Liga MX el jue 22): https://news.jointly.mx/tabla-general-jornada-13-apertura-2026-resultados-miercoles/ · Atlas 2-5 América también en https://heraldodemexico.com.mx/deportes/2026/10/22/america-goleo-atlas-2-5-en-la-jornada-13-de-la-liga-mx-913469.html · Pachuca 1-2 Cruz Azul también en https://heraldodemexico.com.mx/deportes/2026/10/22/cruz-azul-vencio-pachuca-1-2-en-la-jornada-13-de-la-liga-mx-913785.html y https://www.clarosports.com/futbol/liga-mx/la-maquina-pita-en-hidalgo-cruz-azul-vence-a-pachuca-y-asalta-el-tercer-lugar-de-la-tabla-general-del-apertura-2026/
# BRA: 31ª rodada completa (309 PJ; queda 1 partido atrasado sin fecha); la 32ª empieza hoy con Cruzeiro x Remo (https://valorfinal.com.br/brasileirao/2026/rodada-32). ARG: fecha 13 completa (195 PJ); la 14 empieza hoy.
# Partidos del mié 21 de ESP/USA/COL no se suman aquí (no hay pronósticos de esas ligas hoy); quedan para la rutina siguiente. Corte MEX: mié 21-oct final.
MIE21=[
 ('MEX','Atlas',2,5,'America'),
 ('MEX','Toluca',2,2,'Tijuana'),
 ('MEX','Puebla',1,4,'Monterrey'),
 ('MEX','Pachuca',1,2,'Cruz Azul'),
 ('MEX','Santos Laguna',2,0,'Pumas UNAM'),
]
for _lg,_a,_ga,_gb,_b in MIE21:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización sáb 24-oct-2026 (rutina diaria 05:2x ECU): partidos pendientes del dom 18 (GER/FRA/NED), del mié 21 (ESP/USA/COL) y del vie 23 (todas), local en casa, visitante fuera.
# Fuentes por liga: GER, ESP, NED, POR -> footballwebpages.co.uk (temporada 2026-2027, fixtures-results/october); FRA -> https://www.vavel.com/en-us/data/ligue-1/results/ ; USA -> https://www.vavel.com/en-us/data/mls/results/ (451 partidos, cuadra con 450+1);
# viernes 23 de MEX/BRA/ARG -> data/2026-10-23/resultados-en-vivo.json (cada uno con fuente). Pendiente sin sumar: COL Santa Fe–Jaguares (mié 21, sin informe final hallado) e IDV–Católica (ECU, vie 23): no juegan hoy, solo afectan levemente las medias de liga.
SAB24=[
 ('MEX','Necaxa',1,1,'Juarez'),  # https://www.foxsports.com.mx/2026/10/23/resumen-video-goles-empate-necaxa-fc-juarez-eliminado-liguilla-liga-mx-hoy/
 ('MEX','Atlante',0,1,'A. San Luis'),  # https://www.sdpnoticias.com/deportes/san-luis-se-impone-al-atlante-y-mantiene-sus-posibilidades-de-clasificar-a-la-liguilla/
 ('BRA','Cruzeiro',1,0,'Remo'),  # https://www.diarioceleste.com.br/noticias-do-cruzeiro/cruzeiro-vence-o-remo-em-casa-e-assume-o-terceiro-lugar-do-brasileirao/
 ('ARG','Gimnasia Mendoza',1,2,'Platense'),  # https://www.diariouno.com.ar/ovacion/futbol/gimnasia-y-esgrima-no-pudo-aguantarlo-y-platense-se-lo-dio-vuelta-el-final-n1609628
 ('ARG','Tigre',0,1,'Atletico Tucuman'),  # https://www.ellitoral.com/deportes/tigre-atleticotucuman-futbol-afa-ligaprofesional_0_2fUwQBvy0w.html
 ('ARG','Gimnasia LP',2,0,'Sarmiento'),  # https://futboltotal.futbol/partido/gimnasia-lp-vs-sarmiento-junin-liga-profesional-argentina-2026-10-24
 ('ENG','Ipswich Town',1,1,'Nottingham Forest'),  # https://futboltotal.futbol/partido/ipswich-vs-nottingham-forest-premier-1557443
 ('GER','Bayer Leverkusen',2,1,'SC Freiburg'),  # dom 18 · https://www.footballwebpages.co.uk/german-bundesliga/fixtures-results/october
 ('GER','Borussia Monchengladbach',1,2,'Hoffenheim'),  # dom 18 · idem
 ('GER','VfB Stuttgart',2,3,'Borussia Monchengladbach'),  # vie 23 · idem
 ('ESP','Levante',3,1,'Athletic Club'),  # mié 21 · https://www.footballwebpages.co.uk/spanish-la-liga/fixtures-results
 ('ESP','Alaves',1,1,'Malaga'),  # vie 23 · idem
 ('ITA','Torino',3,2,'Monza'),  # vie 23 · https://futboltotal.futbol/partido/torino-vs-monza-serie-a-2026-10-23
 ('FRA','Lyon',2,1,'Nice'),  # dom 18 · https://www.vavel.com/en-us/data/ligue-1/results/
 ('FRA','Le Havre',1,3,'Auxerre'),  # dom 18 · idem
 ('FRA','Lorient',1,0,'Monaco'),  # dom 18 · idem
 ('FRA','Paris FC',4,3,'Rennes'),  # dom 18 · idem
 ('FRA','Angers',2,5,'Marseille'),  # dom 18 · idem
 ('FRA','Brest',1,2,'Nice'),  # vie 23 · https://futboltotal.futbol/partido/stade-brestois-29-vs-nice-ligue-1-2026-10-23
 ('NED','FC Groningen',2,5,'Ajax'),  # dom 18 · https://www.footballwebpages.co.uk/dutch-eredivisie/fixtures-results/october
 ('NED','FC Twente',1,2,'FC Utrecht'),  # dom 18 · idem
 ('NED','NEC',2,2,'Fortuna Sittard'),  # dom 18 · idem
 ('NED','PEC Zwolle',4,1,'Go Ahead Eagles'),  # dom 18 · idem
 ('NED','Cambuur',2,2,'AZ'),  # dom 18 · idem
 ('NED','Go Ahead Eagles',3,2,'Telstar'),  # vie 23 · idem
 ('USA','Cincinnati',2,1,'DC United'),  # mié 21 · https://futboltotal.futbol/partido/fc-cincinnati-vs-dc-united-mls-2026-10-22
 ('COL','Llaneros',0,3,'Deportivo Cali'),  # mié 21 · https://futboltotal.futbol/partido/llaneros-vs-deportivo-cali-primera-a-2026-10-22
]
for _lg,_a,_ga,_gb,_b in SAB24:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización dom 25-oct-2026 (rutina diaria 05:4x ECU): partidos del SÁBADO 24-oct (data/2026-10-24/resultados-en-vivo.json, 55/57 terminados, cada uno con su fuente)
# + Boyacá Chicó 1-0 Bucaramanga y Junior 1-0 Águilas Doradas (COL, vie 23-oct, Semana). Local en casa, visitante fuera. Corte nuevo: sáb 24-oct-2026 final.
# Pendientes sin sumar (no juegan hoy; solo afectan levemente las medias): COL Santa Fe–Jaguares (mié 21), ECU IDV–Católica (vie 23), FRA posible partido PSG/Lyon del fin de semana.
SAB24F=[
 ('ENG','Aston Villa',2,1,'Manchester City'),  # https://futboltotal.futbol/partido/aston-villa-vs-manchester-city-premier-league-2026-10-24
 ('ESP','Rayo Vallecano',0,3,'Elche'),  # https://futboltotal.futbol/partido/rayo-vallecano-vs-elche-cf-laliga-1570429
 ('ITA','Como',2,0,'Sassuolo'),  # https://futboltotal.futbol/partido/como-vs-sassuolo-serie-a-2026-10-24
 ('ITA','Cagliari',0,2,'Bologna'),  # https://futboltotal.futbol/partido/cagliari-vs-bologna-serie-a-2026-10-24
 ('GER','Mainz 05',2,3,'Werder Bremen'),  # https://www.colombia.com/futbol/alemania/bundesliga/resultados
 ('GER','SC Paderborn',1,0,'Hamburger SV'),  # https://www.colombia.com/futbol/alemania/bundesliga/resultados
 ('GER','RB Leipzig',4,0,'Elversberg'),  # https://www.colombia.com/futbol/alemania/bundesliga/resultados
 ('GER','1. FC Koln',0,0,'Schalke 04'),  # https://www.colombia.com/futbol/alemania/bundesliga/resultados
 ('GER','Augsburg',1,1,'Union Berlin'),  # https://www.colombia.com/futbol/alemania/bundesliga/resultados
 ('ENG','Arsenal',2,0,'Everton'),  # https://futboltotal.futbol/partido/arsenal-vs-everton-premier-league-2026-10-24
 ('ENG','Coventry City',0,1,'Fulham'),  # https://futboltotal.futbol/partido/coventry-vs-fulham-premier-1557440
 ('ESP','Racing Santander',2,1,'Espanyol'),  # https://futboltotal.futbol/partido/racing-santander-vs-espanyol-laliga-1570428
 ('NED','FC Utrecht',1,1,'PEC Zwolle'),  # https://sporza.be/nl/sport/voetbal/~3338962/
 ('ITA','Napoli',3,3,'Roma'),  # https://futboltotal.futbol/partido/napoli-vs-as-roma-serie-a-2026-10-24
 ('ESP','Valencia',1,2,'Villarreal'),  # https://www.footballwebpages.co.uk/match/2026-2027/spanish-la-liga/valencia/villarreal/593788
 ('GER','Borussia Dortmund',1,0,'Eintracht Frankfurt'),  # https://futboltotal.futbol/partido/borussia-dortmund-vs-eintracht-frankfurt-bundesliga-2026-10-24
 ('ENG','Chelsea',0,2,'Tottenham Hotspur'),  # https://futboltotal.futbol/partido/chelsea-vs-tottenham-premier-1557439
 ('ITA','Lazio',2,1,'Parma'),  # https://futboltotal.futbol/partido/lazio-vs-parma-serie-a-2026-10-24
 ('USA','CF Montreal',0,2,'Nashville SC'),  # https://futboltotal.futbol/partido/cf-montreal-vs-nashville-sc-mls-2026-10-24
 ('NED','Willem II',1,6,'Cambuur'),  # https://sporza.be/nl/sport/voetbal/~3338861/
 ('ARG','Banfield',1,1,'Lanus'),  # https://www.cadena3.com/noticia/deportes/banfield-y-lanus-igualaron-en-un-intenso-clasico-del-sur-por-el-torneo-clausura_606780
 ('FRA','Lens',2,1,'Paris FC'),  # https://futboltotal.futbol/partido/lens-vs-paris-fc-ligue-1-2026-10-24
 ('ESP','Atletico Madrid',1,0,'Deportivo La Coruna'),  # https://futboltotal.futbol/partido/atletico-madrid-vs-deportivo-la-coruna-laliga-1570425
 ('NED','ADO Den Haag',2,3,'Heerenveen'),  # https://sporza.be/nl/sport/voetbal/~3338922/
 ('BRA','Mirassol',1,1,'São Paulo'),  # https://www.lance.com.br/futebol-nacional/mirassol-x-sao-paulo-como-foi-o-jogo-pelo-brasileirao-2026.html
 ('USA','Columbus Crew',4,2,'Toronto'),  # https://futboltotal.futbol/partido/columbus-crew-vs-toronto-fc-mls-2026-10-24
 ('ECU','Manta',0,2,'Deportivo Cuenca'),  # https://www.eluniverso.com/deportes/campeonato-ecuatoriano/deportivo-cuenca-vence-2-0-al-manta-fc-que-sigue-ultimo-en-el-hexagonal-por-la-permanencia-de-la-liga-ecuabet-2026-nota/
 ('ECU','Orense',4,0,'Delfín'),  # https://www.eluniverso.com/deportes/campeonato-ecuatoriano/orense-golea-4-0-a-delfin-y-lo-supera-en-la-tabla-de-descenso-de-la-liga-ecuabet-2026-nota/
 ('BRA','Internacional',3,0,'Botafogo'),  # https://www.terra.com.br/esportes/futebol/internacional-vence-o-botafogo-e-deixa-o-z4-do-brasileirao,4e8b044f12ff708025a0746fcaf42ec09kjalil8.html
 ('BRA','Vitória',1,1,'Athletico-PR'),  # https://aratuon.com.br/futebol/com-gols-no-primeiro-tempo-vitoria-e-athletico-pr-empatam-em-1-a-1-no-barradao/
 ('BRA','Palmeiras',2,0,'Bragantino'),  # https://futboltotal.futbol/partido/palmeiras-vs-rb-bragantino-brasileirao-2026-10-24
 ('BRA','Vasco da Gama',3,2,'Corinthians'),  # https://futboltotal.futbol/partido/vasco-da-gama-vs-corinthians-brasileirao-2026-10-24
 ('USA','New York RB',2,0,'Inter Miami'),  # https://futboltotal.futbol/partido/new-york-red-bulls-vs-inter-miami-mls-2026-10-24
 ('ARG','Talleres Cordoba',1,2,'Defensa y Justicia'),  # https://losandes.com.ar/deportes/defensa-y-justicia-vencio-talleres-cordoba-clasifico-los-playoffs-y-suena-la-sudamericana-2027-n6011594
 ('ECU','LDU Quito',1,2,'Macará'),  # https://www.extra.ec/noticia/deportes/asi-quedo-tabla-posiciones-ligapro-triunfo-macara-2-1-liga-quito-165915.html
 ('ARG','San Lorenzo',0,0,'Newells Old Boys'),  # https://www.mejorinformado.com/deportes/san-lorenzo-empato-newell-s-quedo-complicado-pelea-playoffs_1792850078
 ('BRA','Chapecoense',2,1,'Fluminense'),  # https://www.correiobraziliense.com.br/esportes/2026/10/7527223-fluminense-perde-para-a-chapecoense-e-segue-fora-do-g4.html
 ('USA','DC United',0,2,'Cincinnati'),  # https://futboltotal.futbol/partido/dc-united-vs-fc-cincinnati-major-league-soccer-2026-10-25
 ('USA','Atlanta United',2,3,'Chicago Fire'),  # https://futboltotal.futbol/partido/atlanta-united-fc-vs-chicago-fire-major-league-soccer-2026-10-25
 ('MEX','Leon',1,1,'Toluca'),  # https://www.vavel.com/mx/futbol-mexicano/2026/10/24/1276461-leon-vs-toluca-en-vivo-liga-mx.html
 ('COL','América de Cali',3,1,'Cúcuta'),  # https://www.elpais.com.co/deportes/america-de-cali-asumio-el-liderato-de-la-liga-betplay-tras-su-triunfo-en-el-pascual-guerrero-asi-quedo-la-tabla-de-posiciones-2431.html
 ('USA','Philadelphia',1,2,'New England'),  # https://www.bostonglobe.com/2026/10/24/sports/mls-revolution-philadelphia-union-score/
 ('USA','Sporting KC',1,2,'Austin'),  # https://kcsoccerjournal.com/10/24/2026/miscues-doom-sporting-kansas-city-in-loss-to-austin-fc/
 ('ARG','Rosario Central',2,0,'Huracan'),  # https://portalciudad.com.ar/rosario-central-vencio-2-0-a-huracan-por-el-torneo-clausura-2026-y-alcanzo-la-cima-de-la-tabla-anual/
 ('USA','Orlando City',2,2,'New York City'),  # https://themaneland.com/2026/10/24/orlando-city-vs-new-york-city-fc-final-score-2-2-as-lions-throw-away-two-points-on-games-last-kick/
 ('USA','Houston Dynamo',0,0,'Minnesota United'),  # https://fieldlevelmedia.com/mls/houston-pulls-out-scoreless-draw-vs-desperate-minnesota-united/
 ('USA','Dallas',3,0,'SJ Earthquakes'),  # https://www.sportytrader.com/en/results-live/fc-dallas-san-jose-earthquakes-7934591/
 ('MEX','Monterrey',0,1,'Guadalajara'),  # https://www.clarosports.com/futbol/liga-mx/monterrey-vs-chivas-en-vivo-el-partido-de-la-jornada-14-de-la-liga-mx-resultado-y-goles-hoy-apertura-2026/
 ('BRA','Santos',1,1,'Bahia'),  # https://placar.com.br/brasileirao/santos-empata-em-1-a-1-com-o-bahia-no-fim-pelo-brasileirao/
 ('USA','Real Salt Lake',3,0,'St. Louis City'),  # https://fieldlevelmedia.com/mls/real-salt-lake-pick-up-crucial-win-blank-st-louis-city/
 ('COL','Once Caldas',1,1,'Deportivo Pereira'),  # https://www.eldiario.com.co/deportes/once-caldas-y-deportivo-pereira-empataron-1-1-en-el-clasico-del-eje-cafetero/
 ('USA','Colorado Rapids',1,0,'Vancouver'),  # https://futboltotal.futbol/partido/colorado-rapids-vs-vancouver-whitecaps-mls-2026-10-25
 ('USA','San Diego',2,2,'Seattle'),  # https://futboltotal.futbol/partido/san-diego-vs-seattle-sounders-mls-2026-10-25
 ('USA','Portland',3,2,'Charlotte'),  # https://futboltotal.futbol/partido/portland-timbers-vs-charlotte-mls-2026-10-25
 ('MEX','Pumas UNAM',1,1,'Tigres UANL'),  # https://www.infobae.com/mexico/deportes/2026/10/25/pumas-empata-con-tigres-y-amarga-el-homenaje-a-hugo-sanchez-en-cu/
 ('COL','Boyacá Chicó',1,0,'Bucaramanga'),  # vie 23 · https://www.semana.com/deportes/articulo/la-tabla-de-la-liga-betplay-tras-derrota-del-bucaramanga-ante-el-chico-y-victoria-del-junior/202622/
 ('COL','Junior',1,0,'Águilas Doradas'),  # vie 23 · idem (Semana)
]
for _lg,_a,_ga,_gb,_b in SAB24F:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización lun 26-oct-2026 (rutina diaria 05:2x ECU): partidos del DOMINGO 25-oct (data/2026-10-25/resultados-en-vivo.json, 44/44 terminados, cada uno con su fuente)
# + Santa Fe 2-1 Jaguares de Córdoba (COL, mié 21, pendiente; fotmob + futbol24). Local en casa, visitante fuera. Corte nuevo: dom 25-oct-2026 final.
# BRA: la 32ª rodada no tuvo partidos el domingo (8 jugados vie/sáb; Coritiba–Grêmio y Flamengo–Atlético MG son hoy).
DOM25=[
 ('NED','Fortuna Sittard',1,0,'Excelsior'),  # https://sporza.be/nl/sport/voetbal/~3338994/
 ('ITA','Inter',2,1,'Fiorentina'),  # https://futboltotal.futbol/partido/inter-vs-fiorentina-serie-a-2026-10-25
 ('ESP','Athletic Club',4,0,'Getafe'),  # https://futboltotal.futbol/partido/athletic-club-vs-getafe-la-liga-2026-10-25
 ('NED','PSV',1,1,'Feyenoord'),  # https://nltimes.nl/2026/10/25/game-title-candidates-psv-feyenoord-finishes-1-1-eindhoven
 ('NED','NEC',2,2,'FC Groningen'),  # https://sporza.be/nl/sport/voetbal/~3338893/
 ('ENG','Liverpool',2,0,'Brighton & Hove Albion'),  # https://futboltotal.futbol/partido/liverpool-vs-brighton-premier-league-2026-10-25
 ('ENG','Manchester United',0,3,'AFC Bournemouth'),  # https://futboltotal.futbol/partido/manchester-united-vs-bournemouth-premier-league-2026-10-25
 ('ENG','Hull City',1,1,'Brentford'),  # https://futboltotal.futbol/partido/hull-city-vs-brentford-premier-1557442
 ('ENG','Crystal Palace',0,2,'Newcastle United'),  # https://futboltotal.futbol/partido/crystal-palace-vs-newcastle-premier-league-2026-10-25
 ('ITA','Genoa',1,0,'Venezia'),  # https://futboltotal.futbol/partido/genoa-vs-venezia-serie-a-2026-10-25
 ('ITA','Atalanta',4,4,'Frosinone'),  # https://futboltotal.futbol/partido/atalanta-vs-frosinone-serie-a-2026-10-25
 ('FRA','Monaco',1,1,'Lille'),  # https://futboltotal.futbol/partido/monaco-vs-lille-ligue-1-2026-10-25
 ('GER','Hoffenheim',3,0,'Bayer Leverkusen'),  # https://futboltotal.futbol/partido/1899-hoffenheim-vs-bayer-leverkusen-bundesliga-2026-10-25
 ('ESP','Celta Vigo',0,0,'Real Betis'),  # https://futboltotal.futbol/partido/celta-vigo-vs-real-betis-laliga-1570427
 ('NED','Sparta Rotterdam',1,2,'Ajax'),  # https://sporza.be/nl/sport/voetbal/~3338935/
 ('FRA','Rennes',3,0,'Strasbourg'),  # https://futboltotal.futbol/partido/rennes-vs-strasbourg-ligue-1-2026-10-25
 ('FRA','Auxerre',1,1,'Le Mans'),  # https://futboltotal.futbol/partido/rennes-vs-strasbourg-ligue-1-2026-10-25
 ('GER','SC Freiburg',1,3,'Bayern Munich'),  # https://futboltotal.futbol/partido/sc-freiburg-vs-bayern-munchen-bundesliga-2026-10-25
 ('ENG','Sunderland',0,0,'Leeds United'),  # https://futboltotal.futbol/partido/sunderland-vs-leeds-premier-league-2026-10-25
 ('FRA','Toulouse',0,0,'Troyes'),  # https://futboltotal.futbol/partido/toulouse-vs-estac-troyes-ligue-1-2026-10-24
 ('FRA','Angers',0,0,'Lorient'),  # https://futboltotal.futbol/partido/angers-vs-lorient-ligue-1-2026-10-25
 ('FRA','Marseille',4,3,'Le Havre'),  # https://futboltotal.futbol/partido/marseille-vs-le-havre-ligue-1-2026-10-25
 ('ECU','Leones del Norte',4,1,'Libertad'),  # https://kchcomunicacion.com/2026/10/25/meten-presion-al-cuadrangular-leones-fc-goleo-a-libertad-en-el-olimpico-de-ibarra/
 ('ITA','Lecce',0,2,'Juventus'),  # https://futboltotal.futbol/partido/lecce-vs-juventus-serie-a-2026-10-25
 ('ESP','Real Sociedad',2,1,'Levante'),  # https://futboltotal.futbol/partido/real-sociedad-vs-levante-la-liga-2026-10-25
 ('ARG','Aldosivi',1,0,'Belgrano'),  # https://futboltotal.futbol/partido/partido-aldosivi-vs-belgrano-cordoba-liga-profesional-argentina-2026-10-25
 ('NED','AZ',0,2,'FC Twente'),  # https://www.fcupdate.nl/voetbalnieuws/2026/10/az-verliest-en-verspeelt-voor-derde-keer-op-rij-punten-in-de-eredivisie
 ('ECU','Emelec',0,1,'Guayaquil City'),  # https://studiofutbol.com.ec/2026/10/25/video-golpe-ciudadano-guayaquil-city-gano-al-emelec-en-el-capwell/
 ('COL','Fortaleza',1,1,'Deportivo Cali'),  # https://www.espn.com/soccer/match/_/gameId/401877906/deportivo-cali-fortaleza-ceif
 ('ITA','Udinese',0,2,'AC Milan'),  # https://futboltotal.futbol/partido/udinese-vs-ac-milan-serie-a-2026-10-25
 ('ESP','Barcelona',1,2,'Real Madrid'),  # https://libero.pe/futbol-internacional/liga-espanola/2026/10/25/partido-de-barcelona-vs-real-madrid-link-gratis-en-vivo-en-directo-online-mirar-clasico-espanol-1714125
 ('ARG','Independiente',0,1,'Boca Juniors'),  # https://www.ellitoral.com/deportes/boca-independiente-facundoherrera-torneoclausura2026_0_i8SmOAqXAg.html
 ('COL','Alianza (ex Alianza Petrolera)',1,0,'Internacional de Bogotá (ex La Equidad)'),  # https://www.espn.com/soccer/match/_/gameId/401878036/internacional-de-bogota-alianza-fc
 ('ECU','Aucas',0,4,'Barcelona SC'),  # https://www.extra.ec/noticia/deportes/barcelona-sc-bailo-aucas-quito-asi-golazos-duelo-ligapro-video-165975.html
 ('ARG','River Plate',1,0,'Racing Club'),  # https://futboltotal.futbol/partido/river-plate-vs-racing-club-liga-profesional-argentina-2026-10-25
 ('MEX','Atlas',4,3,'Puebla'),  # https://www.foxsports.com.mx/2026/10/25/atlas-vs-puebla-hoy-resumen-goles-en-video-y-resultado-4-3-jornada-14-liga-mx-apertura-2026/
 ('COL','Atlético Nacional',2,1,'Independiente Medellín'),  # https://futboltotal.futbol/partido/atletico-nacional-vs-independiente-medellin-primera-a-2026-10-26
 ('ARG','Central Cordoba SdE',0,5,'Velez Sarsfield'),  # https://www.dobleamarilla.com.ar/liga-/velez-aplasto-a-central-cordoba-en-santiago-del-estero-y-se-prende-en-la-lucha-por-la-tabla-anual_a6adeb3b394c8ca83be266779
 ('ARG','Barracas Central',2,1,'Estudiantes Rio Cuarto'),  # https://www.puntal.com.ar/estudiantes-rio-cuarto/estudiantes-no-pudo-aguantar-la-ventaja-y-perdio-visitante-frente-barracas-central-n267123
 ('COL','Tolima',0,1,'Pasto'),  # https://futboltotal.futbol/partido/deportes-tolima-vs-deportivo-pasto-primera-a-2026-10-25
 ('MEX','Queretaro',1,3,'Cruz Azul'),  # https://www.elimparcial.com/deporte/2026/10/25/cruz-azul-vence-a-queretaro-con-tres-goles-en-el-primer-tiempo-y-se-coloca-a-un-punto-del-america-en-la-pelea-por-el-liderato/
 ('USA','Los Angeles FC',2,2,'LA Galaxy'),  # https://www.foxsports.com/articles/soccer/leo-waltas-goal-erases-galaxys-lead-lafc-clinches-playoff-spot-in-22-el-trafico-draw
 ('MEX','America',1,2,'Pachuca'),  # https://www.mediotiempo.com/futbol/liga-mx/resumen-partido-america-vs-pachuca-jornada-14-apertura-2026
 ('MEX','Tijuana',4,1,'Santos Laguna'),  # https://www.foxsports.com.mx/2026/10/25/xolos-4-1-santos-resumen-del-partido-y-goles-de-la-jornada-14-del-apertura-2026-liga-mx/
 ('COL','Santa Fe',2,1,'Jaguares de Córdoba'),  # mié 21 (pendiente) · https://www.fotmob.com/match/3652834/matchfacts/santa-fe-vs-cd-jaguares · https://www.futbol24.com/match/2026/08/26/national/Colombia/Primera-A/2026/Finalizacion/Santa-Fe/vs/Jaguares-COL
]
for _lg,_a,_ga,_gb,_b in DOM25:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== POR y CHI (lun 26-oct-2026, rutina diaria): ligas nuevas en datos.py, tablas casa/fuera de SoccerSTATS (página verificada: muestra la liga pedida y la temporada).
# POR: https://www.soccerstats.com/homeaway.asp?league=portugal — 'Portugal - Liga Portugal 2026/27', 76 partidos; Santa Clara y Benfica con 8 PJ (J1–J8 completas; se enfrentan hoy por la J9). Control GF casa=GC fuera=99, GC casa=GF fuera=108.
L['POR']=dict(casa={'FC Porto': (4, 9, 2), 'Sporting CP': (4, 10, 5), 'Benfica': (4, 9, 4), 'Arouca': (4, 8, 3), 'Guimaraes': (5, 7, 2), 'Santa Clara': (4, 7, 2), 'Gil Vicente': (5, 4, 3), 'Sporting Braga': (4, 4, 5), 'Academico Viseu': (4, 4, 6), 'Alverca': (5, 5, 6), 'Estrela Amadora': (5, 6, 9), 'Moreirense': (4, 5, 8), 'Maritimo': (4, 4, 7), 'Rio Ave': (4, 6, 11), 'Nacional': (4, 5, 10), 'Estoril': (4, 2, 5), 'Famalicao': (4, 3, 7), 'Casa Pia': (4, 1, 13)},
 fuera={'FC Porto': (5, 12, 2), 'Santa Clara': (4, 5, 2), 'Benfica': (4, 15, 3), 'Sporting CP': (4, 10, 4), 'Academico Viseu': (4, 7, 4), 'Arouca': (5, 4, 4), 'Casa Pia': (5, 4, 4), 'Gil Vicente': (4, 4, 4), 'Alverca': (4, 8, 7), 'Famalicao': (4, 7, 4), 'Estrela Amadora': (4, 8, 8), 'Sporting Braga': (4, 5, 5), 'Moreirense': (4, 3, 7), 'Maritimo': (5, 5, 12), 'Rio Ave': (4, 2, 6), 'Nacional': (4, 4, 8), 'Guimaraes': (4, 3, 8), 'Estoril': (4, 2, 7)})
# CHI: https://www.soccerstats.com/homeaway.asp?league=chile — 'Chile - Liga de Primera 2026', 196 partidos; U. de Chile y Everton con 24 PJ (fecha 25 en curso; se enfrentan hoy). Control GF casa=GC fuera=328, GC casa=GF fuera=239.
L['CHI']=dict(casa={'U. de Chile': (12, 27, 9), 'Colo-Colo': (12, 28, 10), 'Palestino': (13, 27, 14), 'D. Limache': (12, 25, 15), 'U. Catolica': (11, 29, 16), 'Audax Italiano': (13, 20, 14), 'Huachipato': (12, 23, 22), 'La Serena': (13, 22, 19), 'Everton': (13, 19, 16), 'Concepcion': (13, 17, 14), 'Cobresal': (12, 19, 17), 'Nublense': (13, 17, 17), 'Coquimbo Unido': (11, 18, 11), 'OHiggins': (12, 12, 15), 'U. Concepcion': (11, 8, 12), 'Union La Calera': (13, 17, 18)},
 fuera={'Colo-Colo': (13, 23, 18), 'U. Catolica': (13, 22, 20), 'Everton': (11, 21, 11), 'U. de Chile': (12, 14, 10), 'Nublense': (12, 13, 21), 'Coquimbo Unido': (13, 19, 24), 'La Serena': (12, 17, 23), 'Concepcion': (12, 10, 16), 'Palestino': (12, 12, 22), 'D. Limache': (12, 20, 22), 'OHiggins': (13, 17, 24), 'Huachipato': (12, 11, 18), 'Audax Italiano': (11, 7, 18), 'Cobresal': (13, 17, 29), 'U. Concepcion': (13, 10, 28), 'Union La Calera': (12, 6, 24)})

# ===== Actualización mar 27-oct-2026 (rutina diaria 05:2x ECU): partidos del LUNES 26-oct (data/2026-10-26/resultados-en-vivo.json, 10/10 terminados, cada uno con su fuente). Local en casa, visitante fuera. Corte nuevo: lun 26-oct-2026 final.
# ITA: J8 completa (80 PJ, 10 por jornada); hoy empieza la J9 (Sassuolo–Lazio, Roma–Cagliari, Torino–Como). ARG: fecha 14 con 14/15 jugados (falta Argentinos–Ind. Rivadavia, hoy). PER: sin actualizar desde el 17-oct (ver lista SIN de portal.py).
LUN26=[
 ('POR','Santa Clara',1,2,'Benfica'),  # https://executivedigest.sapo.pt/i-liga-benfica-da-a-volta-ao-resultado-e-vence-na-visita-ao-santa-clara/
 ('FRA','Paris Saint-Germain',2,0,'Lyon'),  # https://www.footmercato.net/live/7347100937878128418-paris-saint-germain-vs-lyon
 ('ESP','Sevilla',2,0,'Osasuna'),  # https://futboltotal.futbol/partido/sevilla-vs-osasuna-laliga-1570431
 ('CHI','U. de Chile',4,1,'Everton'),  # https://www.cooperativa.cl/noticias/deportes/futbol/liga-de-primera/la-u-goleo-a-everton-para-acortar-distancia-con-el-lider-y-llegar/2026-10-26/200238.html
 ('ARG','Union Santa Fe',3,1,'Estudiantes LP'),  # https://www.ellitoral.com/actualidad-tatengue/union-estudiantes-plata-victoria-tabla-posiciones-liga-profesional-fecha-14_0_tXCdklXTpN.html
 ('BRA','Coritiba',0,1,'Grêmio'),  # https://placar.com.br/brasileirao/gremio-vence-coritiba-por-1-a-0-nos-acrescimos-pelo-brasileirao/
 ('BRA','Flamengo',3,2,'Atletico MG'),  # https://www.metropoles.com/esportes/brasileirao-flamengo-vence-atletico-mg-e-retoma-a-lideranca-no-maracana
 ('COL','Jaguares de Córdoba',1,0,'Llaneros'),  # https://www.noticiascaracol.com/golcaracol/futbol-colombiano/asi-quedo-la-tabla-de-posiciones-de-liga-betplay-ii-2026-tras-jaguares-1-0-llaneros-so35
 ('ARG','Instituto Cordoba',1,0,'Deportivo Riestra'),  # https://portalciudad.com.ar/instituto-de-cordoba-vencio-1-0-a-deportivo-riestra-y-se-consolido-en-la-cima-de-la-zona-a-del-torneo-clausura-2026/
 ('COL','Santa Fe',2,1,'Bucaramanga'),  # https://www.elespectador.com/deportes/futbol-colombiano/santa-fe/santa-fe-vencio-2-1-a-bucaramanga/
]
for _lg,_a,_ga,_gb,_b in LUN26:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización mié 28-oct-2026 (rutina diaria 05:2x ECU): partidos del MARTES 27-oct (data/2026-10-27/resultados-en-vivo.json, 6/6 terminados, cada uno con su fuente). Local en casa, visitante fuera. Corte nuevo: mar 27-oct-2026 final.
# ITA J9: 3 del martes (hoy 5 más). COL: 2 del martes. ARG: cierra la fecha 14. Calendario del 27 (libero.pe/rpp.pe): sin partidos de BRA ni CHI ese día. PER sigue sin actualizar desde el 17-oct.
MAR27=[
 ('ITA','Sassuolo',2,6,'Lazio'),  # https://www.agi.it/sport/news/2026-10-27/sassuolo-lazio-39736481/
 ('ITA','Roma',4,2,'Cagliari'),  # https://www.espn.com/soccer/match/_/gameId/401874780
 ('ITA','Torino',1,3,'Como'),  # https://futboltotal.futbol/partido/torino-vs-como-serie-a-2026-10-27
 ('ARG','Argentinos Juniors',1,0,'Independiente Rivadavia'),  # https://www.laarena.com.ar/deportes/argentinos-le-gano-a-independiente-rivadavia-y-sigue-prendido-arriba-2026102721280
 ('COL','Cúcuta',0,2,'Águilas Doradas'),  # https://eldeportivo.com.co/futbol-colombiano/liga-betplay/aguilas-doradas-sorprendio-cucuta-deportivo/
 ('COL','Boyacá Chicó',1,1,'Junior'),  # https://www.eluniversal.com.co/deportes/2026/10/27/liga-betplay-junior-de-barranquilla-no-pudo-con-boyaca-chico-al-empatar-1-1-en-tunja/
]
for _lg,_a,_ga,_gb,_b in MAR27:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización sáb 31-oct-2026 (rutina diaria 05:2x ECU): partidos del MIÉ 28, JUE 29 y VIE 30-oct (la rutina del 29 y 30 no actualizó tablas) + PER del 18 al 27-oct (PER no se actualizaba desde el 17-oct). Local en casa, visitante fuera; cada uno con su fuente. Corte nuevo: vie 30-oct-2026 final.
# Sin partidos 28-30 oct: ENG (skysports.com/premier-league-scores-fixtures), NED (fcupdate.nl), ECU (fecha 4 terminó el 26, fecha 5 empieza hoy; primicias.ec), ESP/FRA 28-29 (vavel), GER 28-29 (hessenschau). PER: Universitario–Sport Boys (fecha 14) reprogramado al 4-nov (futbolperuano.com).
VIE30=[
 ('ITA','AC Milan',2,4,'Bologna'),  # 28-oct https://sports.yahoo.com/articles/inter-leave-again-serie-bologna-194256785.html
 ('ITA','Parma',0,0,'Udinese'),  # 28-oct idem
 ('ITA','Venezia',0,2,'Inter'),  # 28-oct idem
 ('ITA','Genoa',2,0,'Juventus'),  # 28-oct https://football-italia.net/serie-a-liveblog-9-inter-milan-juventus-napoli/
 ('ITA','Monza',1,4,'Napoli'),  # 28-oct idem
 ('ITA','Frosinone',5,1,'Lecce'),  # 29-oct https://europacalcio.it/risultati-serie-a-oggi-classifica-aggiornata-385780/
 ('ITA','Fiorentina',2,2,'Atalanta'),  # 29-oct idem + tuttoatalanta.com
 ('ESP','Villarreal',0,1,'Espanyol'),  # 30-oct https://www.vavel.com/en/data/laliga/results/
 ('GER','Elversberg',4,1,'Mainz 05'),  # 30-oct https://us.soccerway.com/game/j9drDZFO
 ('FRA','Le Havre',1,5,'Paris Saint-Germain'),  # 30-oct https://www.foot01.com/ligue1/l1-programme-tv-et-resultats-de-la-9e-journee-331181
 ('FRA','Nice',5,2,'Rennes'),  # 30-oct foot01 + vavel
 ('FRA','Lille',1,0,'Lens'),  # 30-oct foot01 + vavel
 ('POR','Casa Pia',0,2,'Sporting CP'),  # 30-oct https://www.sportschau.de/live-und-ergebnisse/fussball/portugal-primeira-liga/ma12223804/casa-pia-ac_sporting-cp/blitztabelle
 ('BRA','Bragantino',3,0,'Chapecoense'),  # 28-oct https://valorfinal.com.br/brasileirao/resultados
 ('BRA','Fluminense',2,1,'Internacional'),  # 28-oct idem
 ('BRA','Santos',0,0,'Palmeiras'),  # 28-oct idem
 ('BRA','Bahia',3,2,'São Paulo'),  # 28-oct idem
 ('BRA','Remo',2,1,'Botafogo'),  # 28-oct idem
 ('BRA','Grêmio',2,0,'Athletico-PR'),  # 29-oct idem
 ('BRA','Vasco da Gama',1,4,'Flamengo'),  # 29-oct idem
 ('BRA','Atletico MG',0,1,'Cruzeiro'),  # 29-oct idem
 ('BRA','Corinthians',2,0,'Mirassol'),  # 30-oct https://futboltotal.futbol/partido/corinthians-vs-mirassol-brasileirao-2026-10-31
 ('COL','Once Caldas',1,0,'Alianza (ex Alianza Petrolera)'),  # 28-oct noticiascaracol.com
 ('COL','Internacional de Bogotá (ex La Equidad)',3,1,'Independiente Medellín'),  # 28-oct infobae.com/colombia
 ('COL','América de Cali',2,1,'Fortaleza'),  # 29-oct noticiascaracol.com + pulzo.com
 ('COL','Atlético Nacional',2,0,'Santa Fe'),  # 29-oct infobae + diariodeportes.com.co
 ('COL','Bucaramanga',2,1,'Pasto'),  # 30-oct noticiascaracol.com
 ('COL','Deportivo Pereira',1,0,'Jaguares de Córdoba'),  # 30-oct diariodeportes.com.co
 ('MEX','America',1,1,'Tijuana'),  # 28-oct foxsports.com.mx
 ('MEX','Juarez',3,1,'Queretaro'),  # 30-oct foxsports.com.mx
 ('MEX','A. San Luis',0,1,'Atlas'),  # 30-oct foxsports.com.mx
 ('MEX','Puebla',1,2,'Pumas UNAM'),  # 30-oct informador.mx
 ('USA','Inter Miami',2,2,'Cincinnati'),  # 28-oct https://futboltotal.futbol/partido/inter-miami-vs-fc-cincinnati-major-league-soccer-2026-10-29
 ('CHI','Colo-Colo',6,1,'U. Concepcion'),  # 30-oct cooperativa.cl
 ('CHI','Coquimbo Unido',1,0,'Union La Calera'),  # 30-oct cooperativa.cl
 ('ARG','Huracan',0,2,'Tigre'),  # 30-oct data/2026-10-30/resultados-en-vivo.json
 ('ARG','Estudiantes Rio Cuarto',1,2,'Gimnasia LP'),  # 30-oct idem
 ('ARG','Racing Club',2,1,'Aldosivi'),  # 30-oct idem
 ('ARG','Sarmiento',1,2,'Rosario Central'),  # 30-oct idem (lanacion.com.ar)
 # PER fecha 12 (18-oct): americatv.com.pe + elcomercio.pe
 ('PER','Sporting Cristal',4,2,'Comerciantes Unidos'),
 ('PER','FC Cajamarca',0,1,'CD Moquegua'),
 ('PER','Alianza Atlético',1,4,'Universitario'),
 ('PER','Cienciano',1,0,'UTC'),
 # PER fecha 13 (23-25 oct): bolavip.com/pe + radionacional.gob.pe
 ('PER','UTC',1,2,'Melgar'),
 ('PER','Atlético Grau',1,1,'ADT'),
 ('PER','Sport Huancayo',4,1,'Alianza Atlético'),
 ('PER','Cusco FC',3,1,'Sporting Cristal'),
 ('PER','Universitario',3,0,'Juan Pablo II'),
 ('PER','Comerciantes Unidos',3,1,'Cienciano'),
 ('PER','CD Moquegua',0,1,'Alianza Lima'),
 ('PER','Sport Boys',4,2,'FC Cajamarca'),
 ('PER','Deportivo Garcilaso',4,1,'Los Chankas'),
 # PER fecha 14 (27-29 oct): depor.com + libero.pe
 ('PER','Juan Pablo II',2,0,'Sport Huancayo'),
 ('PER','ADT',2,0,'CD Moquegua'),
 ('PER','FC Cajamarca',1,3,'UTC'),
 ('PER','Alianza Atlético',3,2,'Deportivo Garcilaso'),
 ('PER','Cienciano',3,0,'Atlético Grau'),
 ('PER','Los Chankas',0,1,'Cusco FC'),
 ('PER','Sporting Cristal',3,2,'Alianza Lima'),
 ('PER','Melgar',1,1,'Comerciantes Unidos'),
]
for _lg,_a,_ga,_gb,_b in VIE30:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)


# ===== Actualización dom 1-nov-2026 (rutina diaria 05:2x ECU): partidos del SÁBADO 31-oct (data/2026-10-31/resultados-en-vivo.json, 51/53 terminados, cada uno con su fuente;
# anulados sin sumar: Defensa y Justicia–Independiente y Cambuur–Go Ahead Eagles). Local en casa, visitante fuera. Corte nuevo: sáb 31-oct-2026 final.
SAB31=[
 ('ENG','Chelsea',2,0,'Manchester United'),  # https://dave.sport/news/chelsea-vs-man-utd-report-rogers-palmer/
 ('ESP','Levante',0,2,'Atletico Madrid'),  # https://www.lanacion.com.ar/deportes/canchallena/atletico-de-madrid-vencio-2-0-a-levante-por-la-liga-de-espana-2026-nid31102026/
 ('ITA','Bologna',2,1,'Monza'),  # https://sporza.be/nl/sport/voetbal/~3338076/
 ('GER','Werder Bremen',2,0,'Hoffenheim'),  # https://sporza.be/nl/sport/voetbal/~3341696/
 ('GER','Schalke 04',0,2,'RB Leipzig'),  # https://sporza.be/nl/sport/voetbal/~3341696/
 ('GER','Borussia Monchengladbach',0,0,'SC Paderborn'),  # https://sporza.be/nl/sport/voetbal/~3341696/
 ('GER','Bayer Leverkusen',2,4,'VfB Stuttgart'),  # https://sporza.be/nl/sport/voetbal/~3341696/
 ('GER','Augsburg',1,2,'SC Freiburg'),  # https://sporza.be/nl/sport/voetbal/~3341696/
 ('ENG','Manchester City',0,1,'Brighton & Hove Albion'),  # https://sporza.be/nl/sport/voetbal/~3340738/
 ('ENG','Hull City',2,2,'Ipswich Town'),  # https://sporza.be/nl/sport/voetbal/~3340738/
 ('ENG','Coventry City',3,1,'Sunderland'),  # https://sporza.be/nl/sport/voetbal/~3340738/
 ('ENG','Brentford',2,0,'Nottingham Forest'),  # https://sporza.be/nl/sport/voetbal/~3340738/
 ('ENG','AFC Bournemouth',2,0,'Leeds United'),  # https://sporza.be/nl/sport/voetbal/~3340738/
 ('ESP','Rayo Vallecano',3,0,'Celta Vigo'),  # https://dxtcampeon.elidealgallego.com/mas-futbol/2026-10-31/el-celta-encaja-una-goleada-en-su-visita-a-vallecas-3-888238.html
 ('POR','Moreirense',2,1,'Estrela Amadora'),  # https://maisfutebol.iol.pt/liga/estrela-amadora/moreirense-estrela-2-1-cronica
 ('NED','Feyenoord',1,1,'Fortuna Sittard'),  # https://sporza.be/nl/sport/voetbal/~3338872/
 ('ECU','Delfín',3,1,'Deportivo Cuenca'),  # https://studiofutbol.com.ec/2026/10/31/video-luchan-por-la-permanencia-delfin-derroto-en-casa-a-deportivo-cuenca/
 ('ITA','Udinese',2,5,'Roma'),  # https://sporza.be/nl/sport/voetbal/~3338216/
 ('ENG','Tottenham Hotspur',2,0,'Crystal Palace'),  # https://sporza.be/nl/sport/voetbal/~3340884/
 ('ESP','Real Betis',2,1,'Malaga'),  # https://sporza.be/nl/sport/voetbal/~3341328/
 ('GER','Bayern Munich',2,2,'Borussia Dortmund'),  # https://sporza.be/nl/matches/voetbal/buitenland/dui/bundesliga/2026-2027/regulier/08/bayern-munchen-borussia-dortmund-live-patat-tegen-de-paal-olise-zet-overwicht-van-bayern-bijna-om-in-voorsprong-tegen-dortmund~1784284149439
 ('NED','PSV',7,0,'Willem II'),  # https://sporza.be/nl/matches/voetbal/buitenland/ned/vriendenloterij-eredivisie/2026-2027/regulier/11/psv-willem-ii-club-brugge-is-gewaarschuwd-psv-houdt-doelpuntenkermis-voor-ontmoeting-in-champions-league~1784284447950/
 ('NED','Heerenveen',1,0,'NEC'),  # https://sporza.be/nl/sport/voetbal/~3338925/
 ('USA','Charlotte',4,0,'Orlando City'),  # https://futboltotal.futbol/partido/charlotte-fc-vs-orlando-city-sc-mls-2026-10-31
 ('USA','Columbus Crew',3,0,'DC United'),  # https://gidstats.com/football/mls/2026-10-31-1490588-columbus-crew-vs-dc-united/
 ('USA','New York City',1,1,'CF Montreal'),  # https://gidstats.com/football/mls/2026-10-31-1490589-new-york-city-fc-vs-cf-montreal/
 ('USA','Cincinnati',1,0,'Philadelphia'),  # https://gidstats.com/es/futbol/mls/2026-10-31-1490585-fc-cincinnati-philadelphia-union/
 ('BRA','Coritiba',2,0,'Vitória'),  # https://gidstats.com/football/brasileirao/2026-10-31-1492434-coritiba-vs-vitoria/
 ('USA','Sporting KC',1,1,'Dallas'),  # https://futboltotal.futbol/partido/sporting-kansas-city-vs-fc-dallas-mls-2026-10-31
 ('USA','St. Louis City',0,1,'San Diego'),  # https://futboltotal.futbol/partido/st-louis-city-sc-vs-san-diego-fc-mls-2026-10-31
 ('ITA','AC Milan',3,1,'Inter'),  # https://www.foxsports.com/soccer/serie-a-ac-milan-vs-inter-milan-oct-31-2026-game-boxscore-869482
 ('FRA','Troyes',2,0,'Le Mans'),  # https://gidstats.com/es/futbol/ligue-1/2026-10-31-1552809-estac-troyes-le-mans/
 ('ECU','Emelec',0,2,'Leones del Norte'),  # https://www.eluniverso.com/deportes/campeonato-ecuatoriano/en-vivo-emelec-vs-leones-fc-por-la-fecha-5-del-cuadrangular-de-la-liga-ecuabet-nota/
 ('ENG','Aston Villa',1,1,'Fulham'),  # https://sporza.be/nl/sport/voetbal/~3340786/
 ('ESP','Barcelona',6,1,'Alaves'),  # https://www.si.com/mx/barcelona-golea-6-1-al-alaves-y-mantiene-el-liderato-de-laliga
 ('NED','Ajax',1,0,'AZ'),  # https://sporza.be/nl/sport/voetbal/~3338869/
 ('ARG','Deportivo Riestra',0,3,'Talleres Cordoba'),  # https://gidstats.com/es/futbol/argentina/2026-10-31-1493216-deportivo-riestra-talleres-cordoba/
 ('POR','FC Porto',4,0,'Estoril'),  # https://www.diariocoimbra.pt/2026/10/31/fc-porto-goleia-estoril-e-reforca-lideranca-da-liga-1/
 ('PER','Alianza Atlético',1,0,'Juan Pablo II'),  # https://ovacion.pe/noticias/liga1-2026/fotos-video-alianza-atletico-supero-juan-pablo-ii-sigue-pelea-del-clausura
 ('USA','LA Galaxy',4,1,'Austin'),  # https://www.vavel.com/en-us/soccer/2026/10/31/1277473-los-angeles-galaxy-vs-austin-fc-live-score-mls.html
 ('USA','SJ Earthquakes',2,1,'Real Salt Lake'),  # https://futboltotal.futbol/partido/san-jose-earthquakes-vs-real-salt-lake-mls-2026-10-31
 ('ECU','Macará',3,0,'Barcelona SC'),  # https://www.eldiario.ec/deportes/con-doblete-de-franco-posse-macara-supero-a-barcelona-sc-en-el-estadio-bellavista-31102026
 ('ARG','Velez Sarsfield',2,2,'San Lorenzo'),  # https://elintransigente.com/2026/10/31/san-lorenzo-empata-velez-remonta-dos-goles-amalfitani/
 ('MEX','Pachuca',3,0,'Tigres UANL'),  # https://futboltotal.futbol/partido/pachuca-vs-tigres-uanl-liga-mx-2026-11-01
 ('CHI','OHiggins',1,0,'Nublense'),  # https://www.biobiochile.cl/noticias/deportes/futbol/futbol-nacional/2026/10/31/gol-y-roja-para-castillo-ohiggins-resistio-en-rancagua-vencio-a-nublense-y-toma-aire-en-la-tabla.shtml
 ('COL','Llaneros',3,2,'Junior'),  # https://www.eluniversal.com.co/deportes/2026/10/31/liga-betplay-languida-derrota-de-junior-frente-a-llaneros-fc-en-villavicencio/
 ('ARG','Estudiantes LP',3,3,'Instituto Cordoba'),  # https://canalshowsport.com.ar/instituto-goleaba-en-la-plata-pero-estudiantes-lo-empato-con-uno-menos/
 ('MEX','Monterrey',3,3,'Tijuana'),  # https://futboltotal.futbol/partido/monterrey-vs-club-tijuana-liga-mx-2026-11-01
 ('MEX','Guadalajara',4,2,'Atlante'),  # https://www.espn.com/soccer/match/_/gameId/401876915
 ('USA','Colorado Rapids',2,4,'Chicago Fire'),  # https://gidstats.com/football/mls/2026-10-31-1490593-colorado-rapids-vs-chicago-fire/
 ('MEX','America',2,2,'Toluca'),  # https://www.infobae.com/america/agencias/2026/11/01/america-empata-con-toluca-y-recupera-el-liderato-del-apertura-mexicano/
]
for _lg,_a,_ga,_gb,_b in SAB31:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización lun 2-nov-2026 (rutina diaria 05:2x ECU): partidos del DOMINGO 1-nov (data/2026-11-01/auditoria.json, 44/47 terminados, cada uno con su fuente).
# Pendientes sin sumar: CHI Huachipato–La Serena, Cobresal–Everton y U. Católica–U. de Chile (sin informe final hallado; no afectan a los equipos de CHI de hoy, solo levemente las medias). Local en casa, visitante fuera. Corte nuevo: dom 1-nov-2026 final (CHI: sáb 31-oct).
DOM01=[
 ('NED','PEC Zwolle',1,0,'ADO Den Haag'),  # https://www.voetbalnieuws.nl/nieuws/2153645/pec-verslaat-ado-en-duwt-hagenaars-verder-in-problemen.html
 ('ITA','Como',1,0,'Venezia'),  # https://www.sportivo24.it/notizie/calcio/serie-a/202632-como-venezia-1-0-decide-da-cunha-su-calcio-rigore/
 ('ESP','Getafe',3,1,'Sevilla'),  # https://futboltotal.futbol/partido/getafe-vs-sevilla-la-liga-2026-11-01
 ('NED','Excelsior',0,9,'FC Twente'),  # https://futboltotal.futbol/partido/excelsior-vs-twente-eredivisie-2026-11-01
 ('NED','Telstar',4,2,'FC Utrecht'),  # https://www.fcupdate.nl/voetbalcompetities/nederland/eredivisie/programma-uitslagen/2026-2027/telstar-fc-utrecht-01-11
 ('ITA','Frosinone',2,0,'Torino'),  # https://futboltotal.futbol/partido/frosinone-vs-torino-serie-a-2026-11-01
 ('ITA','Lazio',2,1,'Cagliari'),  # https://futboltotal.futbol/partido/lazio-vs-cagliari-serie-a-2026-11-01
 ('FRA','Strasbourg',5,1,'Auxerre'),  # https://futboltotal.futbol/partido/strasbourg-vs-auxerre-ligue-1-2026-11-01
 ('GER','Union Berlin',1,1,'1. FC Koln'),  # https://futboltotal.futbol/partido/union-berlin-vs-1fc-koln-bundesliga-1575207
 ('ESP','Racing Santander',0,3,'Real Madrid'),  # https://sporza.be/nl/sport/voetbal/~3341413/
 ('POR','Arouca',1,0,'Nacional'),  # https://futboltotal.futbol/partido/arouca-vs-nacional-primeira-liga-2026-11-01
 ('NED','FC Groningen',2,3,'Sparta Rotterdam'),  # https://sporza.be/nl/sport/voetbal/~3338731/
 ('ECU','Universidad Católica',1,2,'Aucas'),  # https://www.primicias.ec/deportes/ligapro/universidad-catolica/envivo-aucas-fecha5-primer-hexagonal-resultado-ver-partido-tv-136081/
 ('PER','CD Moquegua',0,0,'Los Chankas'),  # https://depor.com/resultados/2026-11-01/
 ('FRA','Paris FC',3,1,'Monaco'),  # https://futboltotal.futbol/partido/paris-fc-vs-monaco-ligue-1-2026-11-01
 ('FRA','Lyon',2,0,'Angers'),  # https://www.t-online.de/sport/live-ticker/fussball/french-ligue-1/sdc_fm-58215/lyon-angers-french-ligue-1-im-liveticker.html
 ('ENG','Liverpool',0,1,'Arsenal'),  # https://futboltotal.futbol/partido/liverpool-vs-arsenal-premier-league-2026-11-01
 ('GER','Eintracht Frankfurt',3,1,'Hamburger SV'),  # https://www.zdfheute.de/sport/Bundesliga-26-27/12194446
 ('ITA','Lecce',1,2,'Genoa'),  # https://futboltotal.futbol/partido/lecce-vs-genoa-serie-a-2026-11-01
 ('ESP','Elche',0,1,'Valencia'),  # https://futboltotal.futbol/partido/elche-vs-valencia-la-liga-2026-11-01
 ('POR','Maritimo',0,2,'Santa Clara'),  # https://futboltotal.futbol/partido/maritimo-vs-santa-clara-primeira-liga-2026-11-01
 ('POR','Academico Viseu',2,1,'Rio Ave'),  # https://futboltotal.futbol/partido/academico-viseu-vs-rio-ave-primeira-liga-2026-11-01
 ('ARG','Boca Juniors',1,0,'River Plate'),  # https://gidstats.com/es/futbol/argentina/2026-11-01-1493214-boca-juniors-river-plate/
 ('PER','Cusco FC',0,1,'Sport Boys'),  # https://depor.com/resultados/2026-11-01/
 ('ECU','Independiente del Valle',2,0,'LDU Quito'),  # https://www.primicias.ec/deportes/ligapro/independiente-del-valle/envivo-idv-liga-quito-fecha5-primer-hexagonal-resultado-ver-partido-tv-136089/
 ('ITA','Juventus',2,0,'Napoli'),  # https://futboltotal.futbol/partido/juventus-vs-napoli-serie-a-2026-11-01
 ('FRA','Marseille',2,0,'Toulouse'),  # https://futboltotal.futbol/partido/marseille-vs-toulouse-ligue-1-2026-11-01
 ('ESP','Athletic Club',2,1,'Real Sociedad'),  # https://futboltotal.futbol/partido/athletic-club-vs-real-sociedad-laliga-1570433
 ('POR','Sporting Braga',3,0,'Famalicao'),  # https://futboltotal.futbol/partido/sc-braga-vs-famalicao-primeira-liga-2026-11-01
 ('PER','Atlético Grau',1,3,'Universitario'),  # https://depor.com/resultados/2026-11-01/
 ('USA','Vancouver',5,1,'Seattle'),  # https://futboltotal.futbol/partido/vancouver-whitecaps-vs-seattle-sounders-mls-2026-11-01
 ('ECU','Guayaquil City',0,0,'Libertad'),  # https://www.primicias.ec/deportes/ligapro/guayaquil-city/envivo-libertadfc-fecha5-cuadrangular-resultado-ver-partido-tv-136097/
 ('COL','Deportivo Cali',2,0,'Boyacá Chicó'),  # https://depor.com/resultados/2026-11-01/
 ('ARG','Belgrano',2,2,'Barracas Central'),  # https://gidstats.com/es/futbol/argentina/2026-11-01-1493213-belgrano-cordoba-barracas-central/
 ('ARG','Newells Old Boys',1,1,'Union Santa Fe'),  # https://gidstats.com/es/futbol/argentina/2026-11-01-1493222-newells-old-boys-union-santa-fe/
 ('USA','Atlanta United',3,1,'Toronto'),  # https://futboltotal.futbol/partido/atlanta-united-fc-vs-toronto-fc-mls-2026-11-01
 ('USA','Nashville SC',3,2,'New York RB'),  # https://gidstats.com/football/mls/2026-11-01-1490586-nashville-sc-vs-new-york-red-bulls/
 ('MEX','Santos Laguna',1,0,'Necaxa'),  # https://www.clubsantos.mx/en/matches/temporada-2026-2027-1-liga-bbva-mx-15-santos-laguna-vs-necaxa-2641306
 ('COL','Independiente Medellín',2,1,'Alianza (ex Alianza Petrolera)'),  # https://depor.com/resultados/2026-11-01/
 ('ARG','Lanus',1,1,'Gimnasia Mendoza'),  # https://africa.espn.com/football/match/_/gameId/401841651/gimnasia-mendoza-lanus
 ('USA','New England',1,2,'Inter Miami'),  # https://www.thescore.com/mls/event/93411
 ('MEX','Cruz Azul',2,1,'Leon'),  # https://gidstats.com/football/liga-mx/2026-11-01-1551028-cruz-azul-vs-leon/
 ('USA','Los Angeles FC',1,3,'Minnesota United'),  # https://www.thescore.com/mls/event/93413
 ('USA','Portland',3,1,'Houston Dynamo'),  # https://gidstats.com/football/mls/2026-11-01-1490599-portland-timbers-vs-houston-dynamo/
]
for _lg,_a,_ga,_gb,_b in DOM01:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización mar 3-nov-2026 (chat con Marco, 09:4x ECU; la rutina diaria de hoy no terminó): partidos del LUNES 2-nov (data/2026-11-02/auditoria.json, 20/20 terminados, cada uno con su fuente). Local en casa, visitante fuera. Corte nuevo: lun 2-nov-2026 final.
LUN02=[
 ('PER','Sport Huancayo',2,0,'Melgar'),  # https://www.infobae.com/peru/deportes/2026/11/02/melgar-vs-sport-huancayo-en-vivo-hoy-minuto-a-minuto-partido-fecha-15-torneo-clausura-liga-1-2026-goles-resumen-resultado/
 ('ITA','Sassuolo',2,4,'Fiorentina'),  # https://futboltotal.futbol/partido/sassuolo-vs-fiorentina-serie-a-2026-11-02
 ('PER','UTC',2,3,'Deportivo Garcilaso'),  # https://elcomercio.pe/deporte-total/futbol-peruano/utc-cajamarca-vs-deportivo-garcilaso-en-vivo-hora-y-donde-ver-la-fecha-15-del-torneo-clausura-l1max-l1play-resumen-y-goles-tdpe-noticia/
 ('ITA','Atalanta',0,3,'Parma'),  # https://futboltotal.futbol/partido/atalanta-vs-parma-serie-a-2026-11-02
 ('FRA','Lorient',0,2,'Brest'),  # https://gidstats.com/es/futbol/ligue-1/2026-11-02-1552803-lorient-stade-brestois-29/
 ('ENG','Newcastle United',0,1,'Everton'),  # https://www.thescore.com/epl/event/98345
 ('ESP','Deportivo La Coruna',2,1,'Osasuna'),  # https://futboltotal.futbol/partido/deportivo-la-coruna-vs-ca-osasuna-laliga-1570436
 ('POR','Benfica',1,0,'Alverca'),  # https://futboltotal.futbol/partido/benfica-vs-alverca-primeira-liga-2026-11-02
 ('POR','Gil Vicente',0,0,'Guimaraes'),  # https://www.sporttv.pt/noticias/859920/gil-vicente-e-vitoria-nao-saem-do-nulo
 ('ECU','Orense',1,1,'Técnico Universitario'),  # https://www.primicias.ec/deportes/ligapro/orense/envivo-tecnico-universitario-fecha5-hexagonal-descenso-ver-resultado-partido-tv-136100/
 ('PER','Sporting Cristal',5,0,'FC Cajamarca'),  # https://larepublica.pe/deportes/2026/11/02/en-vivo-sporting-cristal-vs-fc-cajamarca-hoy-a-que-hora-y-donde-ver-partido-por-el-torneo-clausura-de-la-liga-1-2026-96750
 ('CHI','D. Limache',2,0,'Audax Italiano'),  # https://www.lanacion.com.ar/deportes/canchallena/deportes-limache-vencio-2-0-a-audax-italiano-por-la-primera-division-chile-2026-nid02112026/
 ('COL','Águilas Doradas',1,0,'Fortaleza'),  # https://www.futbolred.com/futbol-colombiano/liga-betplay/aguilas-doradas-supera-a-fortaleza-fc-1-0-en-medellin-con-gol-de-ricaurte-274755
 ('ARG','Defensa y Justicia',1,1,'Independiente'),  # https://futboltotal.futbol/partido/defensa-y-justicia-vs-independiente-liga-profesional-argentina-2026-11-02
 ('ARG','Platense',2,0,'Central Cordoba SdE'),  # https://futboltotal.futbol/partido/platense-vs-central-cordoba-de-santiago-liga-profesional-argentina-2026-11-02
 ('BRA','Bragantino',2,1,'Santos'),  # https://gidstats.com/football/brasileirao/2026-11-02-1492442-rb-bragantino-vs-santos/
 ('CHI','Concepcion',1,0,'Palestino'),  # https://www.espn.com/soccer/match/_/gameId/401850679/palestino-deportes-concepcion
 ('ARG','Atletico Tucuman',1,2,'Argentinos Juniors'),  # https://www.sporx.com/atletico-tucuman-argentinos-juniors-maci-canli-puan-durumu-5116083
 ('ARG','Independiente Rivadavia',3,1,'Banfield'),  # https://www.canal26.com/futbol/liga-profesional-de-futbol/independiente-riv-m-vs-banfield-en-vivo-hoy-resultado-goles-y-minuto-a-minuto-del-torneo-clausura-2026/
 ('COL','Bucaramanga',1,1,'Atlético Nacional'),  # https://futboltotal.futbol/partido/bucaramanga-vs-atletico-nacional-primera-a-2026-11-03
]
for _lg,_a,_ga,_gb,_b in LUN02:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización mié 4-nov-2026 (rutina diaria 05:2x ECU): partidos del MARTES 3-nov (data/2026-11-03/auditoria.json, 7/7 terminados, cada uno con su fuente). Local en casa, visitante fuera. Corte nuevo: mar 3-nov-2026 final.
# Champions League del 3-nov no se suma (copa, sin tabla de liga).
MAR03=[
 ('PER','Comerciantes Unidos',2,2,'ADT'),  # https://bolavip.com/pe/liga-1/tabla-de-posiciones-del-torneo-clausura-y-acumulado-2026-alianza-lima-vs-cienciano-comerciantes-unidos-vs-adt
 ('COL','Deportivo Pereira',1,3,'Tolima'),  # https://futboltotal.futbol/league/primera-a
 ('ECU','Mushuc Runa',2,3,'Manta'),  # https://www.eldiario.ec/deportes/manta-fc-vence-2-3-a-mushuc-runa-con-gol-agonico-de-penal-y-mantiene-vivas-sus-esperanzas-en-la-ligapro-03112026/
 ('BRA','Chapecoense',1,2,'Mirassol'),  # https://futboltotal.futbol/partido/chapecoense-sc-vs-mirassol-brasileirao-2026-11-03
 ('COL','Pasto',2,0,'Jaguares de Córdoba'),  # https://futboltotal.futbol/league/primera-a
 ('BRA','Internacional',1,0,'Coritiba'),  # https://futboltotal.futbol/partido/internacional-vs-coritiba-brasileirao-2026-11-04
 ('PER','Alianza Lima',1,0,'Cienciano'),  # https://www.infobae.com/peru/deportes/2026/11/03/alianza-lima-vs-cienciano-en-vivo-hoy-minuto-a-minuto-partido-matute-fecha-15-torneo-clausura-liga-1-2026-goles-resumen-resultado/
]
for _lg,_a,_ga,_gb,_b in MAR03:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización sáb 7-nov-2026 (chat con Marco, 08:2x ECU; la rutina diaria no publica desde el 4-nov): partidos del MIÉRCOLES 4-nov (data/2026-11-04/auditoria.json, 7/7 terminados, cada uno con su fuente). Pueden faltar otros partidos entre semana de COL/PER/ECU del 4 al 6-nov. Corte nuevo: mié 4-nov-2026 final.
MIE04=[
 ('BRA','Athletico-PR',1,3,'Vasco da Gama'),  # https://valorfinal.com.br/brasileirao/resultados
 ('BRA','Flamengo',3,1,'Grêmio'),  # https://futboltotal.futbol/partido/flamengo-vs-gremio-campeonato-brasileno-de-serie-a-2026-11-04
 ('COL','Cúcuta',1,0,'Santa Fe'),  # https://www.futbolred.com/futbol-colombiano/liga-betplay/cucuta-vence-1-0-a-santa-fe-con-gol-de-berdugo-en-el-general-santander-274896
 ('BRA','Botafogo',1,0,'Atletico MG'),  # https://valorfinal.com.br/brasileirao/resultados
 ('BRA','São Paulo',0,0,'Corinthians'),  # https://valorfinal.com.br/brasileirao/resultados
 ('COL','Millonarios',0,0,'América de Cali'),  # https://www.infobae.com/colombia/deportes/2026/11/04/millonarios-fc-vs-america-de-cali-en-vivo-hoy-siga-aqui-el-partido-que-cierra-la-fecha-17-de-la-liga-betplay-2026-ii-en-el-estadio-el-campin/
 ('PER','Universitario',2,2,'Sport Boys'),  # https://oddslot.com/es/futbol/partido/primera-divisi%C3%B3n/universitario/sport-boys/5-nov-2026/
]
for _lg,_a,_ga,_gb,_b in MIE04:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización sáb 14-nov-2026 (rutina diaria 05:2x ECU): COL — pendiente de la fecha 14 (Nacional–Pasto), fecha 18 completa (10/10) y fecha 19 jue 12 / vie 13 (3/10). Local en casa, visitante fuera. Corte nuevo COL: vie 13-nov-2026 final.
# Control externo: futbol24 (Colombia Primera A 2026 Finalización, 182 partidos, 257 goles locales y 199 visitantes) y Fox Sports (tabla Finalización al 8-nov). Otras ligas sin cambios (fecha FIFA).
SAB14=[
 ('COL','Atlético Nacional',3,0,'Pasto'),  # fecha 14 · https://www.winsports.co/futbol-colombiano/noticias/en-vivo-nacional-vs-pasto-minuto-a-minuto-y-goles-fecha-14-472614
 ('COL','Alianza (ex Alianza Petrolera)',1,2,'Llaneros'),  # fecha 18 · https://www.winsports.co/futbol-colombiano/liga-dimayor/resultados
 ('COL','Tolima',2,1,'Millonarios'),  # fecha 18 · idem
 ('COL','Jaguares de Córdoba',0,4,'Bucaramanga'),  # fecha 18 · idem
 ('COL','Santa Fe',5,0,'Pasto'),  # fecha 18 · idem
 ('COL','América de Cali',0,0,'Deportivo Cali'),  # fecha 18 · idem
 ('COL','Atlético Nacional',4,3,'Deportivo Pereira'),  # fecha 18 · idem
 ('COL','Once Caldas',1,0,'Águilas Doradas'),  # fecha 18 · idem
 ('COL','Fortaleza',0,3,'Independiente Medellín'),  # fecha 18 · https://www.winsports.co/futbol-colombiano/liga-dimayor/partidos/2026-clausura-fecha-18-fortaleza-vs-independiente-medellin
 ('COL','Boyacá Chicó',2,1,'Internacional de Bogotá (ex La Equidad)'),  # fecha 18 · https://www.winsports.co/futbol-colombiano/liga-dimayor/partidos/2026-clausura-fecha-18-boyaca-chico-vs-inter-bogota
 ('COL','Junior',2,0,'Cúcuta'),  # fecha 18 (lun 9-nov) · https://www.noticiasrcn.com/deportes/cucuta-no-pudo-con-junior-y-quedo-eliminado-de-la-liga-betplay-1080350
 ('COL','Pasto',0,1,'Junior'),  # fecha 19 (jue 12) · https://www.winsports.co/futbol-colombiano/noticias/en-vivo-pasto-vs-junior-minuto-a-minuto-y-goles-fecha-19-478225
 ('COL','Llaneros',0,0,'Boyacá Chicó'),  # fecha 19 (jue 12) · https://www.winsports.co/futbol-colombiano/noticias/boyaca-chico-resistio-y-saco-un-empate-ante-llaneros-en-villavicencio-478265
 ('COL','Internacional de Bogotá (ex La Equidad)',0,2,'Santa Fe'),  # fecha 19 (vie 13) · https://www.futbolred.com/futbol-colombiano/liga-betplay/santa-fe-vencio-2-0-a-internacional-de-bogota-goles-resumen-y-posiciones-en-fecha-19-275232
]
for _lg,_a,_ga,_gb,_b in SAB14:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización dom 15-nov-2026 (rutina diaria 05:2x ECU): PER — fecha 16 del Clausura completa (vie 6 a dom 8-nov, 9/9). Local en casa, visitante fuera.
# Fuentes: https://www.futbolperuano.com/liga-1/clausura/resultados (fecha 16) y control con Depor (resultados + tabla del Clausura tras la fecha 16: PJ 16 y GF/GC por equipo coinciden con casa+fuera):
# https://depor.com/futbol-peruano/descentralizado/tabla-de-posiciones-liga-1-peru-2026-en-vivo-hoy-partidos-y-resultados-de-fecha-16-del-torneo-clausura-2026-sporting-cristal-universitario-de-deportes-sport-huancayo-alianza-lima-noticia/
DOM15=[
 ('PER','Atlético Grau',3,0,'Cusco FC'),
 ('PER','ADT',1,1,'Sporting Cristal'),
 ('PER','FC Cajamarca',2,0,'Alianza Atlético'),
 ('PER','Melgar',2,1,'Juan Pablo II'),
 ('PER','Cienciano',1,2,'Sport Huancayo'),
 ('PER','Los Chankas',1,1,'Alianza Lima'),
 ('PER','Sport Boys',0,0,'UTC'),
 ('PER','Deportivo Garcilaso',0,0,'Comerciantes Unidos'),
 ('PER','Universitario',2,2,'CD Moquegua'),
]
for _lg,_a,_ga,_gb,_b in DOM15:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización mié 18-nov-2026 (rutina diaria 05:2x ECU) =====
# BRA: tabla casa/fuera COMPLETA reemplazada por ValorFinal "tabelas-por-recorte" (lectura 18/11/2026 05:30 ECU: corte tras la 34ª rodada + 1 jogo de la 35ª, Mirassol–Atlético MG; fotografia 2026.R34.45268f16-341; datos football-data.org, CC BY 4.0)
# https://valorfinal.com.br/brasileirao/tabelas-por-recorte · control: PJ 341=341, GF casa 522 = GC fuera 522, GC casa 386 = GF fuera 386. (La base anterior tenía 336 PJ: faltaban 5 partidos atrasados.)
L['BRA']=dict(casa={'Palmeiras': (17, 36, 11), 'Flamengo': (17, 35, 13), 'Fluminense': (17, 31, 17), 'Atletico MG': (17, 27, 18), 'Cruzeiro': (17, 30, 18), 'São Paulo': (17, 25, 13), 'Vitória': (17, 23, 16), 'Athletico-PR': (17, 28, 18), 'Bragantino': (17, 29, 18), 'Bahia': (17, 26, 19), 'Grêmio': (17, 27, 21), 'Mirassol': (18, 24, 22), 'Vasco da Gama': (17, 25, 24), 'Botafogo': (17, 27, 22), 'Santos': (17, 23, 21), 'Internacional': (17, 22, 17), 'Coritiba': (17, 22, 21), 'Corinthians': (17, 18, 17), 'Remo': (17, 22, 22), 'Chapecoense': (17, 22, 38)},
 fuera={'Flamengo': (17, 36, 16), 'Palmeiras': (17, 26, 12), 'Cruzeiro': (17, 25, 30), 'Bahia': (17, 24, 26), 'Santos': (17, 27, 28), 'Athletico-PR': (17, 23, 25), 'Coritiba': (17, 18, 30), 'Fluminense': (17, 24, 25), 'Vasco da Gama': (17, 20, 26), 'Bragantino': (17, 15, 21), 'Atletico MG': (18, 17, 22), 'Botafogo': (17, 19, 31), 'Corinthians': (17, 18, 25), 'Internacional': (17, 16, 25), 'Mirassol': (17, 15, 26), 'São Paulo': (17, 14, 26), 'Remo': (17, 15, 35), 'Grêmio': (17, 11, 26), 'Chapecoense': (17, 11, 32), 'Vitória': (17, 12, 35)})
# PER: fecha 17 del Clausura, 5 partidos jugados (15 y 16-nov); pendientes: Alianza Atlético–Melgar (hoy), Alianza Lima–FC Cajamarca, Sporting Cristal–Cienciano, Sport Huancayo–Universitario.
# Fuente: Depor, resultados y tabla del Clausura tras la fecha 17 (16 de 18 equipos coinciden en PJ/GF/GC con casa+fuera; UTC y Los Chankas difieren en la tabla de Depor —UTC 5-3 vs "5-2" en el texto—, no afecta a los equipos de hoy):
# https://depor.com/futbol-peruano/descentralizado/tabla-de-posiciones-liga-1-peru-2026-en-vivo-hoy-partidos-y-resultados-de-fecha-17-del-torneo-clausura-2026-sporting-cristal-universitario-de-deportes-sport-huancayo-alianza-lima-noticia/
MIE18=[
 ('PER','Comerciantes Unidos',3,3,'Sport Boys'),
 ('PER','Juan Pablo II',2,2,'Deportivo Garcilaso'),
 ('PER','UTC',5,3,'Los Chankas'),
 ('PER','Cusco FC',2,2,'ADT'),
 ('PER','CD Moquegua',2,1,'Atlético Grau'),
]
for _lg,_a,_ga,_gb,_b in MIE18:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# ===== Actualización sáb 21-nov-2026 (rutina diaria 05:2x ECU; tras la fecha FIFA) =====
# SoccerSTATS no accesible desde la rutina (proxy 403 / permiso caducado) → fuentes alternativas abiertas, con control de sumas en cada liga.
# Corte: todo lo jugado hasta el vie 20-nov-2026. Tablas COMPLETAS reemplazadas para ENG, ESP, ITA, GER, FRA, NED, MEX, USA, ARG, ECU.
# ENG: Sports Mole https://www.sportsmole.co.uk/football/Premier-League/table.html (2026-27, 100 PJ, J1-J10)
L['ENG']=dict(casa={'Arsenal':(5,10,2),'Brighton':(5,15,1),'Manchester City':(5,11,7),'Brentford':(5,10,3),'Chelsea':(5,13,8),'Everton':(5,8,5),'Leeds United':(5,7,3),'Bournemouth':(5,7,4),'Hull City':(5,7,5),'Tottenham':(5,7,6),'Ipswich Town':(5,6,7),'Sunderland':(5,2,4),'Coventry City':(5,7,9),'Aston Villa':(5,6,7),'Newcastle':(5,6,7),'Fulham':(5,7,8),'Manchester United':(5,10,11),'Liverpool':(5,4,6),'Nottingham Forest':(5,3,4),'Crystal Palace':(5,7,13)},
 fuera={'Liverpool':(5,10,4),'Arsenal':(5,5,3),'Brighton':(5,11,6),'Manchester City':(5,10,6),'Aston Villa':(5,8,10),'Bournemouth':(5,9,10),'Newcastle':(5,7,9),'Everton':(5,4,5),'Chelsea':(5,6,8),'Fulham':(5,3,4),'Leeds United':(5,3,5),'Tottenham':(5,3,5),'Nottingham Forest':(5,6,9),'Brentford':(5,6,8),'Hull City':(5,4,6),'Ipswich Town':(5,9,13),'Crystal Palace':(5,3,11),'Manchester United':(5,4,8),'Coventry City':(5,3,10),'Sunderland':(5,6,13)})
# ESP: Sports Mole https://www.sportsmole.co.uk/football/La-Liga/table.html (2026-27, 120 PJ; casa+fuera = tabla general en los 20 equipos)
L['ESP']=dict(casa={'Barcelona':(6,24,7),'Real Madrid':(5,17,3),'Real Betis':(6,12,8),'Atlético de Madrid':(6,12,5),'Real Sociedad':(6,8,7),'Getafe':(6,8,4),'Athletic Club':(7,11,6),'Racing de Santander':(6,11,11),'Alavés':(6,11,6),'Rayo Vallecano':(5,9,7),'Sevilla':(6,7,7),'Celta de Vigo':(7,9,6),'Deportivo La Coruña':(6,8,6),'Osasuna':(6,5,4),'Villarreal':(6,8,7),'Levante':(5,13,12),'Espanyol':(6,6,7),'Málaga':(6,6,12),'Valencia':(7,3,14),'Elche':(6,4,14)},
 fuera={'Barcelona':(6,24,6),'Real Madrid':(7,14,7),'Atlético de Madrid':(6,11,5),'Real Betis':(6,8,7),'Espanyol':(7,8,7),'Elche':(6,10,6),'Real Sociedad':(6,13,13),'Villarreal':(6,9,8),'Sevilla':(6,10,12),'Valencia':(5,5,6),'Deportivo La Coruña':(6,7,8),'Athletic Club':(5,4,6),'Celta de Vigo':(5,1,4),'Levante':(7,3,9),'Alavés':(6,4,11),'Osasuna':(6,7,19),'Racing de Santander':(6,6,19),'Rayo Vallecano':(6,6,14),'Málaga':(6,3,11),'Getafe':(6,0,14)})
# ITA: SoccerNews https://www.soccernews.com/soccer-stats/serie-a/league-table/2026/ (2026/27, 110 PJ, J1-J11; casa+fuera = total; contraste parcial apwin/futbol24)
L['ITA']=dict(casa={'Inter':(6,19,7),'Roma':(6,17,5),'Frosinone':(6,16,6),'Lazio':(5,10,5),'AC Milan':(5,13,7),'Como':(4,5,1),'Juventus':(5,7,4),'Atalanta':(6,11,11),'Genoa':(7,8,10),'Napoli':(5,9,6),'Cagliari':(5,3,4),'Torino':(6,8,11),'Sassuolo':(5,10,14),'Monza':(5,9,9),'Venezia':(6,5,11),'Bologna':(5,6,8),'Parma':(6,4,8),'Fiorentina':(6,7,13),'Lecce':(5,5,12),'Udinese':(6,4,14)},
 fuera={'Lazio':(6,15,4),'Como':(7,13,9),'AC Milan':(6,10,6),'Bologna':(6,10,6),'Roma':(5,14,5),'Inter':(5,9,6),'Cagliari':(6,7,11),'Juventus':(6,8,8),'Napoli':(6,9,8),'Torino':(5,7,6),'Lecce':(6,7,10),'Fiorentina':(5,10,12),'Frosinone':(5,8,9),'Udinese':(5,8,11),'Atalanta':(5,6,9),'Genoa':(4,3,6),'Parma':(5,5,9),'Monza':(6,8,16),'Sassuolo':(6,6,15),'Venezia':(5,3,10)})
# GER: SoccerNews + Sports Mole https://www.sportsmole.co.uk/football/Bundesliga/table.html (coinciden cifra a cifra; 2026/27, 81 PJ, J1-J9)
L['GER']=dict(casa={'RB Leipzig':(5,23,2),'Borussia Dortmund':(5,10,3),'Freiburg':(5,14,5),'Bayern Munich':(4,20,4),'Werder Bremen':(4,10,5),'Bayer Leverkusen':(4,10,5),'Elversberg':(4,12,8),'Hoffenheim':(5,11,8),'Hamburger SV':(4,6,7),'FC Koln':(5,7,6),'Eintracht Frankfurt':(4,7,7),'Paderborn':(5,6,6),'Augsburg':(5,9,7),'VfB Stuttgart':(4,7,5),'Union Berlin':(5,6,7),'Schalke 04':(4,0,3),'Borussia Monchengladbach':(4,7,10),'Mainz':(5,7,12)},
 fuera={'Bayern Munich':(5,9,5),'Mainz':(4,11,7),'Borussia Dortmund':(4,6,4),'Freiburg':(4,6,5),'Bayer Leverkusen':(5,10,12),'VfB Stuttgart':(5,8,10),'Werder Bremen':(5,7,10),'Eintracht Frankfurt':(5,8,13),'Schalke 04':(5,5,8),'Elversberg':(5,5,10),'Augsburg':(4,11,13),'Paderborn':(4,2,5),'Hoffenheim':(4,5,9),'RB Leipzig':(4,4,11),'Hamburger SV':(5,4,13),'Borussia Monchengladbach':(5,5,15),'FC Koln':(4,3,8),'Union Berlin':(4,1,14)})
# FRA: Sports Mole https://www.sportsmole.co.uk/football/Ligue-1/table.html (J1-J10) + Troyes 3-1 Le Havre (vie 20-nov, t-online.de); 91 PJ, totales = sportschau.de
L['FRA']=dict(casa={'Paris Saint-Germain':(4,7,3),'Lille':(5,7,3),'Paris FC':(5,12,5),'Marseille':(5,13,8),'Lyon':(5,12,3),'Nice':(5,10,5),'Monaco':(4,7,4),'Rennes':(6,14,7),'Brest':(5,10,6),'Lorient':(5,5,6),'Lens':(5,10,7),'Toulouse':(5,6,6),'Strasbourg':(4,9,6),'Auxerre':(5,5,6),'Le Mans':(5,7,9),'Angers':(6,5,11),'Troyes':(6,8,12),'Le Havre':(6,3,13)},
 fuera={'Paris Saint-Germain':(6,15,7),'Lille':(5,7,4),'Paris FC':(5,5,5),'Marseille':(5,9,6),'Lyon':(5,3,6),'Nice':(5,5,7),'Monaco':(6,6,7),'Rennes':(4,7,14),'Brest':(5,8,6),'Lorient':(5,4,2),'Lens':(5,7,8),'Toulouse':(5,9,8),'Strasbourg':(6,9,16),'Auxerre':(5,8,18),'Le Mans':(5,5,10),'Angers':(4,4,8),'Troyes':(5,2,6),'Le Havre':(5,7,12)})
# NED: SoccerNews https://www.soccernews.com/soccer-stats/eredivisie/league-table/2026/ (2026/27, 108 PJ, J1-J12; totales = sportschau.de)
L['NED']=dict(casa={'PSV':(6,21,5),'Feyenoord':(5,12,5),'Ajax':(6,12,9),'Twente':(6,12,7),'AZ':(6,13,8),'Heerenveen':(7,13,8),'Fortuna Sittard':(6,8,11),'Go Ahead Eagles':(5,14,8),'Groningen':(6,13,14),'Cambuur':(7,14,20),'NEC':(6,9,12),'Sparta Rotterdam':(6,9,14),'PEC Zwolle':(6,6,14),'FC Utrecht':(6,11,18),'Excelsior':(6,5,20),'Telstar':(6,12,17),'ADO Den Haag':(6,11,13),'Willem II':(6,5,17)},
 fuera={'PSV':(6,19,10),'Feyenoord':(7,24,12),'Ajax':(6,20,6),'Twente':(6,18,5),'AZ':(6,11,8),'Heerenveen':(5,11,8),'Fortuna Sittard':(6,12,9),'Go Ahead Eagles':(7,10,19),'Groningen':(6,16,14),'Cambuur':(5,11,7),'NEC':(6,11,9),'Sparta Rotterdam':(6,12,15),'PEC Zwolle':(6,7,10),'FC Utrecht':(6,10,16),'Excelsior':(6,11,9),'Telstar':(6,6,8),'ADO Den Haag':(6,5,12),'Willem II':(6,6,23)})
# MEX: Fútbol Total https://futboltotal.futbol/league/liga-mx/clasificacion (Apertura 2026, J1-J16, 144 PJ) + León desde ESPN (resultados del Apertura)
L['MEX']=dict(casa={'Santos Laguna':(8,11,3),'Tijuana':(8,14,7),'Cruz Azul':(8,19,13),'Guadalajara':(8,15,9),'Toluca':(8,22,11),'Monterrey':(8,16,11),'América':(8,15,8),'Tigres UANL':(7,11,10),'Necaxa':(9,10,15),'Atlas':(9,13,21),'Pumas UNAM':(8,12,14),'Atlético San Luis':(9,9,13),'Querétaro':(8,8,12),'Juárez':(8,8,13),'Pachuca':(7,13,13),'Puebla':(7,8,12),'Atlante':(8,7,12),'León':(8,14,11)},
 fuera={'Atlas':(7,14,9),'América':(8,23,15),'Pachuca':(9,16,7),'Cruz Azul':(8,18,13),'Guadalajara':(8,11,6),'Toluca':(8,13,10),'Pumas UNAM':(8,12,12),'Puebla':(9,11,11),'Querétaro':(8,10,12),'Atlético San Luis':(7,10,11),'Monterrey':(8,11,14),'Santos Laguna':(8,12,17),'Atlante':(8,9,14),'Tijuana':(8,11,15),'Tigres UANL':(9,6,15),'Juárez':(8,5,21),'Necaxa':(7,7,13),'León':(8,9,10)})
# USA: Sports Mole https://www.sportsmole.co.uk/football/mls/table.html (MLS 2026, temporada regular completa, 510 PJ; totales = betinf.com)
L['USA']=dict(casa={'Nashville SC':(17,48,14),'Vancouver Whitecaps':(17,44,16),'New England Revolution':(17,31,20),'Charlotte FC':(17,37,16),'Colorado Rapids':(17,31,19),'Orlando City':(17,33,22),'Real Salt Lake':(17,33,22),'FC Dallas':(17,32,23),'Los Angeles FC':(17,32,18),'St Louis City':(17,36,23),'Portland Timbers':(17,37,28),'FC Cincinnati':(17,39,32),'Philadelphia Union':(17,32,19),'Columbus Crew':(17,29,19),'Chicago Fire':(17,33,25),'Houston Dynamo':(17,19,15),'Seattle Sounders':(17,26,23),'Inter Miami':(17,46,31),'LA Galaxy':(17,26,21),'Toronto FC':(17,36,33),'San Jose Earthquakes':(17,30,26),'NY Red Bulls':(17,27,29),'San Diego FC':(17,37,30),'Minnesota United':(17,25,22),'NYC FC':(17,30,24),'DC United':(17,20,29),'Austin FC':(17,22,25),'CF Montreal':(17,19,25),'Atlanta United':(17,26,33),'Sporting Kansas City':(17,24,35)},
 fuera={'Nashville SC':(17,23,11),'Vancouver Whitecaps':(17,30,18),'New England Revolution':(17,24,27),'Charlotte FC':(17,29,35),'Colorado Rapids':(17,16,31),'Orlando City':(17,30,56),'Real Salt Lake':(17,20,30),'FC Dallas':(17,30,28),'Los Angeles FC':(17,20,22),'St Louis City':(17,23,25),'Portland Timbers':(17,25,33),'FC Cincinnati':(17,28,43),'Philadelphia Union':(17,34,33),'Columbus Crew':(17,30,33),'Chicago Fire':(17,31,29),'Houston Dynamo':(17,24,28),'Seattle Sounders':(17,18,23),'Inter Miami':(17,34,28),'LA Galaxy':(17,24,36),'Toronto FC':(17,16,34),'San Jose Earthquakes':(17,27,25),'NY Red Bulls':(17,21,33),'San Diego FC':(17,20,33),'Minnesota United':(17,31,36),'NYC FC':(17,19,21),'DC United':(17,19,32),'Austin FC':(17,20,40),'CF Montreal':(17,18,44),'Atlanta United':(17,17,27),'Sporting Kansas City':(17,16,46)})
# ARG: la tabla del Clausura armada desde Wikipedia (240 PJ) NO pasó el control (GF casa 299 ≠ GC fuera 295) → descartada; se mantiene la tabla previa verificada (225 PJ, corte anterior).
# ECU: LigaPro 2026 completa (fase regular 240 + fase final 48 = 288 PJ): matriz Wikipedia 2026_LigaPro_Serie_A + soccerstats en-gb homeaway (fase final a la fecha 5) + primicias.ec / elmercurio.com.ec / eluniverso (fechas 6 y 7)
L['ECU']=dict(casa={'Independiente del Valle':(19,40,17),'Macará':(18,29,16),'Aucas':(19,23,27),'LDU Quito':(18,18,15),'Universidad Católica':(17,38,17),'Barcelona SC':(17,24,12),'Libertad':(18,27,16),'Guayaquil City':(18,20,16),'Leones del Norte':(18,24,18),'Emelec':(18,18,18),'Deportivo Cuenca':(18,20,20),'Mushuc Runa':(18,21,19),'Orense':(18,28,23),'Delfín':(18,20,15),'Técnico Universitario':(18,23,24),'Manta':(18,10,17)},
 fuera={'Independiente del Valle':(17,41,21),'Macará':(19,24,21),'Aucas':(17,17,15),'LDU Quito':(18,20,17),'Universidad Católica':(19,18,18),'Barcelona SC':(18,15,20),'Libertad':(18,16,24),'Guayaquil City':(18,19,28),'Leones del Norte':(18,16,23),'Emelec':(18,14,25),'Deportivo Cuenca':(18,13,22),'Mushuc Runa':(18,22,31),'Orense':(18,15,30),'Delfín':(18,11,28),'Técnico Universitario':(18,12,25),'Manta':(18,17,35)})
# BRA: + rodada 35 (mié 18 y jue 19-nov), cada uno con su fuente. Corte BRA: 35ª rodada completa (351 PJ).
# PER: + Alianza Atlético 1-1 Melgar (mié 18-nov). Pendientes de la fecha 17: Alianza Lima–FC Cajamarca (hoy), Sporting Cristal–Cienciano, Sport Huancayo–Universitario.
SAB21=[
 ('PER','Alianza Atlético',1,1,'Melgar'),  # https://diariocorreo.pe/deportes/melgar-empata-1-1-con-alianza-atletico-de-sullana-noticia/
 ('BRA','Coritiba',0,1,'Santos'),  # https://espndeportes.espn.com/futbol/partido/_/juegoId/401841315/santos-coritiba
 ('BRA','Remo',2,0,'Chapecoense'),  # https://www.lanacion.com.ar/deportes/canchallena/remo-vencio-2-0-a-chapecoense-por-el-brasileirao-serie-a-2026-nid18112026/
 ('BRA','Flamengo',2,1,'Athletico-PR'),  # https://m.imirante.com/esporte/brasil/2026/11/18/flamengo-bate-athletico-pr-pode-campeao-sabado
 ('BRA','Cruzeiro',2,1,'Palmeiras'),  # https://m.imirante.com/esporte/brasil/2026/11/18/cruzeiro-vence-complica-palmeiras-briga-titulo
 ('BRA','Corinthians',4,0,'Botafogo'),  # https://espndeportes.espn.com/futbol/partido/_/juegoId/401841316/botafogo-corinthians
 ('BRA','Grêmio',0,0,'Bahia'),  # https://espndeportes.espn.com/futbol/partido/_/juegoId/401841312/bahia-gremio
 ('BRA','Vasco da Gama',2,1,'Internacional'),  # https://espndeportes.espn.com/futbol/partido/_/juegoId/401841308/internacional-vasco-da-gama
 ('BRA','Vitória',2,1,'Bragantino'),  # https://imirante.com/esporte/brasil/2026/11/19/vitoria-bate-bragantino-respira-luta-contra-z4
 ('BRA','São Paulo',0,1,'Fluminense'),  # https://imirante.com/esporte/brasil/2026/11/19/fluminense-derrota-paulo-consolida-g4
]
for _lg,_a,_ga,_gb,_b in SAB21:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)
# ARG, COL y CHI: se mantienen las tablas previas (COL corte vie 13-nov, 183 PJ: faltan 7 partidos de la fecha 19; CHI corte 2-nov, 202 PJ). Datos verificados pero con corte anterior: anotado en fuente_datos.

# DOM22 (rutina 22-nov-2026): se suman los partidos de liga del vie 20 y sáb 21-nov con fuente (auditoría del 21 + jornadas completas).
# ENG J11 (sin partido el viernes): sportschau.de · ESP J13: t-online.de / laliga.com · ITA J12 (sin viernes): fantacalcio.it / t-online.de
# GER J10: bundesliga.com/de/bundesliga/spieltag/2026-2027/10 · NED J13 (sin viernes): sporza.be · FRA J11 (Troyes–Le Havre ya estaba): sportschau.de / t-online.de
# BRA 36ª (3 del sábado): ibandce / ESPN · ECU fase final fecha 7 (vie+sáb): elcomercio / primicias / extra.ec · PER: diariocorreo · MEX J17 (vie+sáb): ESPN / Heraldo / ClaroSports
DOM22=[
 ('ENG','Manchester City',1,1,'Fulham'),('ENG','Aston Villa',0,0,'Sunderland'),('ENG','Bournemouth',2,0,'Nottingham Forest'),('ENG','Chelsea',1,4,'Leeds United'),('ENG','Coventry City',3,2,'Crystal Palace'),('ENG','Tottenham',2,0,'Ipswich Town'),('ENG','Newcastle',2,2,'Arsenal'),
 ('ESP','Athletic Club',0,1,'Espanyol'),('ESP','Alavés',3,1,'Deportivo La Coruña'),('ESP','Rayo Vallecano',0,1,'Valencia'),('ESP','Sevilla',1,1,'Real Betis'),('ESP','Real Madrid',2,1,'Celta de Vigo'),
 ('ITA','Como',2,0,'Cagliari'),('ITA','Lazio',3,0,'Lecce'),('ITA','Parma',1,5,'Roma'),('ITA','Napoli',1,0,'Torino'),
 ('GER','Bayern Munich',1,1,'FC Koln'),('GER','Bayer Leverkusen',4,0,'Paderborn'),('GER','Borussia Monchengladbach',0,1,'Borussia Dortmund'),('GER','Eintracht Frankfurt',1,0,'Hoffenheim'),('GER','Union Berlin',1,5,'RB Leipzig'),('GER','Elversberg',0,1,'Freiburg'),('GER','Schalke 04',0,0,'VfB Stuttgart'),
 ('NED','NEC',1,4,'PSV'),('NED','Feyenoord',2,3,'Excelsior'),('NED','FC Utrecht',2,3,'Cambuur'),('NED','Groningen',1,3,'Heerenveen'),('NED','Telstar',1,3,'PEC Zwolle'),
 ('FRA','Nice',2,3,'Paris Saint-Germain'),('FRA','Lille',0,1,'Lyon'),('FRA','Lens',1,1,'Toulouse'),('FRA','Strasbourg',0,1,'Brest'),('FRA','Monaco',1,1,'Auxerre'),
 ('BRA','Palmeiras',1,1,'Flamengo'),('BRA','Bahia',0,1,'Coritiba'),('BRA','Chapecoense',1,2,'Cruzeiro'),
 ('ECU','Independiente del Valle',0,1,'Macará'),('ECU','Técnico Universitario',2,0,'Deportivo Cuenca'),('ECU','Universidad Católica',0,1,'Barcelona SC'),
 ('PER','Alianza Lima',5,0,'FC Cajamarca'),
 ('MEX','Puebla',1,1,'Atlético San Luis'),('MEX','Juárez',3,3,'Atlas'),('MEX','Tijuana',1,0,'Atlante'),('MEX','Pachuca',2,0,'Toluca'),('MEX','Santos Laguna',1,2,'León'),('MEX','Pumas UNAM',0,2,'Monterrey'),('MEX','Tigres UANL',1,0,'América'),
]
for _lg,_a,_ga,_gb,_b in DOM22:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)
# ARG y CHI: se mantienen las tablas previas verificadas (ARG 225 PJ; CHI corte 2-nov, 202 PJ): datos con corte anterior, anotado en fuente_datos. COL sin partidos hoy.

# DOM23 (rutina 23-nov-2026): se suman los partidos de liga del domingo 22-nov con fuente (auditoría del 22).
# ENG: sportschau · ESP: fcbarcelona.es / t-online · ITA: fantacalcio / t-online · GER: bundesliga.com · FRA: orange.fr / ESPN · NED: sportschau / sportsmole
# BRA 36ª: canchallena / folhadecuritiba · ECU fecha 7: primicias / eluniverso · PER fecha 17: diariocorreo / ESPN · MEX J17: mediotiempo / clarosports
DOM23=[
 ('ENG','Hull City',2,0,'Brighton'),('ENG','Liverpool',4,0,'Manchester United'),
 ('ESP','Barcelona',3,2,'Villarreal'),('ESP','Racing de Santander',3,2,'Real Sociedad'),('ESP','Osasuna',1,0,'Málaga'),('ESP','Getafe',0,3,'Atlético de Madrid'),
 ('ITA','Juventus',4,0,'Venezia'),('ITA','Bologna',1,1,'Udinese'),('ITA','Sassuolo',0,2,'Genoa'),('ITA','AC Milan',5,1,'Frosinone'),('ITA','Atalanta',4,4,'Inter'),
 ('GER','Augsburg',3,1,'Mainz'),('GER','Werder Bremen',4,0,'Hamburger SV'),
 ('FRA','Paris FC',4,0,'Angers'),('FRA','Lorient',1,1,'Rennes'),('FRA','Marseille',2,3,'Le Mans'),
 ('NED','Twente',2,1,'Willem II'),('NED','Ajax',3,0,'ADO Den Haag'),('NED','Sparta Rotterdam',1,5,'AZ'),('NED','Go Ahead Eagles',0,1,'Fortuna Sittard'),
 ('BRA','Athletico-PR',4,2,'Remo'),('BRA','Fluminense',1,0,'Mirassol'),('BRA','Bragantino',1,0,'Vasco da Gama'),
 ('ECU','Manta',2,2,'Delfín'),('ECU','Orense',2,3,'Mushuc Runa'),('ECU','LDU Quito',0,1,'Aucas'),
 ('PER','Sporting Cristal',4,1,'Cienciano'),('PER','Sport Huancayo',4,1,'Universitario'),
 ('MEX','Guadalajara',1,0,'Cruz Azul'),('MEX','Querétaro',2,2,'Necaxa'),
]
for _lg,_a,_ga,_gb,_b in DOM23:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)
# ARG y CHI: se mantienen las tablas previas verificadas (ARG 225 PJ; CHI corte 2-nov). BOL, URU y PAR: sin tablas casa/fuera verificadas en el sistema.

# LUN23 (rutina 24-nov-2026): partidos de liga del lunes 23-nov (auditoría del 23) + COL completada.
# BRA 36ª (lun 23): internacional.com.br · gazetaesportiva.com · tmc.com.br
# COL fecha 19 (7 partidos del sáb 14-nov que faltaban): https://www.clarosports.com/colombia/liga-bet-play/ultima-fecha-de-la-liga-betplay-2026-ii-en-vivo-resultados-al-momento-y-como-se-juegan-los-cuadrangulares-hoy/ (6/7 confirmados en https://www.winsports.co/futbol-colombiano/noticias/asi-quedo-la-tabla-de-posiciones-de-la-liga-tras-la-fecha-19-478711)
# COL cuadrangulares fecha 1 (vie 20 y sáb 21-nov): winsports.co (minuto a minuto de cada partido). Con esto COL = 190/190 de todos contra todos + 4 de cuadrangulares.
# USA: se mantiene la temporada regular completa (510 PJ); los partidos de playoffs no se suman (mismo criterio que el 21/22/23-nov).
LUN23=[
 ('BRA','Internacional',2,5,'Vitória'),('BRA','Botafogo',1,1,'São Paulo'),('BRA','Santos',0,2,'Grêmio'),
 ('COL','Águilas Doradas',0,1,'Independiente Medellín'),('COL','Bucaramanga',0,0,'Fortaleza'),('COL','Atlético Nacional',1,1,'Once Caldas'),('COL','Cúcuta',2,0,'Jaguares de Córdoba'),('COL','Deportivo Cali',2,2,'Tolima'),('COL','Millonarios',2,0,'Alianza (ex Alianza Petrolera)'),('COL','Deportivo Pereira',0,2,'América de Cali'),
 ('COL','Independiente Medellín',1,0,'Santa Fe'),('COL','Bucaramanga',2,2,'América de Cali'),('COL','Deportivo Cali',0,0,'Millonarios'),('COL','Once Caldas',0,0,'Atlético Nacional'),
]
for _lg,_a,_ga,_gb,_b in LUN23:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# MAR24 (rutina 25-nov-2026): partidos de liga del martes 24-nov (auditoría del 24), cada uno con su fuente.
# BRA 37ª: https://www.espn.com/soccer/match/_/gameId/401841335 (Chapecoense 3-0 Palmeiras, FT) + gidstats
# COL cuadrangulares fecha 2: https://www.infobae.com/colombia/2026/11/24/millonarios-vs-atletico-bucaramanga-en-vivo-los-equipos-buscan-sus-primeros-tres-puntos-en-los-cuadrangulares-semifinales-de-la-liga-betplay/ (4-1) · https://www.noticiascaracol.com/golcaracol/futbol-colombiano/america-con-doblete-de-tomas-angel-gano-el-clasico-y-es-lider-de-su-grupo-2-1-sobre-cali-rg10 (2-1)
# USA: playoffs no se suman (mismo criterio).
MAR24=[
 ('BRA','Chapecoense',3,0,'Palmeiras'),
 ('COL','Millonarios',4,1,'Bucaramanga'),('COL','América de Cali',2,1,'Deportivo Cali'),
]
for _lg,_a,_ga,_gb,_b in MAR24:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# MIE25 (rutina 26-nov-2026): partidos de liga del miércoles 25-nov (auditoría del 25), cada uno con su fuente.
# BRA: https://gidstats.com/es/futbol/brasileirao/2026-11-25-1492461-atletico-mg-corinthians/ · https://www.cartacapital.com.br/esporte/com-um-a-menos-atletico-mg-empata-com-corinthians-na-arena-mrv/
# COL cuadrangulares fecha 2: https://www.eluniversal.com.co/deportes/2026/11/25/goleada-cardenal-en-el-campin-santa-fe-vence-a-once-caldas-y-se-mete-en-la-pelea-del-grupo-a/ · https://www.colombia.com/futbol/liga-colombiana/asi-termino-el-clasico-paisa-entre-nacional-y-medellin-614254
# ECU hexagonal (F1 aplazada): https://www.elfutbolero.com.ec/liga-pro-a/barcelona-sc/barcelona-sc-no-le-hizo-el-pasillo-de-campeon-a-independiente-del-valle-y-empato-1-1-20261126.html · https://www.extra.ec/noticia/deportes/barcelona-sc-independiente-valle-resultado-hexagonal-ligapro-2026-168944.html
# MEX (liguilla) y ARG (octavos del Clausura): no se suman, mismo criterio que playoffs MLS (tabla de fase regular).
MIE25=[
 ('BRA','Atletico MG',1,1,'Corinthians'),
 ('COL','Santa Fe',3,0,'Once Caldas'),('COL','Atlético Nacional',3,1,'Independiente Medellín'),
 ('ECU','Barcelona SC',1,1,'Independiente del Valle'),
]
for _lg,_a,_ga,_gb,_b in MIE25:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# JUE26 (rutina 27-nov-2026): partidos de liga del jueves 26-nov (auditoría del 26), con fuente.
# BRA 37ª: https://www.cnnbrasil.com.br/esportes/futebol/sao-paulo/em-despedida-melancolica-sao-paulo-sofre-mas-vence-o-remo-no-morumbis/ · https://sportbuzz.com.br/futebol/2026/11/26/sao-paulo-vence-o-remo-com-dois-gols-de-calleri-e-encerra-jejum/
# MEX (liguilla): no se suma (tabla de fase regular).
# POR: NO se suman los 12 partidos de J10/J11 (1-8 nov): al cruzarlos con la tabla general 2026/27 (98 PJ; 365scores + sportschau) la base de 86 PJ
#   no cuadra en varios equipos (Alverca, Benfica, Estoril, Famalicão, Gil Vicente, Guimarães, Moreirense, Nacional, Sporting, Rio Ave) → posible partido duplicado/faltante en la base.
#   Para el Marítimo–Nacional de hoy se usan las dos filas verificadas aparte con statarea.com (Liga Portugal 2026/2027): Marítimo casa (5,4,9) y Nacional fuera (5,4,9),
#   que no cambian con esos 12 partidos. Medias de liga de la base (1,31/1,35); futbol24 a 98 PJ da 1,27/1,37. Pendiente: reconstruir POR completa con tabla casa/fuera accesible.
# + partidos de liga europea del lunes 23-nov que no se habían sumado en LUN23 (detectado hoy por PJ: ENG 109/110, ESP 129/130, ITA 119/120), fuentes de la auditoría del 23:
#   ITA https://www.fantacalcio.it/serie-a/calendario/12/2026-27/monza-fiorentina/18071 · ENG https://www.espn.com/soccer/report/_/gameId/401879237 · ESP https://diariodealicante.net/levante-elche-empate-requena-revivo-goleadores/
JUE26=[
 ('BRA','São Paulo',3,1,'Remo'),
 ('ITA','Monza',3,0,'Fiorentina'),('ENG','Brentford',4,0,'Everton'),('ESP','Levante',1,1,'Elche'),
]
for _lg,_a,_ga,_gb,_b in JUE26:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# VIE27 (rutina 28-nov-2026): partidos de liga del viernes 27-nov (auditoría del 27), cada uno con dos fuentes en data/2026-11-27/auditoria.json.
# NED oogtv.nl · ECU foxsports/studiofutbol · GER news.de · ITA tuttosport · FRA footmercato · ENG espn 401879225 · ESP sportschau · BRA jovempan · COL infobae/espn.
# USA (playoffs) no se suma (tabla de fase regular). POR: se reemplaza la tabla completa (abajo) y luego se suma Marítimo 1-2 Nacional.
VIE27=[
 ('NED','Groningen',1,1,'Willem II'),('ECU','Delfín',0,3,'Orense'),('ECU','Deportivo Cuenca',3,0,'Manta'),
 ('GER','Werder Bremen',3,3,'Borussia Monchengladbach'),('ITA','Venezia',0,0,'Bologna'),('FRA','Brest',1,0,'Paris FC'),
 ('ENG','Nottingham Forest',3,2,'Chelsea'),('ESP','Levante',1,3,'Racing de Santander'),('BRA','Fluminense',0,1,'Cruzeiro'),
 ('COL','Deportivo Cali',1,1,'Bucaramanga'),('COL','Millonarios',0,0,'América de Cali'),
]
for _lg,_a,_ga,_gb,_b in VIE27:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# POR (rutina 28-nov-2026): tabla casa/fuera COMPLETA reemplazada (la base de 86 PJ no cuadraba, ver JUE26). Liga Portugal 2026/27 tras J11 (98 PJ; Estoril–Marítimo aplazado):
# https://thefishy.co.uk/leaguetable.php?table=37 ("Last result 08-Nov-2026") = https://www.sportsmole.co.uk/football/primeira-liga/table.html (coinciden cifra a cifra).
# Control: PJ 98=98, GF casa 124 = GC fuera 124, GC casa 134 = GF fuera 134. Marítimo casa (5,4,9) y Nacional fuera (5,4,9) coinciden con statarea (rutina del 27).
_POR=[('FC Porto',(5,13,2),(6,14,3)),('Benfica',(5,10,4),(6,20,6)),('Sporting CP',(6,12,7),(5,12,4)),('Santa Clara',(6,9,6),(5,7,2)),
 ('Arouca',(5,9,3),(6,4,5)),('Academico Viseu',(5,6,7),(6,9,6)),('Gil Vicente',(6,4,3),(5,6,5)),('Sporting Braga',(5,7,5),(6,6,6)),
 ('Moreirense',(5,7,9),(6,6,9)),('Famalicao',(5,4,7),(6,11,7)),('Alverca',(6,6,7),(5,8,8)),('Estrela Amadora',(6,8,12),(5,9,10)),
 ('Nacional',(6,7,10),(5,4,9)),('Guimaraes',(6,8,4),(5,3,8)),('Maritimo',(5,4,9),(5,5,12)),('Casa Pia',(5,1,15),(6,5,5)),
 ('Rio Ave',(6,6,16),(5,3,8)),('Estoril',(5,3,8),(5,2,11))]
L['POR']=dict(casa={k:c for k,c,f in _POR},fuera={k:f for k,c,f in _POR})
for _a,_ga,_gb,_b in [('Maritimo',1,2,'Nacional')]:  # vie 27-nov · https://observador.pt/2026/11/27/nacional-vence-em-casa-do-rival-maritimo-mais-de-14-anos-depois/
    _c=L['POR']['casa'][_a]; L['POR']['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L['POR']['fuera'][_b]; L['POR']['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)


# SAB28 (rutina 29-nov-2026): partidos de liga del sábado 28-nov (auditoría del 28), con dos fuentes en data/2026-11-28/auditoria.json.
# USA (playoffs), MEX (liguilla) y ARG (eliminatorias del Clausura): no se suman (tabla de fase regular). CHI: se mantiene la tabla con corte 2-nov (mismo criterio que rutinas previas).
SAB28=[
 ('ESP','Real Betis',0,1,'Rayo Vallecano'),  # https://www.foxsports.com/soccer/la-liga-betis-vs-rayo-vallecano-nov-29-2026-game-boxscore-909081
 ('ITA','Frosinone',3,0,'Parma'),  # https://www.fantacalcio.it/serie-a/calendario/13/2026-27/frosinone-parma/18077
 ('GER','Mainz',2,1,'Union Berlin'),  # https://www.bundesliga.com/de/bundesliga/spieltag/2026-2027/11
 ('GER','Hamburger SV',0,0,'Bayern Munich'),  # https://www.bundesliga.com/de/bundesliga/spieltag/2026-2027/11
 ('GER','FC Koln',5,0,'Elversberg'),  # https://www.bundesliga.com/de/bundesliga/spieltag/2026-2027/11
 ('GER','Paderborn',8,1,'Schalke 04'),  # https://www.bundesliga.com/de/bundesliga/spieltag/2026-2027/11
 ('ENG','Manchester United',0,4,'Brentford'),  # https://www.sportschau.de/live-und-ergebnisse/fussball/england-premier-league/ma12153499/manchester-united_brentford-fc/blitztabelle
 ('ENG','Leeds United',3,0,'Coventry City'),  # https://www.sportschau.de/live-und-ergebnisse/fussball/england-premier-league/ma12153496/leeds-united_coventry-city/blitztabelle
 ('ESP','Málaga',3,4,'Athletic Club'),  # https://www.sportschau.de/live-und-ergebnisse/fussball/spanien-primera-division/ma12188194/elche-cf_atletico-madrid/spiel-spiele-und-ergebnisse
 ('NED','Excelsior',1,0,'Telstar'),  # https://sporza.be/nl/sport/voetbal/~3338834/
 ('POR','Arouca',0,0,'Rio Ave'),  # https://www.ojogo.pt/futebol/artigo/rio-ave-empata-em-arouca-e-prolonga-serie-sem-vitorias-na-i-liga/18153350
 ('POR','Moreirense',0,2,'Santa Clara'),  # https://www.ojogo.pt/futebol/artigo/petit-para-o-santa-clara-sair-desta-posicao-tem-de-haver-muito-merito-dos-adversarios/18153374
 ('FRA','Angers',2,5,'Lens'),  # https://sports.orange.fr/football/ligue-1/calendrier-resultats-12eme-journee.html
 ('ITA','Torino',1,2,'Lazio'),  # https://www.t-online.de/sport/live-ticker/fussball/serie-a/sdc_fm-57546/turin-lazio-serie-a-im-liveticker.html
 ('ENG','Ipswich Town',2,2,'Aston Villa'),  # https://www.thescore.com/epl/event/98378
 ('ESP','Elche',2,3,'Atlético de Madrid'),  # https://www.sportschau.de/live-und-ergebnisse/fussball/spanien-primera-division/ma12188194/elche-cf_atletico-madrid/spiel-spiele-und-ergebnisse
 ('GER','VfB Stuttgart',2,2,'Eintracht Frankfurt'),  # https://www.bundesliga.com/de/bundesliga/spieltag/2026-2027/11
 ('NED','PSV',4,0,'Go Ahead Eagles'),  # https://sporza.be/nl/sport/voetbal/~3338834/
 ('POR','Academico Viseu',1,2,'Alverca'),  # https://www.thescore.com/ptpl/event/100600
 ('ITA','Inter',4,0,'Genoa'),  # https://www.fantacalcio.it/serie-a/calendario/13/2026-27/inter-genoa/18078
 ('FRA','Paris Saint-Germain',2,0,'Lorient'),  # https://sports.orange.fr/football/ligue-1/calendrier-resultats-12eme-journee.html
 ('FRA','Le Mans',2,1,'Lille'),  # https://www.t-online.de/sport/live-ticker/fussball/french-ligue-1/sdc_fm-58243/le-mans-lille-french-ligue-1-im-liveticker.html
 ('FRA','Le Havre',1,3,'Strasbourg'),  # https://sports.orange.fr/football/ligue-1/calendrier-resultats-12eme-journee.html
 ('FRA','Nice',4,1,'Troyes'),  # https://sports.orange.fr/football/ligue-1/calendrier-resultats-12eme-journee.html
 ('ESP','Real Madrid',1,2,'Alavés'),  # https://www.sportschau.de/live-und-ergebnisse/fussball/spanien-primera-division/ma12188194/elche-cf_atletico-madrid/spiel-spiele-und-ergebnisse
 ('NED','Cambuur',2,2,'Sparta Rotterdam'),  # https://sporza.be/nl/sport/voetbal/~3338834/
 ('POR','Guimaraes',1,1,'Estrela Amadora'),  # https://www.thescore.com/ptpl/event/100592
 ('ECU','Universidad Católica',1,1,'Independiente del Valle'),  # https://www.ecuavisa.com/futbol-nacional/universidad-catolica-no-pudo-independiente-del-valle-empato-1-1-ligapro-20261128-0021.html
 ('ECU','Macará',0,2,'LDU Quito'),  # https://www.eluniverso.com/deportes/campeonato-ecuatoriano/liga-de-quito-derrota-a-domicilio-a-macara-y-sigue-de-cerca-el-cupo-a-la-copa-libertadores-nota/
 ('ECU','Barcelona SC',1,3,'Aucas'),  # https://www.elcomercio.com/deportes/futbol/barcelona-aucas-derrota-copa-libertadores-sudamericana/
 ('BRA','Botafogo',1,2,'Bahia'),  # https://www.vavel.com/br/futebol/2026/11/28/1281159-botafogo-x-bahia-ao-vivo-onde-assistir-escalacoes-e-tempo-real-pelo-brasileirao-serie-a.html
 ('COL','Santa Fe',1,1,'Atlético Nacional'),  # https://www.infobae.com/colombia/deportes/2026/11/28/santa-fe-vs-atletico-nacional-en-vivo-cuadrangulares-liga-betplay-siga-aqui-el-minuto-a-minuto-del-partido-en-el-campin/
]
for _lg,_a,_ga,_gb,_b in SAB28:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# DOM29 (rutina 30-nov-2026): partidos de liga del domingo 29-nov (auditoría del 29, dos fuentes por partido en data/2026-11-29/auditoria.json).
# ARG y MEX (eliminatorias) no se suman; CHI se mantiene con corte 2-nov (criterio de rutinas previas). PER: semifinal de ida sumada como en rutinas previas.
DOM29=[
 ('NED','ADO Den Haag',3,4,'FC Utrecht'),('ITA','Udinese',1,0,'Fiorentina'),('ENG','Everton',1,1,'Liverpool'),('ESP','Valencia',1,1,'Osasuna'),
 ('NED','Feyenoord',1,1,'Ajax'),('NED','Fortuna Sittard',1,2,'Heerenveen'),('ITA','Sassuolo',0,0,'Napoli'),('FRA','Auxerre',0,2,'Marseille'),
 ('ENG','Brighton',0,1,'Newcastle'),('ENG','Fulham',1,2,'Bournemouth'),('ENG','Crystal Palace',2,3,'Hull City'),('ENG','Sunderland',0,2,'Tottenham'),
 ('GER','Freiburg',2,2,'RB Leipzig'),('ESP','Deportivo La Coruña',1,5,'Barcelona'),('NED','PEC Zwolle',1,1,'AZ'),('FRA','Toulouse',3,2,'Rennes'),
 ('ENG','Arsenal',2,2,'Manchester City'),('GER','Hoffenheim',0,4,'Augsburg'),('ITA','Roma',4,0,'Monza'),('ESP','Celta de Vigo',1,2,'Villarreal'),
 ('POR','Gil Vicente',4,1,'Estoril'),('GER','Borussia Dortmund',1,2,'Bayer Leverkusen'),('NED','NEC',0,1,'Twente'),('ITA','Como',3,0,'Juventus'),
 ('FRA','Lyon',1,3,'Monaco'),('ESP','Real Sociedad',2,4,'Sevilla'),('POR','FC Porto',2,0,'Sporting CP'),
 ('BRA','Coritiba',2,2,'Flamengo'),('BRA','Vitória',2,3,'Santos'),('BRA','Corinthians',3,1,'Grêmio'),('BRA','Mirassol',3,0,'Athletico-PR'),
 ('BRA','Internacional',1,0,'Bragantino'),('BRA','Atletico MG',0,2,'Vasco da Gama'),
 ('PER','Sport Huancayo',0,0,'Universitario'),('COL','Independiente Medellín',1,0,'Once Caldas'),
]
for _lg,_a,_ga,_gb,_b in DOM29:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# LUN30 (rutina 1-dic-2026): partidos de liga del lunes 30-nov (auditoría del 30, dos fuentes por partido en data/2026-11-30/auditoria.json).
LUN30=[
 ('ITA','Lecce',1,2,'Atalanta'),  # https://www.ansa.it/sito/notizie/sport/calcio/2026/11/30/serie-a-elmas-e-krstovic-in-gol-latalanta-espugna-lecce-2-1_8f0516b0-8a72-4d42-a086-5788a0af87f2.html
 ('ITA','Cagliari',0,1,'AC Milan'),  # https://www.pianetamilan.it/cronaca-live/cagliari-milan-di-serie-a-in-diretta-live-news/
 ('ESP','Espanyol',0,0,'Getafe'),  # https://www.espn.com/soccer/match/_/gameId/401882792
 ('POR','Benfica',4,0,'Famalicao'),  # https://www.rtp.pt/noticias/desporto/benfica-goleia-e-reforca-segundo-lugar_e1782606
 ('POR','Casa Pia',1,1,'Sporting Braga'),  # https://bolanarede.pt/nacional/primeira-liga/jogo-de-loucos-braga-marca-aos-904-e-empata-com-casa-pia-em-rio-maior/
 ('ECU','Mushuc Runa',1,3,'Técnico Universitario'),  # https://africa.espn.com/football/match/_/gameId/401921362
]
for _lg,_a,_ga,_gb,_b in LUN30:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)


# SAB05 (rutina 5-dic-2026; las rutinas del 2, 3 y 4-dic no corrieron): partidos de liga jugados hasta el vie 4-dic que faltaban, cada uno con su fuente.
# Verificación por liga contra la clasificación oficial (PJ, GF, GC por equipo) tras sumar: ENG (datencenter.dfb.de, J13 completa), NED (sportschau/voetbalkrant), ITA (soccernews.com),
# FRA (Sports Mole), GER (fcbayern.com), POR (sportschau.de), BRA (ESPN, 38ª rodada = temporada terminada), CHI (Emol, fecha 29 completa: 30 partidos desde el corte 2-nov),
# COL (puntos y diferencia de gol de los cuadrangulares, fecha 4), PER (vuelta de semifinal). ESP: 18/20 cuadran; ver corrección abajo.
SAB05=[
 ('ENG','Coventry City',2,0,'Ipswich Town'),  # 2026-12-01 https://www.sportsmole.co.uk/football/coventry-city/result/bta-brace-helps-coventry-repeat-1999-feat-with-ipswich-beating_610303.html
 ('ENG','Chelsea',2,1,'Crystal Palace'),  # 2026-12-02 https://datencenter.dfb.de//datencenter/premier-league/2026-2027/13
 ('ENG','Hull City',1,1,'Nottingham Forest'),  # 2026-12-02 https://datencenter.dfb.de//datencenter/premier-league/2026-2027/13
 ('ENG','Liverpool',2,1,'Sunderland'),  # 2026-12-02 https://datencenter.dfb.de//datencenter/premier-league/2026-2027/13
 ('ENG','Manchester City',2,0,'Leeds United'),  # 2026-12-02 https://datencenter.dfb.de//datencenter/premier-league/2026-2027/13
 ('ENG','Aston Villa',2,1,'Everton'),  # 2026-12-02 https://datencenter.dfb.de//datencenter/premier-league/2026-2027/13
 ('ENG','Bournemouth',0,0,'Brighton'),  # 2026-12-02 https://datencenter.dfb.de//datencenter/premier-league/2026-2027/13
 ('ENG','Brentford',1,1,'Arsenal'),  # 2026-12-02 https://datencenter.dfb.de//datencenter/premier-league/2026-2027/13
 ('ENG','Newcastle',2,1,'Manchester United'),  # 2026-12-02 https://datencenter.dfb.de//datencenter/premier-league/2026-2027/13
 ('ENG','Tottenham',1,1,'Fulham'),  # 2026-12-03 https://datencenter.dfb.de//datencenter/premier-league/2026-2027/13
 ('NED','Telstar',1,1,'Groningen'),  # 2026-12-04 https://www.sportschau.de/live-und-ergebnisse/fussball/niederlande-eredivisie/ma12126223/telstar_fc-groningen/blitztabelle
 ('ESP','Real Sociedad',0,4,'Real Madrid'),  # 2026-12-02 https://www.flashscore.es/partido/futbol/real-madrid-W8mj7MDD/real-sociedad-jNvak2f3/?mid=SYXHE5ln
 ('ESP','Barcelona',2,1,'Atlético de Madrid'),  # 2026-12-02 https://www.fcbarcelona.es/es/partidos/138503/fc-barcelona-atletico-madrid-la-liga-2026-2027
 ('ESP','Alavés',2,2,'Espanyol'),  # 2026-12-04 https://gidstats.com/es/futbol/la-liga/2026-12-04-1570473-alaves-espanyol/
 ('POR','Sporting CP',3,2,'Maritimo'),  # 2026-12-04 https://www.fotmob.com/pt-PT/matches/sporting-cp-vs-maritimo/3aujqu
 ('ITA','Bologna',1,0,'Roma'),  # 2026-12-04 https://sport.sky.it/calcio/serie-a/partite/2026/giornata-14/bologna-roma/risultato-gol
 ('FRA','Toulouse',0,2,'Paris Saint-Germain'),  # 2026-12-04 https://www.foot01.com/ligue1/l1-programme-tv-et-resultats-de-la-13e-journee-332628
 ('GER','Bayern Munich',1,0,'Paderborn'),  # 2026-12-04 https://www.bundesliga.com/de/bundesliga/news/fc-bayern-muenchen-sc-paderborn-07-spieltag-12-spielbericht-highlights-40279
 ('BRA','Athletico-PR',1,1,'São Paulo'),  # 2026-12-02 https://valorfinal.com.br/brasileirao/2026/rodada-38
 ('BRA','Bahia',2,1,'Atletico MG'),  # 2026-12-02 https://www.espn.com/soccer/match/_/gameId/401841339
 ('BRA','Cruzeiro',3,2,'Internacional'),  # 2026-12-02 https://valorfinal.com.br/brasileirao/2026/rodada-38
 ('BRA','Flamengo',0,0,'Chapecoense'),  # 2026-12-02 https://valorfinal.com.br/brasileirao/2026/rodada-38
 ('BRA','Grêmio',1,0,'Mirassol'),  # 2026-12-02 https://valorfinal.com.br/brasileirao/2026/rodada-38
 ('BRA','Palmeiras',1,1,'Coritiba'),  # 2026-12-02 https://valorfinal.com.br/brasileirao/2026/rodada-38
 ('BRA','Remo',0,3,'Corinthians'),  # 2026-12-02 https://valorfinal.com.br/brasileirao/2026/rodada-38
 ('BRA','Santos',4,0,'Botafogo'),  # 2026-12-02 https://valorfinal.com.br/brasileirao/2026/rodada-38
 ('BRA','Vasco da Gama',3,0,'Vitória'),  # 2026-12-02 https://valorfinal.com.br/brasileirao/2026/rodada-38
 ('BRA','Bragantino',2,1,'Fluminense'),  # 2026-12-02 https://www.espn.com/soccer/match/_/gameId/401841344
 ('CHI','La Serena',1,0,'Palestino'),  # 2026-11-07 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Everton',0,2,'Concepcion'),  # 2026-11-07 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Audax Italiano',0,1,'Coquimbo Unido'),  # 2026-11-08 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','U. Catolica',3,0,'D. Limache'),  # 2026-11-08 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Nublense',1,2,'Colo-Colo'),  # 2026-11-08 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','U. de Chile',2,1,'Cobresal'),  # 2026-11-08 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Union La Calera',1,0,'Huachipato'),  # 2026-11-08 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','U. Concepcion',3,2,'OHiggins'),  # 2026-11-08 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Cobresal',3,2,'Audax Italiano'),  # 2026-11-20 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Palestino',0,1,'Union La Calera'),  # 2026-11-20 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Coquimbo Unido',2,1,'Everton'),  # 2026-11-21 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','OHiggins',0,1,'U. de Chile'),  # 2026-11-21 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','U. Concepcion',2,3,'Nublense'),  # 2026-11-21 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Huachipato',0,0,'Concepcion'),  # 2026-11-22 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Colo-Colo',3,0,'U. Catolica'),  # 2026-11-22 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','D. Limache',1,2,'La Serena'),  # 2026-11-22 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Coquimbo Unido',3,1,'D. Limache'),  # 2026-11-28 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Colo-Colo',2,2,'La Serena'),  # 2026-11-28 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','U. Catolica',2,1,'Huachipato'),  # 2026-11-29 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Concepcion',1,5,'U. de Chile'),  # 2026-11-29 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Union La Calera',2,1,'U. Concepcion'),  # 2026-11-29 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Everton',2,2,'OHiggins'),  # 2026-11-29 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Audax Italiano',2,1,'Palestino'),  # 2026-11-29 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Nublense',2,0,'Cobresal'),  # 2026-11-29 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Coquimbo Unido',0,1,'Huachipato'),  # 2026-09-16 https://www.emol.com/noticias/Deportes/2026/09/16/1211694/tabla-posiciones-torneo-coquimbo-huachipato.html
 ('CHI','U. Concepcion',0,1,'D. Limache'),  # 2026-10-25 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','U. Catolica',1,1,'Audax Italiano'),  # 2026-10-28 https://www.emol.com/noticias/Deportes/2026/10/28/1215489/universidad-catolica-audax-italiano-torneonacional.html
 ('CHI','Huachipato',0,0,'La Serena'),  # 2026-11-01 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','U. Catolica',1,0,'U. de Chile'),  # 2026-11-01 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('CHI','Cobresal',2,2,'Everton'),  # 2026-11-01 https://espndeportes.espn.com/futbol/chile/nota/_/id/16162861/el-fixture-de-la-liga-de-primera-2026-fecha-hora-y-resultados-de-los-partidos
 ('COL','Bucaramanga',4,1,'Deportivo Cali'),  # 2026-12-01 https://eldeportivo.com.co/futbol-colombiano/liga-betplay/posiciones-grupo-b-cuadrangulares-fecha-4/
 ('COL','América de Cali',0,1,'Millonarios'),  # 2026-12-01 https://eldeportivo.com.co/futbol-colombiano/liga-betplay/posiciones-grupo-b-cuadrangulares-fecha-4/
 ('COL','Atlético Nacional',1,1,'Santa Fe'),  # 2026-12-02 https://eldeportivo.com.co/futbol-colombiano/liga-betplay/posiciones-grupo-a-jugarse-fecha-4-cuadrangulares/
 ('COL','Once Caldas',2,1,'Independiente Medellín'),  # 2026-12-02 https://eldeportivo.com.co/futbol-colombiano/liga-betplay/posiciones-grupo-a-jugarse-fecha-4-cuadrangulares/
 ('PER','Universitario',3,1,'Sport Huancayo'),  # 2026-12-04 https://ahora.com.pe/deportes/universitario-vencio-sport-huancayo-final-alianza-lima
]
for _lg,_a,_ga,_gb,_b in SAB05:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)
# CORRECCIONES (rutina 5-dic-2026): partidos contados dos veces en la base (la tabla completa reemplazada el 21-nov ya los traía y el bloque DOM22 los volvió a sumar).
# ESP Athletic Club 0-1 Espanyol (J13, 20/21-nov): con él la base daba Athletic 14 PJ 19-16 y Espanyol 16 PJ 17-16; oficial (ESPN, laliga.com) 13 PJ 19-15 y 15 PJ 16-16 → se resta una vez.
# ECU Independiente del Valle 0-1 Macará (fase final fecha 7): base IDV 39 PJ 83-41 y Macará 39 PJ 54-39; oficial (ESPN, promediosinfo) 38 PJ 83-40 y 38 PJ 53-39 → se resta una vez.
for _lg,_a,_ga,_gb,_b in [('ESP','Athletic Club',0,1,'Espanyol'),('ECU','Independiente del Valle',0,1,'Macará')]:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]-1,_c[1]-_ga,_c[2]-_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]-1,_f[1]-_gb,_f[2]-_ga)

# DOM06 (rutina 6-dic-2026): partidos de liga del sábado 5-dic (auditoría en data/2026-12-05/auditoria.json) + PER Universitario-Sport Huancayo (vie 4-dic, ya incluido en SAB05 → NO se repite).
DOM06=[
 ('ENG','Chelsea',3,0,'Liverpool'),  # 2026-12-05 https://www.foxsports.com/soccer/premier-league-chelsea-vs-liverpool-dec-05-2026-game-boxscore-891199
 ('ESP','Racing de Santander',1,2,'Deportivo La Coruña'),  # 2026-12-05 https://www.t-online.de/sport/live-ticker/fussball/la-liga/sdc_fm-59050/r-racing-club-rc-deportivo-la-liga-im-liveticker.html
 ('ITA','Monza',2,0,'Como'),  # 2026-12-05 https://www.espn.com/soccer/match/_/gameId/401874975
 ('GER','Augsburg',2,0,'FC Koln'),  # 2026-12-05 https://www.t-online.de/sport/live-ticker/fussball/bundesliga/sdc_fm-59386/augsburg-koeln-bundesliga-im-liveticker.html
 ('GER','Bayer Leverkusen',3,1,'Borussia Monchengladbach'),  # 2026-12-05 https://datencenter.dfb.de/datencenter/bundesliga/2026-27/12-spieltag/bayer-leverkusen-borussia-moenchengladbach-2419458
 ('GER','Freiburg',1,1,'Hoffenheim'),  # 2026-12-05 https://africa.espn.com/football/match/_/gameId/401884715
 ('GER','RB Leipzig',1,3,'Mainz'),  # 2026-12-05 https://www.espn.co.uk/football/match/_/gameId/401884717
 ('GER','Union Berlin',1,2,'Hamburger SV'),  # 2026-12-05 https://www.t-online.de/sport/live-ticker/fussball/bundesliga/sdc_fm-59386/augsburg-koeln-bundesliga-im-liveticker.html
 ('ENG','Aston Villa',3,3,'Crystal Palace'),  # 2026-12-05 https://www.espn.com/soccer/report/_/gameId/401879215
 ('ENG','Bournemouth',0,2,'Hull City'),  # 2026-12-05 https://www.espn.com/soccer/report/_/gameId/401879216
 ('ENG','Leeds United',2,1,'Ipswich Town'),  # 2026-12-05 https://www.espn.com/soccer/match/_/gameId/401879211
 ('ENG','Manchester United',3,1,'Coventry City'),  # 2026-12-05 https://www.espn.com/soccer/report/_/gameId/401879210
 ('ESP','Rayo Vallecano',2,1,'Levante'),  # 2026-12-05 https://www.espn.com/soccer/match/_/gameId/401882779/levante-rayo-vallecano
 ('NED','Willem II',1,0,'Feyenoord'),  # 2026-12-05 https://www.doelpunten.nl/competities/eredivisie/uitslagen
 ('POR','Nacional',0,4,'Benfica'),  # 2026-12-05 https://www.flashscore.pt/noticias/futebol-jornada-ao-vivo-jogos-fim-de-semana/bw1utsO9/
 ('FRA','Lille',1,1,'Auxerre'),  # 2026-12-05 https://www.espn.com/soccer/match/_/gameId/401876384
 ('ITA','Frosinone',4,4,'Inter'),  # 2026-12-05 https://africa.espn.com/football/match/_/gameId/401875023
 ('ENG','Nottingham Forest',0,0,'Brighton'),  # 2026-12-05 https://www.espn.co.uk/football/match/_/gameId/401878747
 ('ESP','Villarreal',3,1,'Real Sociedad'),  # 2026-12-05 https://www.foxsports.com/soccer/la-liga-villarreal-vs-real-sociedad-dec-05-2026-game-boxscore-909100
 ('GER','Eintracht Frankfurt',2,1,'Werder Bremen'),  # 2026-12-05 https://www.bundesliga.com/en/bundesliga/news/eintracht-frankfurt-werder-bremen-match-report-highlights-matchday-12-40307
 ('NED','Sparta Rotterdam',0,3,'NEC'),  # 2026-12-05 https://www.espn.com/soccer/match/_/gameId/401875523
 ('POR','Santa Clara',2,2,'FC Porto'),  # 2026-12-05 https://www.espn.co.uk/football/match/_/gameId/401885377
 ('NED','AZ',1,2,'PSV'),  # 2026-12-05 https://www.espn.com/soccer/match/_/gameId/401875527
 ('FRA','Lens',0,1,'Le Havre'),  # 2026-12-05 https://africa.espn.com/football/match/_/gameId/401876385
 ('FRA','Monaco',2,1,'Angers'),  # 2026-12-05 https://africa.espn.com/football/match/_/gameId/401876382
 ('FRA','Paris FC',0,0,'Le Mans'),  # 2026-12-05 https://www.flashscore.com/news/soccer-ligue-1-paris-fc-le-mans-report-december-5th-2026/fuokCFIt/
 ('FRA','Strasbourg',0,2,'Lorient'),  # 2026-12-05 https://wire.report/article/lorient-wins-2-0-at-strasbourg-with-away-clean-sheet-2026-12-05
 ('ITA','Napoli',0,1,'Lecce'),  # 2026-12-05 https://virgilio.it/sport/dirette/live/serie-a/5-12-2026/napoli-lecce/2638260
 ('ENG','Brentford',1,1,'Manchester City'),  # 2026-12-05 https://www.espn.com/soccer/report/_/gameId/401879214
 ('ESP','Barcelona',4,1,'Celta de Vigo'),  # 2026-12-05 https://www.espn.com/soccer/report/_/gameId/401882783
 ('NED','Fortuna Sittard',0,0,'PEC Zwolle'),  # 2026-12-05 https://www.doelpunten.nl/competities/eredivisie/uitslagen
 ('POR','Sporting Braga',3,2,'Arouca'),  # 2026-12-05 https://africa.espn.com/football/match/_/gameId/401885382
 ('ECU','Manta',3,4,'Mushuc Runa'),  # 2026-12-05 https://www.eldiario.ec/deportes/manta-fc-se-despide-del-estadio-jocay-con-derrota-4-a-3-ante-mushuc-runa-05122026/
 ('CHI','D. Limache',1,0,'Concepcion'),  # 2026-12-05 https://www.lanacion.com.ar/deportes/canchallena/deportes-limache-vencio-1-0-a-deportes-concepcion-por-la-primera-division-chile-2026-nid05122026/
 ('CHI','Huachipato',1,1,'Nublense'),  # 2026-12-05 https://www.lanacion.com.ar/deportes/canchallena/huachipato-empato-1-1-con-nublense-por-la-primera-division-chile-2026-nid05122026/
 ('CHI','La Serena',0,0,'Audax Italiano'),  # 2026-12-05 https://www.lanacion.com.ar/deportes/canchallena/la-serena-empato-0-0-con-audax-italiano-por-la-primera-division-chile-2026-nid05122026/
 ('CHI','Palestino',0,3,'Everton'),  # 2026-12-05 https://www.cooperativa.cl/noticias/deportes/futbol/liga-de-primera/everton-vencio-con-autoridad-a-palestino-y-aseguro-pasajes-a-la-copa/2026-12-05/201059.html
 ('ECU','Aucas',0,0,'Universidad Católica'),  # 2026-12-05 https://www.eluniverso.com/deportes/campeonato-ecuatoriano/asi-marcha-la-tabla-de-posiciones-del-primer-hexagonal-de-liga-pro-tras-el-triunfo-de-liga-de-quito-y-el-empate-de-aucas-nota/
 ('ECU','LDU Quito',2,1,'Independiente del Valle'),  # 2026-12-05 https://www.eluniverso.com/deportes/campeonato-ecuatoriano/en-vivo-independiente-del-valle-vs-liga-de-quito-por-la-fecha-9-del-hexagonal-de-la-liga-ecuabet-2026-nota/
 ('COL','Bucaramanga',1,0,'Millonarios'),  # 2026-12-05 https://www.vanguardia.com/deportes/2026/12/05/bucaramanga-derroto-a-millonarios-1-0-y-y-se-ilusiona-para-llegar-a-la-final/
 ('COL','Deportivo Cali',2,2,'América de Cali'),  # 2026-12-05 https://www.infobae.com/colombia/deportes/2026/12/06/cuadrangulares-de-la-liga-betplay-asi-quedo-el-grupo-b-tras-la-derrota-de-millonarios-y-el-empate-del-clasico-caleno/
 ('USA','New England Revolution',2,1,'Columbus Crew'),  # 2026-12-05 https://www.espn.com/soccer/report/_/gameId/401937601
 ('MEX','Cruz Azul',2,0,'Toluca'),  # 2026-12-05 https://espndeportes.espn.com/futbol/mexico/nota/_/id/17607229/cruz-azul-toluca-resultado-semifinal-apertura-2026
]
for _lg,_a,_ga,_gb,_b in DOM06:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# LUN07 (rutina 7-dic-2026): partidos de liga del domingo 6-dic (auditoría en data/2026-12-06/auditoria.json). ADO Den Haag-Excelsior aplazado (https://nos.nl/artikel/2642548) → no se suma.
LUN07=[
 ('NED','Heerenveen',2,1,'Cambuur'),  # 2026-12-06 https://www.omropfryslan.nl/nl/nieuws/19008645/live-me-actief-door-onrust-in-heerenveen-sc-heerenveen-wint-spectaculaire-derby-van-cambuur
 ('ITA','Genoa',2,2,'Torino'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/italien-serie-a/ma12131206/fc-genua_fc-turin/blitztabelle
 ('ESP','Osasuna',2,0,'Elche'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/spanien-primera-division/ma12188218/ca-osasuna_elche-cf/blitztabelle
 ('GER','Schalke 04',0,1,'Borussia Dortmund'),  # 2026-12-06 https://www.zdfheute.de/sport/Bundesliga-26-27/12193588
 ('NED','Ajax',4,0,'FC Utrecht'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/niederlande-eredivisie/ma12126205/ajax-amsterdam_fc-utrecht/blitztabelle
 ('NED','Go Ahead Eagles',3,2,'Twente'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/niederlande-eredivisie/ma12126214/go-ahead-eagles_twente-enschede/blitztabelle
 ('ENG','Everton',2,2,'Fulham'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/england-premier-league/ma12153550/everton-fc_fulham-fc/blitztabelle
 ('ENG','Newcastle',0,1,'Sunderland'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/england-premier-league/ma12153559/newcastle-united_sunderland-afc/blitztabelle
 ('ITA','Lazio',2,2,'Atalanta'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/italien-serie-a/ma12131221/lazio-rom_atalanta/blitztabelle
 ('FRA','Troyes',1,2,'Lyon'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/frankreich-ligue-1/ma12132274/es-troyes-ac_olympique-lyon/blitztabelle
 ('ESP','Athletic Club',1,1,'Real Madrid'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/spanien-primera-division/ma12188212/athletic-club_real-madrid/blitztabelle
 ('GER','Elversberg',5,2,'VfB Stuttgart'),  # 2026-12-06 https://www.zdfheute.de/sport/Bundesliga-26-27/12194068
 ('POR','Estrela Amadora',1,0,'Gil Vicente'),  # 2026-12-06 https://sport.sky.de/fussball/estrela-vs-gil-vicente/564273
 ('POR','Rio Ave',2,2,'Casa Pia'),  # 2026-12-06 https://www.voetbalkrant.com/portugal/primeira-liga/2026-2027/kalender/speeldag-13/rio-ave/casa-pia-ac/reacties
 ('FRA','Rennes',4,3,'Brest'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/frankreich-ligue-1/ma12132295/stade-rennais_stade-brest/blitztabelle
 ('ENG','Tottenham',1,1,'Arsenal'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/england-premier-league/ma12153565/tottenham-hotspur_arsenal-fc/blitztabelle
 ('ITA','Juventus',4,0,'Udinese'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/italien-serie-a/ma12131218/juventus-turin_udinese-calcio/blitztabelle
 ('USA','Charlotte FC',3,1,'FC Cincinnati'),  # 2026-12-06 https://www.fccincinnati.com/news/fc-cincinnati-end-2026-mls-cup-playoffs-run-in-3-1-loss-to-charlotte-fc-as-too-many-moments-just-don-t-go-their-way
 ('ESP','Getafe',0,3,'Valencia'),  # 2026-12-06 https://www.t-online.de/sport/live-ticker/fussball/primera-division/sdc_fm-59048/getafe-valencia-primera-division-im-liveticker.html
 ('POR','Estoril',0,0,'Guimaraes'),  # 2026-12-06 https://rr.pt/bola-branca/noticia/futebol-nacional/2026/12/06/estoril-empata-sem-golos-e-continua-sem-vencer/496431/
 ('ECU','Deportivo Cuenca',1,0,'Delfín'),  # 2026-12-06 https://www.eldiario.ec/deportes/delfin-cae-en-cuenca-y-llega-con-minimas-opciones-de-salvacion-a-la-ultima-fecha-06122026/
 ('ECU','Técnico Universitario',1,0,'Orense'),  # 2026-12-06 https://www.eluniverso.com/deportes/campeonato-ecuatoriano/orense-pierde-0-1-contra-tecnico-universitario-y-en-la-ultima-fecha-un-empate-ante-manta-fc-le-bastara-para-salvar-la-categoria-nota/
 ('ITA','AC Milan',1,0,'Parma'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/italien-serie-a/ma12131200/ac-mailand_parma-calcio-1913/blitztabelle
 ('FRA','Marseille',1,0,'Nice'),  # 2026-12-06 https://www.sportschau.de/live-und-ergebnisse/fussball/frankreich-ligue-1/ma12132283/olympique-marseille_ogc-nizza/blitztabelle
 ('ESP','Atlético de Madrid',5,6,'Real Betis'),  # 2026-12-06 https://www.t-online.de/sport/live-ticker/fussball/primera-division/sdc_fm-59046/atl-madrid-betis-primera-division-im-liveticker.html
 ('USA','FC Dallas',0,2,'St Louis City'),  # 2026-12-06 https://www.espn.com/soccer/match/_/gameId/401937600/st-louis-city-sc-fc-dallas
 ('POR','Famalicao',3,1,'Academico Viseu'),  # 2026-12-06 https://www.thescore.com/ptpl/event/100605
 ('CHI','U. de Chile',0,1,'Union La Calera'),  # 2026-12-06 https://duplos.cl/deportes/futbol-chileno-tabla-posiciones-final-liga-primera-2026-descenso-clasificados/291291/2026/12/06/
 ('CHI','Cobresal',1,0,'Colo-Colo'),  # 2026-12-06 https://www.encancha.cl/futbol-chileno/primera/2026/12/6/cobresal-vencio-a-colo-colo-y-evito-el-descenso-a-primera-b-328097.html
 ('CHI','OHiggins',2,1,'Coquimbo Unido'),  # 2026-12-06 https://duplos.cl/deportes/futbol-chileno-tabla-posiciones-final-liga-primera-2026-descenso-clasificados/291291/2026/12/06/
 ('CHI','U. Concepcion',0,3,'U. Catolica'),  # 2026-12-06 https://www.encancha.cl/futbol-chileno/primera/2026/12/6/tabla-de-posiciones-de-la-ultima-fecha-de-la-liga-de-primera-327938.html
 ('ECU','Barcelona SC',2,1,'Macará'),  # 2026-12-06 https://www.eluniverso.com/deportes/campeonato-ecuatoriano/asi-queda-la-tabla-de-posiciones-del-primer-hexagonal-de-liga-pro-tras-el-triunfo-de-barcelona-sc-el-ultimo-cupo-a-copa-libertadores-se-define-en-la-fecha-10-nota/
 ('ARG','River Plate',6,1,'Independiente'),  # 2026-12-06 https://www.ambito.com/deportes/river-vs-independiente-las-semifinales-del-torneo-clausura-horario-tv-y-posibles-formaciones-n6352969
 ('COL','Once Caldas',0,1,'Santa Fe'),  # 2026-12-06 https://www.espn.com.co/futbol/colombia/nota/_/id/17611161/once-caldas-vs-santa-fe-liga-betplay-cuadrangulares
 ('COL','Independiente Medellín',2,0,'Atlético Nacional'),  # 2026-12-06 https://www.noticiascaracol.com/golcaracol/futbol-colombiano/medellin-se-quedo-con-el-clasico-y-suena-con-la-final-2-0-sobre-nacional-en-liga-betplay-2026-ii-rg10
 ('USA','Vancouver Whitecaps',4,2,'San Jose Earthquakes'),  # 2026-12-06 https://africa.espn.com/football/match/_/gameId/401937447
 ('ARG','Rosario Central',2,0,'Boca Juniors'),  # 2026-12-06 https://www.lanacion.com.ar/deportes/canchallena/rosario-central-vencio-por-2-0-a-boca-juniors-por-el-torneo-clausura-2026-nid07122026/
 ('MEX','Guadalajara',1,1,'Monterrey'),  # 2026-12-06 https://www.informador.mx/deportes/chivas-elimina-a-monterrey-y-se-instala-en-la-final-del-apertura-2026-20261206-0090.html
]
for _lg,_a,_ga,_gb,_b in LUN07:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# MAR08 (rutina 8-dic-2026): partidos de liga del lunes 7-dic (auditoría en data/2026-12-07/auditoria.json).
MAR08=[
 ('ITA','Venezia',2,1,'Sassuolo'),  # 2026-12-07 https://www.t-online.de/sport/live-ticker/fussball/serie-a/sdc_fm-57558/venezia-fc-sassuolo-serie-a-im-liveticker.html
 ('ITA','Fiorentina',3,1,'Cagliari'),  # 2026-12-07 https://www.agi.it/sport/news/2026-12-07/fiorentina-cagliari-serie-a-calcio-40341982/
 ('ESP','Sevilla',6,1,'Málaga'),  # 2026-12-07 https://gidstats.com/es/futbol/la-liga/2026-12-07-1570481-sevilla-malaga/
 ('POR','Alverca',4,2,'Moreirense'),  # 2026-12-07 https://observador.pt/2026/12/07/alverca-vence-moreirense-por-4-2-na-13-a-jornada-e-sobe-ao-nono-lugar-da-i-liga/
]
for _lg,_a,_ga,_gb,_b in MAR08:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# MIE09 (rutina 9-dic-2026): partidos de liga del martes 8-dic (auditoría en data/2026-12-08/auditoria.json).
MIE09=[
 ('PER','Universitario',0,1,'Alianza Lima'),  # 2026-12-08 final ida https://www.americatv.com.pe/deportes/futbol-peruano/alianza-lima-vencio-1-0-universitario-primera-final-liga-1-2026-resumen-y-goles-paolo-guerrero-pablo-guede-alex-valera-eryc-castillo-n457438
 ('COL','América de Cali',1,2,'Bucaramanga'),  # 2026-12-08 https://www.noticiascaracol.com/golcaracol/futbol-colombiano/tabla-de-posiciones-del-grupo-b-de-liga-betplay-2026-ii-bucaramanga-clasifico-a-la-final-so35
 ('COL','Millonarios',2,2,'Deportivo Cali'),  # 2026-12-08 idem (Gol Caracol)
]
for _lg,_a,_ga,_gb,_b in MIE09:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# SAB12 (rutina 12-dic-2026; las rutinas del 10 y 11-dic no corrieron): partidos de liga del mié 9, jue 10 y vie 11-dic. ADO Den Haag-Excelsior sigue aplazado sin fecha.
SAB12=[
 ('COL','Atlético Nacional',2,2,'Once Caldas'),  # 2026-12-09 https://occidente.co/deportes/james-rodriguez-salvo-a-nacional-con-empate-2-2/
 ('COL','Santa Fe',2,0,'Independiente Medellín'),  # 2026-12-09 https://www.clarosports.com/colombia/liga-bet-play/santa-fe-vs-independiente-medellin-en-vivo-la-liga-betplay-2026-ii-goles-al-momento-resultado-y-minuto-a-minuto-de-la-fecha-6-de-cuadrangulares/
 ('ESP','Rayo Vallecano',0,5,'Athletic Club'),  # 2026-12-09 https://www.espn.com/soccer/match/_/gameId/401882849/athletic-club-rayo-vallecano
 ('MEX','Cruz Azul',2,1,'Guadalajara'),  # 2026-12-10 final ida https://www.tudn.com/futbol/liga-mx/cruz-azul-vs-guadalajara-liga-mx-ap-2026-12-10
 ('ESP','Elche',0,0,'Sevilla'),  # 2026-12-11 https://lagrada.org/laliga-26-27-jornada-16-resultados-clasificacion-cronica-resumen-partidos-espanyol-celta-viernes/
 ('GER','Hamburger SV',1,3,'Schalke 04'),  # 2026-12-11 https://www.hessenschau.de/sport/ergebnisse-tabellen/fussball-1bl100~_matchday-13.html
 ('ITA','Udinese',2,3,'Frosinone'),  # 2026-12-11 https://www.fantacalcio.it/serie-a/calendario/15/2026-27/udinese-frosinone/18104
 ('FRA','Auxerre',1,1,'Toulouse'),  # 2026-12-11 https://www.sportsmole.co.uk/football/ligue-1/aj-auxerre-vs-toulouse_game_264257.html
 ('POR','Academico Viseu',1,1,'Arouca'),  # 2026-12-11 https://www.thescore.com/ptpl/event/100618
 ('ECU','Mushuc Runa',1,1,'Deportivo Cuenca'),  # 2026-12-11 https://www.eldiario.ec/deportes/con-dos-penales-y-revision-del-var-deportivo-cuenca-y-mushuc-runa-cierran-la-ligapro-2026-en-tablas-11122026/ (sumado tras sellar; no juegan hoy)
]
for _lg,_a,_ga,_gb,_b in SAB12:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)


# DOM13 (rutina 13-dic-2026): partidos de liga del sábado 12-dic (los 31 pronosticados; resultados con fuente, ver data/2026-12-12/auditoria.json). USA: finales de conferencia (mismo criterio que bloques DOM06/SAB12).
DOM13=[
 ('ESP','Levante',3,3,'Alavés'),  # 2026-12-12 https://www.espn.com/soccer/match/_/gameId/401882771
 ('ITA','Cagliari',0,0,'Venezia'),  # 2026-12-12 https://www.espn.com/soccer/match/_/gameId/401874820
 ('GER','FC Koln',4,1,'RB Leipzig'),  # 2026-12-12 https://www.espn.com/soccer/match/_/gameId/401884703/rb-leipzig-fc-cologne
 ('GER','Borussia Dortmund',4,2,'Augsburg'),  # 2026-12-12 https://www.espn.com/soccer/match/_/gameId/401884709
 ('GER','Paderborn',1,4,'Elversberg'),  # 2026-12-12 https://www.espn.com/soccer/match/_/gameId/401884701
 ('GER','VfB Stuttgart',2,1,'Union Berlin'),  # 2026-12-12 https://www.espn.com/soccer/match/_/gameId/401884708
 ('ENG','Fulham',0,2,'Brentford'),  # 2026-12-12 https://www.fulhamfc.com/news/2026/december/12/fulham-0-2-brentford
 ('ENG','Ipswich Town',0,3,'Newcastle'),  # 2026-12-12 https://www.espn.co.uk/football/match/_/gameId/401878744
 ('ENG','Liverpool',0,0,'Leeds United'),  # 2026-12-12 https://www.espn.co.uk/football/match/_/gameId/401878743
 ('ESP','Villarreal',2,0,'Rayo Vallecano'),  # 2026-12-12 https://www.espn.com/soccer/match/_/gameId/401882767
 ('NED','FC Utrecht',1,0,'Fortuna Sittard'),  # 2026-12-12 https://www.espn.co.uk/football/match/_/gameId/401875516
 ('POR','Estoril',2,0,'Santa Clara'),  # 2026-12-12 https://www.espn.co.uk/football/match/_/gameId/401885373
 ('FRA','Paris Saint-Germain',2,0,'Paris FC'),  # 2026-12-12 https://www.espn.com/soccer/match/_/gameId/401876370/paris-fc-paris-saint-germain
 ('ITA','Lecce',0,1,'Sassuolo'),  # 2026-12-12 https://www.espn.com/soccer/match/_/gameId/401874982/sassuolo-lecce
 ('ENG','Manchester City',3,3,'Chelsea'),  # 2026-12-12 https://www.espn.co.uk/football/match/_/gameId/401878742
 ('GER','Borussia Monchengladbach',2,2,'Eintracht Frankfurt'),  # 2026-12-12 https://www.vavel.com/en/football/2026/12/12/1283466-borussia-monchengladbach-vs-eintracht-frankfurt-live-bundesliga-score-lineups-and-match-updates.html
 ('ESP','Málaga',0,6,'Barcelona'),  # 2026-12-12 https://www.espn.co.uk/football/report/_/gameId/401882770
 ('NED','Heerenveen',3,0,'Go Ahead Eagles'),  # 2026-12-12 https://www.espn.com.sg/football/match/_/gameId/401875513
 ('POR','Maritimo',1,2,'Rio Ave'),  # 2026-12-12 https://www.espn.co.uk/football/match/_/gameId/401885371
 ('ITA','Como',2,1,'Bologna'),  # 2026-12-12 https://www.espn.co.uk/football/match/_/gameId/401874821
 ('FRA','Nice',1,2,'Lens'),  # 2026-12-12 https://www.espn.com/soccer/match/_/gameId/401876371/lens-nice
 ('FRA','Angers',1,0,'Strasbourg'),  # 2026-12-12 https://www.matchendirect.fr/live-score/angers-strasbourg_ae7rtb4zhl55xst3rny3ml9n8.html
 ('FRA','Brest',0,1,'Troyes'),  # 2026-12-12 https://www.espn.com.sg/football/match/_/gameId/401876374
 ('FRA','Le Havre',2,0,'Le Mans'),  # 2026-12-12 https://www.matchendirect.fr/live-score/havre-ac-le-mans_af8fksd758d961cklgie5sufo.html
 ('NED','PEC Zwolle',0,2,'Excelsior'),  # 2026-12-12 https://www.stadindex.nl/zwolle/3644616-lees-terug-excelsior-wint-overtuigend-met-0-2-bij-pec-zwolle
 ('ESP','Real Betis',1,1,'Racing de Santander'),  # 2026-12-12 https://africa.espn.com/football/match/_/gameId/401882775
 ('POR','Gil Vicente',0,4,'Sporting CP'),  # 2026-12-12 https://www.espn.co.uk/football/match/_/gameId/401885372
 ('ECU','Orense',4,0,'Manta'),  # 2026-12-12 https://www.espn.com.ec/futbol/partido/_/juegoId/401921331
 ('ECU','Delfín',1,0,'Técnico Universitario'),  # 2026-12-12 https://www.espn.com.ec/futbol/partido/_/juegoId/401921356
 ('USA','New England Revolution',2,0,'Charlotte FC'),  # 2026-12-12 https://www.espn.com/soccer/story/_/id/50765445/new-england-revolution-charlotte-fc-mls-eastern-conference-final
 ('USA','Vancouver Whitecaps',2,0,'St Louis City'),  # 2026-12-12 https://www.espn.com/soccer/match/_/gameId/401938810/st-louis-city-sc-vancouver-whitecaps
]
for _lg,_a,_ga,_gb,_b in DOM13:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)


# LUN14 (rutina 14-dic-2026): partidos de liga del domingo 13-dic (los 30 pronosticados; resultados con fuente, ver data/2026-12-13/auditoria.json). MEX: final vuelta a 90' (1-0; 2-1 tras prórroga, no cuenta). COL: final ida. ECU: última fecha hexagonal.
LUN14=[
 ('NED','PSV',4,1,'Telstar'),  # 2026-12-13 https://www.espn.com.au/football/match/_/gameId/401875514
 ('ITA','Lazio',2,1,'Roma'),  # 2026-12-13 https://www.flashscore.co.uk/match/football/as-roma-zVqqL0ma/lazio-URcSl02h/?mid=GUvxXahB
 ('ESP','Atlético de Madrid',2,2,'Valencia'),  # 2026-12-13 https://www.flashscore.es/partido/futbol/atletico-de-madrid-jaarqpLQ/valencia-CQeaytrD/?mid=QextR53S
 ('NED','Willem II',0,0,'ADO Den Haag'),  # 2026-12-13 https://gidstats.com/football/eredivisie/2026-12-13-1552259-willem-ii-vs-ado-den-haag/
 ('NED','Groningen',6,5,'Feyenoord'),  # 2026-12-13 https://www.espn.co.uk/football/match/_/gameId/401875518
 ('ENG','Arsenal',4,1,'Bournemouth'),  # 2026-12-13 https://www.flashscore.ro/meci/fotbal/arsenal-hA1Zm19f/bournemouth-OtpNdwrc/?mid=Op5wFtYI
 ('ENG','Brighton',2,1,'Everton'),  # 2026-12-13 https://www.flashscore.com/match/football/brighton-2XrRecc3/everton-KluSTr9s/?mid=lOdPxpQP
 ('ENG','Sunderland',2,2,'Nottingham Forest'),  # 2026-12-13 https://www.flashscore.com/match/football/nottingham-UsushcZr/sunderland-WSzc94ws/?mid=jHSjtJWH
 ('ITA','Inter',3,3,'Torino'),  # 2026-12-13 https://www.diretta.it/partita/calcio/inter-Iw7eKK25/torino-MZFZnvX4/?mid=27YLzrgn
 ('FRA','Lorient',2,0,'Lille'),  # 2026-12-13 https://www.espn.co.uk/football/match/_/gameId/401876372/lille-lorient
 ('GER','Mainz',1,4,'Freiburg'),  # 2026-12-13 https://www.bundesliga.com/en/bundesliga/matchday/2026-2027/13/1-fsv-mainz-05-vs-sport-club-freiburg
 ('ESP','Deportivo La Coruña',1,1,'Athletic Club'),  # 2026-12-13 https://gidstats.com/football/la-liga/2026-12-13-1570485-deportivo-la-coruna-vs-athletic-club/
 ('NED','AZ',0,1,'NEC'),  # 2026-12-13 https://www.espn.co.uk/football/match/_/gameId/401875519
 ('FRA','Rennes',4,2,'Monaco'),  # 2026-12-13 https://www.flashscore.com/match/football/monaco-2PIvr8o4/rennes-d2nnj1IE/?mid=fgg0SmTG
 ('ENG','Coventry City',0,6,'Aston Villa'),  # 2026-12-13 https://www.flashscore.nl/wedstrijd/voetbal/aston-villa-W00wmLO0/coventry-city-GOvB22xg/?mid=pfreXNmm
 ('GER','Hoffenheim',3,1,'Bayern Munich'),  # 2026-12-13 https://www.bundesliga.com/en/bundesliga/matchday/2026-2027/13/tsg-hoffenheim-vs-fc-bayern-muenchen
 ('ITA','Parma',1,0,'Fiorentina'),  # 2026-12-13 https://www.fantacalcio.it/serie-a/calendario/15/2026-27/parma-fiorentina/18103
 ('ESP','Real Sociedad',2,0,'Getafe'),  # 2026-12-13 https://livesoccer.planetsport.com/live/soccer/match-detail/spain-laliga-real-sociedad-vs-getafe/2026-12-13/3300508/teamhistory
 ('GER','Werder Bremen',0,3,'Bayer Leverkusen'),  # 2026-12-13 https://www.bundesliga.com/en/bundesliga/matchday/2026-2027/13/sv-werder-bremen-vs-bayer-04-leverkusen
 ('ENG','Crystal Palace',2,1,'Manchester United'),  # 2026-12-13 https://gidstats.com/football/premier-league/2026-12-13-1557510-crystal-palace-vs-manchester-united/
 ('NED','Ajax',2,1,'Cambuur'),  # 2026-12-13 https://nltimes.nl/2026/12/13/ajax-beat-cambuur-2-1-climb-second-place
 ('ECU','Independiente del Valle',1,1,'Barcelona SC'),  # 2026-12-13 https://www.metroecuador.com.ec/deportes/2026/12/13/independiente-del-valle-y-barcelona-sc-empataron-1-1-en-el-cierre-de-la-ligapro-2026/
 ('ITA','Napoli',1,1,'AC Milan'),  # 2026-12-13 https://www.voetbalkrant.com/italie/serie-a/2026-2027/kalender/speeldag-15/napoli/ac-milan
 ('FRA','Lyon',1,2,'Marseille'),  # 2026-12-13 https://www.flashscore.fr/match/football/lyon-2akflumR/marseille-SblU3Hee/resume/stats/?mid=n9ab8Syo
 ('ESP','Real Madrid',5,0,'Osasuna'),  # 2026-12-13 https://www.flashscore.es/partido/futbol/ca-osasuna-ETdxjU8a/real-madrid-W8mj7MDD/?mid=fydcG967
 ('POR','FC Porto',3,2,'Estrela Amadora'),  # 2026-12-13 https://sol.iol.pt/desporto/noticias/fc-porto-vence-estrela-da-amadora-com-golo-de-samu-nos-minutos-finais-e-mantem-lideranca/20261213/6b1f1e320cf2c0fc744b9a22
 ('ECU','Universidad Católica',1,2,'LDU Quito'),  # 2026-12-13 https://www.teleamazonas.com/deportes/futbol/ligapro/aucas-clasifica-libertadores-2027-liga-quito-sudamericana-135764/
 ('ECU','Macará',0,3,'Aucas'),  # 2026-12-13 https://www.eldiario.ec/deportes/aucas-golea-3-0-a-macara-y-asegura-el-cupo-ecuador-3-a-la-copa-libertadores-13122026/
 ('COL','Santa Fe',0,2,'Bucaramanga'),  # 2026-12-13 https://www.clarosports.com/colombia/liga-bet-play/santa-fe-queda-con-respirador-artificial-en-la-final-las-claves-de-la-victoria-del-bucaramanga-en-bogota/
 ('MEX','Guadalajara',1,0,'Cruz Azul'),  # 2026-12-13 https://www.sdpnoticias.com/deportes/cruz-azul-derrota-a-chivas-y-es-campeon-del-apertura-2026/
]
for _lg,_a,_ga,_gb,_b in LUN14:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# MAR15 (rutina 15-dic-2026): partidos de liga del lunes 14-dic (los 5 pronosticados; resultados con dos fuentes, ver data/2026-12-14/auditoria.json).
MAR15=[
 ('ITA','Atalanta',3,0,'Genoa'),  # 2026-12-14 https://www.ansa.it/liguria/notizie/2026/12/14/serie-a-atalanta-genoa-3-0_b18809a7-58b3-4ac1-992e-ec2ab0fb66fb.html
 ('ITA','Juventus',1,2,'Monza'),  # 2026-12-14 https://www.ansa.it/sito/notizie/sport/calcio/2026/12/14/serie-a-juventus-monza-1-2_b4090189-9010-47a2-a45a-c25d081db051.html
 ('ENG','Hull City',2,0,'Tottenham'),  # 2026-12-14 https://www.skysports.com/football/news/13623680/hull-city-2-0-tottenham-spurs-errors-gift-tigers-win-to-move-up-to-sixth-in-the-premier-league
 ('ESP','Espanyol',1,1,'Celta de Vigo'),  # 2026-12-14 https://www.espn.com/soccer/match/_/gameId/401882772
 ('POR','Benfica',3,2,'Sporting Braga'),  # 2026-12-14 https://www.espn.com/soccer/match/_/gameId/401885368/braga-benfica
]
for _lg,_a,_ga,_gb,_b in MAR15:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# JUE17 (rutina 17-dic-2026): partido de liga del miércoles 16-dic (final de vuelta Liga BetPlay; 90 minutos, ver data/2026-12-16/auditoria.json).
JUE17=[
 ('COL','Bucaramanga',1,3,'Santa Fe'),  # 2026-12-16 https://www.noticiascaracol.com/golcaracol/futbol-colombiano/bucaramanga-vs-santa-fe-en-vivo-minuto-a-minuto-de-la-final-de-la-liga-betplay-ii-2026-so35
]
for _lg,_a,_ga,_gb,_b in JUE17:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# SAB19 (rutina 19-dic-2026): partidos de liga del viernes 18-dic (los 4 pronosticados; ver data/2026-12-18/auditoria.json). USA: final MLS Cup a 90' (mismo criterio que DOM13).
SAB19=[
 ('ITA','Frosinone',2,6,'Lazio'),  # 2026-12-18 https://www.espn.com/soccer/match/_/gameId/401875016/lazio-frosinone · https://www.legaseriea.it/serie-a/news/frosinone-lazio-2026-2027-2-6-cronaca-risultato-gol
 ('GER','Bayern Munich',2,0,'Werder Bremen'),  # 2026-12-18 https://www.espn.com/soccer/report/_/gameId/401884700
 ('ITA','Lecce',1,5,'Inter'),  # 2026-12-18 https://www.vavel.com/en-us/soccer/2026/12/18/1284302-us-lecce-vs-inter-milan-live-latest-score-goals-and-serie-a-updates.html
 ('USA','Vancouver Whitecaps',1,0,'New England Revolution'),  # 2026-12-18 https://abcnews.com/Sports/wireStory/laborda-scores-whitecaps-defeat-revolution-1-0-mls-139055842
]
for _lg,_a,_ga,_gb,_b in SAB19:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# DOM20 (rutina 20-dic-2026): partidos de liga del sábado 19-dic (los 20 pronosticados; resultados con fuente, ver data/2026-12-19/auditoria.json).
# POR (Alverca–Gil Vicente, Arouca–Casa Pia) no se suman: no pronosticados y sin resultado verificado en la rutina.
DOM20=[
 ('ENG','Brentford',1,4,'Newcastle'),  # https://sport.sky.de/fussball/brentford-vs-newcastle/tabelle/559596
 ('ESP','Sevilla',4,0,'Racing de Santander'),  # https://www.infobae.com/espana/agencias/2026/12/19/4-0-el-sevilla-se-divierte-y-golea-a-un-racing-irreconocible/
 ('ITA','Sassuolo',4,1,'Parma'),  # https://www.espn.com/soccer/match/_/gameId/401874973
 ('GER','Augsburg',3,2,'Paderborn'),  # https://www.footballwebpages.co.uk/german-bundesliga/20261219
 ('GER','Bayer Leverkusen',4,1,'Eintracht Frankfurt'),  # idem
 ('GER','Elversberg',1,1,'Hamburger SV'),  # idem
 ('GER','Mainz',2,2,'FC Koln'),  # idem
 ('ENG','Bournemouth',1,1,'Coventry City'),  # https://www.sportschau.de/live-und-ergebnisse/fussball/england-premier-league/se121880/2026-2027/spiele-und-ergebnisse
 ('ENG','Leeds United',3,0,'Fulham'),  # https://www.espn.com/soccer/report/_/gameId/401879201
 ('ENG','Manchester City',2,1,'Hull City'),  # https://www.sportytrader.com/en/results-live/manchester-city-hull-8558970/
 ('ESP','Valencia',0,2,'Espanyol'),  # https://www.espn.com/soccer/match/_/gameId/401882757
 ('NED','Excelsior',1,3,'AZ'),  # https://www.inderegiorotterdam.nl/nieuws/excelsior-az-1-3-woudestein-19-december-2026-yegoian-snelle-goal-winterstop
 ('ITA','AC Milan',1,1,'Como'),  # acmilan.com match center 2026-27
 ('ENG','Liverpool',2,1,'Tottenham'),  # https://sport.sky.de/fussball/liverpool-vs-tottenham/spielbericht/559600
 ('ESP','Osasuna',1,3,'Villarreal'),  # https://www.lanacion.com.ar/deportes/canchallena/villarreal-vencio-3-1-a-osasuna-por-la-liga-de-espana-2026-nid19122026/
 ('GER','RB Leipzig',2,0,'Borussia Dortmund'),  # https://www.sportschau.de/live-und-ergebnisse/fussball/deutschland-bundesliga/ma12194251/rb-leipzig_borussia-dortmund/info
 ('NED','Fortuna Sittard',1,2,'Sparta Rotterdam'),  # https://www.fr-fans.nl/nieuws/80481/eredivisie-sparta-wint-knap-uit-bij-fortuna
 ('ITA','Roma',0,3,'Juventus'),  # https://football-italia.net/serie-a-roma-0-3-juventus-giallorossi-crisis/
 ('ESP','Barcelona',3,0,'Real Sociedad'),  # https://www.espn.com/soccer/report/_/gameId/401882762
 ('NED','FC Utrecht',0,0,'Heerenveen'),  # https://www.fcupdate.nl/voetbalcompetities/nederland/eredivisie/programma-uitslagen/2026-2027/fc-utrecht-heerenveen-19-12
]
for _lg,_a,_ga,_gb,_b in DOM20:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# LUN21 (rutina 21-dic-2026): partidos de liga del domingo 20-dic (los 22 pronosticados; resultados con fuente, ver data/2026-12-20/auditoria.json).
# No se suman: Feyenoord 1-4 Twente (no pronosticado, Twente con PJ dudoso), Nacional–Moreirense y Santa Clara–Guimarães (sin resultado final verificado), Alverca–Gil Vicente y Arouca–Casa Pia (no pronosticados).
LUN21=[
 ('NED','NEC',3,0,'ADO Den Haag'),  # https://www.footballwebpages.co.uk/dutch-eredivisie/fixtures-results/december
 ('ITA','Fiorentina',1,3,'Bologna'),  # https://www.footballwebpages.co.uk/20261220 · https://www.t-online.de/sport/live-ticker/fussball/serie-a/sdc_fm-57572/genua-udine-serie-a-im-liveticker.html
 ('ESP','Rayo Vallecano',3,2,'Málaga'),  # https://www.t-online.de/sport/live-ticker/fussball/la-liga/sdc_fm-59071/vallecano-malaga-cf-la-liga-im-liveticker.html
 ('NED','Cambuur',1,2,'Groningen'),  # https://www.footballwebpages.co.uk/dutch-eredivisie/fixtures-results/december
 ('ENG','Nottingham Forest',2,1,'Everton'),  # sportschau PL 2026-2027 · footballwebpages premier-league/20261219
 ('ENG','Brighton',4,0,'Ipswich Town'),  # idem
 ('ENG','Sunderland',2,2,'Crystal Palace'),  # https://www.espn.com/soccer/match/_/gameId/401878738/crystal-palace-sunderland
 ('ITA','Venezia',1,2,'Monza'),  # https://www.ansa.it/sito/notizie/sport/calcio/2026/12/20/serie-a-venezia-monza-finisce-1-2-_697f357f-c2c0-4bb3-b8fa-df253d5344fd.html
 ('ITA','Torino',1,0,'Cagliari'),  # https://www.ansa.it/sito/notizie/sport/calcio/2026/12/20/serie-a-per-il-torino-tre-punti-sotto-lalbero-battuto-il-cagliari_a391c17f-edc3-409c-8b05-20ba85d7c932.html
 ('GER','Freiburg',2,1,'VfB Stuttgart'),  # https://www.t-online.de/sport/live-ticker/fussball/bundesliga/sdc_fm-59408/freiburg-stuttgart-bundesliga-im-liveticker.html
 ('ESP','Celta de Vigo',0,2,'Atlético de Madrid'),  # https://www.infobae.com/america/agencias/2026/12/20/cronica-del-rc-celta-atletico-de-madrid-0-2/
 ('NED','Go Ahead Eagles',0,0,'Ajax'),  # https://www.365scores.com/football/match/eredivisie-57/ajax-go-ahead-eagles-690-714-57
 ('ENG','Arsenal',3,2,'Manchester United'),  # sportschau PL · footballwebpages premier-league/20261219
 ('GER','Union Berlin',1,5,'Hoffenheim'),  # https://www.espn.com/soccer/match/_/gameId/401884694
 ('ITA','Genoa',0,2,'Udinese'),  # https://www.t-online.de/sport/live-ticker/fussball/serie-a/sdc_fm-57572/genua-udine-serie-a-im-liveticker.html
 ('ESP','Alavés',2,0,'Elche'),  # https://www.lanacion.com.ar/deportes/canchallena/alaves-vencio-2-0-a-elche-por-la-liga-de-espana-nid20122026/
 ('ESP','Getafe',1,0,'Levante'),  # https://www.t-online.de/sport/live-ticker/fussball/la-liga/sdc_fm-59069/getafe-levante-la-liga-im-liveticker.html
 ('POR','Estrela Amadora',1,1,'Maritimo'),  # https://observador.pt/2026/12/20/maritimo-empata-1-1-com-estrela-da-amadora-e-pontua-tres-meses-depois/
 ('GER','Schalke 04',2,1,'Borussia Monchengladbach'),  # https://www.hessenschau.de/sport/ergebnisse-tabellen/fussball-1bl100~_matchday-14.html
 ('NED','PSV',1,0,'PEC Zwolle'),  # https://nos.nl/liveblog/2644753-psv-sluit-eredivisiejaar-2026-vanavond-af-tegen-pec-zwolle-psv-kan-voorsprong-vergroten
 ('ITA','Atalanta',2,2,'Napoli'),  # https://www.agi.it/sport/news/2026-12-20/atalanta-napoli-gol-40524213/
 ('ESP','Deportivo La Coruña',0,3,'Real Madrid'),  # https://www.realmadrid.com/en-US/news/football/first-team/reports/cronica-deportivo-rm-j17-liga-20-12-2026
]
for _lg,_a,_ga,_gb,_b in LUN21:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# MAR22 (rutina 22-dic-2026): partidos de liga del domingo 21-dic (los 3 pronosticados; resultados con fuente, ver data/2026-12-21/auditoria.json).
# No se suma: Famalicão–FC Porto (no pronosticado; Famalicão con PJ por verificar). Estoril lleva 13 PJ (futbol24 tabla J15: 13 PJ, 8-23 = base).
MAR22=[
 ('POR','Rio Ave',2,5,'Benfica'),  # https://gidstats.com/es/futbol/liga-portugal/2026-12-21-1575578-rio-ave-benfica/
 ('ENG','Chelsea',0,2,'Aston Villa'),  # https://gidstats.com/football/premier-league/2026-12-21-1557521-chelsea-vs-aston-villa/
 ('ESP','Athletic Club',2,1,'Real Betis'),  # https://gidstats.com/es/futbol/la-liga/2026-12-21-1570494-athletic-club-real-betis/
]
for _lg,_a,_ga,_gb,_b in MAR22:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# MIE23 (rutina 23-dic-2026): partidos de liga del martes 22-dic (los 2 pronosticados; resultados con fuente, ver data/2026-12-22/auditoria.json).
MIE23=[
 ('POR','Sporting Braga',3,2,'Academico Viseu'),  # https://sport.ua/online/110137-braga-akademiku-de-vizeu-2026-12-22
 ('POR','Sporting CP',3,1,'Estoril'),  # https://golo.fm/destaque/i-liga-sporting-vira-resultado-e-mantem-distancias-para-benfica-e-fc-porto/
]
for _lg,_a,_ga,_gb,_b in MIE23:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# DOM27 (rutina 27-dic-2026): partidos de liga del sábado 26-dic (los 7 pronosticados, Premier J17; ver data/2026-12-26/auditoria.json)
# + POR Santa Clara 1-1 Guimarães (J15, dom 20-dic; no se había sumado). Tras sumarlo, Santa Clara total 15 PJ 21-13 = tabla general
# de footballwebpages (actualizada 22-dic-2026); Estrela Amadora 15 PJ 22-27 = tabla general (ya cuadraba).
DOM27=[
 ('ENG','Aston Villa',2,0,'Leeds United'),  # https://www.101greatgoals.com/match-reports/aston-villa-leeds-united-report-result-goals-jackson-gruev-own-goal/
 ('ENG','Everton',0,2,'Sunderland'),  # https://www.naijanews.com/2026/12/26/premier-league-boxing-day-results-villa-brighton-spurs-win-aluko-makes-history/ · https://maineventtimes.com/football/boxing-day/
 ('ENG','Fulham',0,4,'Brighton'),  # naijanews · maineventtimes
 ('ENG','Ipswich Town',0,0,'Brentford'),  # naijanews · maineventtimes
 ('ENG','Tottenham',1,0,'Bournemouth'),  # naijanews · maineventtimes
 ('ENG','Hull City',1,1,'Liverpool'),  # https://www.thescore.com/epl/event/98428 · https://www.sportschau.de/live-und-ergebnisse/fussball/england-premier-league/ma12153643/hull-city_liverpool-fc/info
 ('ENG','Newcastle',1,2,'Manchester City'),  # maineventtimes · https://rpp.pe/futbol/futbol-mundial/partidos-de-hoy-peru-domingo-27-de-diciembre-del-2026-horarios-y-canales-tv-ver-futbol-en-vivo-noticia-1724492 (titular)
 ('POR','Santa Clara',1,1,'Guimaraes'),  # https://www.footballwebpages.co.uk/portuguese-primeira-liga/fixtures-results/december
]
for _lg,_a,_ga,_gb,_b in DOM27:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# MAR29 (rutina 29-dic-2026; la rutina del 28-dic no corrió): partidos de liga del domingo 27-dic (los 4 pronosticados; ver data/2026-12-27/auditoria.json).
# Con esto ENG = J17 completa (170 PJ, 17 por equipo). POR: no se suman los partidos del lun 28-dic (Marítimo–Braga, Gil Vicente–Arouca, FC Porto–Nacional): sin resultado verificado en la rutina y no afectan a Benfica casa ni a Sporting fuera.
MAR29=[
 ('ENG','Coventry City',1,3,'Chelsea'),  # https://www.101greatgoals.com/match-reports/coventry-1-3-chelsea-report-result-goals-joao-pedro/ · https://sport.sky.it/calcio/premier-league/partite/2026/giornata-17/coventry-city-chelsea/video-highlights
 ('ENG','Manchester United',2,0,'Nottingham Forest'),  # https://www.101greatgoals.com/match-reports/manchester-united-2-0-nottingham-forest-report-result-goals/ · https://www.extra.ec/noticia/deportes/manchester-united-sale-descenso-cuatro-minutos-inspiracion-nottingham-forest-172034.html
 ('ENG','Crystal Palace',1,1,'Arsenal'),  # https://www.101greatgoals.com/match-reports/crystal-palace-1-1-arsenal-report-result-goals/
 ('POR','Santa Clara',4,0,'Estrela Amadora'),  # https://observador.pt/2026/12/27/santa-clara-regressa-aos-triunfos-na-i-liga-com-goleada-ao-estrela-da-amadora/
]
for _lg,_a,_ga,_gb,_b in MAR29:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# MIE30 (rutina 30-dic-2026): partidos de liga del martes 29-dic (los 4 pronosticados; ver data/2026-12-29/auditoria.json).
# No se suma: Casa Pia–Famalicão (no pronosticado; tablas de ambos incompletas y sin resultado verificado en la rutina).
MIE30=[
 ('ENG','Hull City',0,5,'Leeds United'),  # https://www.skysports.com/football/hull-city-vs-leeds-united/report/559619 · https://www.thescore.com/epl/event/98438
 ('ENG','Tottenham',1,1,'Brighton'),  # https://www.espn.co.uk/football/match/_/gameId/401879186/brighton-hove-albion-tottenham-hotspur
 ('ENG','Everton',0,0,'Manchester City'),  # https://www.espn.co.uk/football/match/_/gameId/401879192 · https://www.skysports.com/football/everton-vs-manchester-city/report/559617
 ('POR','Benfica',3,1,'Sporting CP'),  # https://www.zerozero.pt/noticias/2026-12-29-benfica-sporting-cronica/1297329 · https://sapo.pt/artigo/benfica-sporting-3-1-aguias-vencem-o-derbi-e-ficam-a-tres-pontos-do-porto-6b3438c08a37cc8e25b4e5cc
]
for _lg,_a,_ga,_gb,_b in MIE30:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# VIE01 (rutina 01-ene-2027): partidos de liga del miércoles 30-dic (los 7 pronosticados, Premier J18; ver data/2026-12-30/auditoria.json).
# Con esto ENG = J18 completa (180 PJ, 18 por equipo). El jueves 31-dic no jugó ninguna liga del portal.
VIE01=[
 ('ENG','Coventry City',1,3,'Brentford'),  # https://www.myfootballfacts.com/match/english-premier-league-2026-2027-coventry-city-vs-brentford-2026-12-30/ · https://3news.com/sports/football/premier-league-results-30-december-2026
 ('ENG','Crystal Palace',0,2,'Bournemouth'),  # https://www.myfootballfacts.com/match/english-premier-league-2026-2027-crystal-palace-vs-bournemouth-2026-12-30/ · 3news
 ('ENG','Fulham',1,2,'Arsenal'),  # https://www.myfootballfacts.com/match/english-premier-league-2026-2027-fulham-vs-arsenal-2026-12-30/ · 3news
 ('ENG','Manchester United',2,0,'Sunderland'),  # https://www.myfootballfacts.com/match/english-premier-league-2026-2027-man-utd-vs-sunderland-2026-12-30/ · 3news
 ('ENG','Newcastle',2,2,'Nottingham Forest'),  # https://www.myfootballfacts.com/match/english-premier-league-2026-2027-newcastle-vs-nottingham-forest-2026-12-30/ · 3news
 ('ENG','Aston Villa',2,5,'Liverpool'),  # https://www.myfootballfacts.com/match/english-premier-league-2026-2027-aston-villa-vs-liverpool-2026-12-30/ · 3news
 ('ENG','Ipswich Town',0,4,'Chelsea'),  # https://www.myfootballfacts.com/match/english-premier-league-2026-2027-ipswich-town-vs-chelsea-2026-12-30/ · 3news
]
for _lg,_a,_ga,_gb,_b in VIE01:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# SAB02 (rutina 02-ene-2027): partido de liga del viernes 1-ene (Premier J19, el único pronosticado; ver data/2027-01-01/auditoria.json).
SAB02=[
 ('ENG','Leeds United',3,1,'Everton'),  # https://www.sportsmole.co.uk/football/premier-league/leeds-united-vs-everton_game_264938.html · https://www.thescore.com/epl/event/98448
]
for _lg,_a,_ga,_gb,_b in SAB02:
    _c=L[_lg]['casa'][_a]; L[_lg]['casa'][_a]=(_c[0]+1,_c[1]+_ga,_c[2]+_gb)
    _f=L[_lg]['fuera'][_b]; L[_lg]['fuera'][_b]=(_f[0]+1,_f[1]+_gb,_f[2]+_ga)

# Verificación obligatoria y medias de liga (calculadas, no escritas a mano)
for _k,_d in L.items():
    c,f=_d['casa'],_d['fuera']
    pj=sum(v[0] for v in c.values()); gfc=sum(v[1] for v in c.values()); gcc=sum(v[2] for v in c.values())
    assert pj==sum(v[0] for v in f.values()), (_k,'PJ')
    assert gfc==sum(v[2] for v in f.values()), (_k,'GF casa != GC fuera')
    assert gcc==sum(v[1] for v in f.values()), (_k,'GC casa != GF fuera')
    _d['HG'],_d['AG'],_d['PJ']=gfc/pj,gcc/pj,pj
