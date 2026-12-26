# Prompts del carrusel · sábado 26 de diciembre de 2026

Modelo oficial: `tools/plantilla-carrusel.md` (aprobado 11-oct-2026). Un prompt por partido con Over 1.5 de 80 % o más que aún no ha empezado; el partido del día primero y luego por hora. Porcentajes enteros redondeados (,5 o más sube). Pronósticos sellados a las 05:31 ECU en `data/2026-12-26/pronosticos.json`. Fechas verificadas: el 26 de diciembre de 2026 es **sábado** (Boxing Day).

Hoy solo un partido llega a 80 %: **Tottenham vs Bournemouth**. Los otros seis partidos de la Premier (72–79 %, GOLES OPTIMISTAS) no llevan prompt propio; aparecen en la lámina 3 del carrusel.

Escudos: van los escudos oficiales de cada club junto a su nombre y en la camiseta de cada chica (regla de Marco, 12-oct-2026). Si el generador los deforma, pegar el PNG oficial en edición. Nada de patrocinadores, marcas de ropa ni casas de apuestas.

## 1. PARTIDO DEL DÍA · Tottenham vs Bournemouth (Premier League · 10:00 ECU)

> Póster deportivo vertical 4:5 (1080x1350), estilo infografía premium. Estadio de noche con reflectores verdes, césped brillante y partículas doradas; paleta negro, verde neón y dorado metálico. Arriba, el logo "GOL ÉLITE PRO" (ÉLITE en dorado) con corona y, debajo, una etiqueta "GOLES ESTÁNDAR". Título dorado: "TOTTENHAM vs BOURNEMOUTH". Subtítulo verde: "PREMIER LEAGUE · SÁBADO 26 DE DICIEMBRE · 10:00 HORA ECUADOR". A la izquierda, una mujer joven adulta (~27 años), sonriente, de medio cuerpo, pose de presentadora deportiva, con la camiseta titular 2026-27 del Tottenham Hotspur: base blanca limpia con sutiles detalles azul marino, cuello de construcción geométrica, y el escudo del gallo del club en azul marino (fuente 1); a la derecha, otra mujer joven adulta con la camiseta titular 2026-27 del AFC Bournemouth: rayas verticales anchas rojas y negras, con un patrón tonal en las rayas rojas, ribetes dorados en el cuello y los puños, y el escudo del club (fuente 2). Camisetas con el escudo del club, sin logos de patrocinadores ni marcas de ropa. Junto al título, el escudo oficial de cada equipo, fiel al real, sin deformar.
> En el centro, un panel negro con borde dorado titulado "ESTADÍSTICAS CLAVE", con íconos dorados y estas líneas:
> • TOTTENHAM EN CASA: marca 1,4 y recibe 1,0 goles por partido
> • BOURNEMOUTH DE VISITA: marca 1,7 y recibe 2,1 goles por partido
> • Bournemouth recibió 15 goles en sus 7 partidos fuera
> • Tottenham 12.º con 20 puntos y 4 partidos de liga sin ganar; Bournemouth suma 23
> Después, un recuadro destacado con fondo café oscuro, borde dorado brillante y un ícono de periódico, titulado "LA NOTICIA DEL PARTIDO", con un titular corto en mayúsculas ("SPURS, CON CINCO BAJAS") y una o dos frases: "Al Tottenham le faltan Xavi Simons, Odobert, Mudryk, Adarabioyo y Savio. Evanilson llega con 6 goles y 5 asistencias para el Bournemouth.", y en letra muy pequeña "Fuente: Sports Mole · Squawka".
> Al final, un panel destacado más grande titulado "NUESTRO PRONÓSTICO": "PROBABILIDAD OVER 1.5: 81%" (número enorme en verde neón), "Over 2.5: 57%" (más pequeño) y "MARCADOR SUGERIDO: 1-1" (grande, en dorado).
> Abajo, un botón dorado "¡SÍGUENOS!" y en letra pequeña "Over 1.5 = 2 goles o más en el partido, sin importar quién gane · +18 · Probabilidades estadísticas, no garantías". Texto en español, legible y sin errores.

**ANTI-PROMPT:** sin logos de patrocinadores, sin marcas de ropa deportiva (ni logos de fabricante), sin casas de apuestas; sin escudos deformados, inventados o de otros clubes; sin caras de futbolistas reales; sin poses provocativas; solo mujeres adultas; sin "apuesta segura", "dinero fácil", "gana seguro" ni promesas de ganancia; sin texto en inglés, sin letras deformadas ni números distintos a los indicados.

## Fuentes
- Uniformes 2026-27: (1) Tottenham Hotspur, camiseta titular: [nss sports · Tottenham Hotspur new home & away kits 2026-27](https://www.nss-sports.com/en/kits/45863/tottenham-hotspur-new-home-away-kits-2026-27) · (2) AFC Bournemouth, camiseta titular: [Footy Headlines · Bournemouth 26-27 home kit](https://www.footyheadlines.com/8795982387/no-more-umbro-hummel-bournemouth-26-27-home-kit-released.html). El blanco del Tottenham y las rayas rojinegras del Bournemouth no se confunden.
- Estadísticas de local y visitante: `tools/datos.py` (control de sumas: GF casa = GC fuera, PJ casa = PJ fuera), cruzadas con la tabla de [Squawka](https://www.squawka.com/ca/news/premier-league/match-preview-tottenham-vs-bournemouth-26-12-26-premier-league/) (Tottenham 16 PJ 17-17; Bournemouth 16 PJ 22-22).
- Noticia: [Sports Mole · Spurs vs Bournemouth](https://sportsmole.co.uk/football/spurs/preview/spurs-vs-bournemouth-prediction-team-news-lineups_611718.html) · [Squawka](https://www.squawka.com/ca/news/premier-league/match-preview-tottenham-vs-bournemouth-26-12-26-premier-league/) · [101 Great Goals](https://www.101greatgoals.com/match-previews/tottenham-v-bournemouth-preview-expected-line-ups-stats-and-where-to-watch/).
- Fecha y hora: Sports Mole y 101 Great Goals (15:00 del Reino Unido = 10:00 ECU), jornada 17, Tottenham Hotspur Stadium.
