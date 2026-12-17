# Prompts de carrusel · jueves 17 de diciembre de 2026

**Hoy no hay prompts de partido.** El modelo oficial (`tools/plantilla-carrusel.md`) pide un prompt por cada partido de Over 1.5 de 80 % o más que no haya empezado. Hoy no hay ninguno: no juega ninguna de las ligas que seguimos (solo Copa del Rey, UEFA Conference League y Carabao Cup, que el modelo Nova Gol no pronostica porque usa tablas de liga de local y visitante). No se inventan partidos, estadísticas ni uniformes.

El carrusel de hoy son las 5 láminas PNG ya generadas en esta carpeta: 1) "Hoy: solo copas" con la auditoría del miércoles, 2) acierto del miércoles, 3) nuestros números, 4) auditoría del miércoles 16 y 5) cierre con comentarios y Miembros Fundadores. Si el equipo quiere una portada ilustrada para la lámina 1, puede usar este prompt opcional.

## Prompt opcional · portada "¡4 GOLES EN LA FINAL!" (4:5)
**PROMPT**
> Póster deportivo vertical 4:5 (1080x1350), estilo infografía premium. Estadio de noche con reflectores verdes, césped brillante y partículas doradas; paleta negro, verde neón y dorado metálico. Arriba, el logo "GOL ÉLITE PRO" (ÉLITE en dorado) con corona. Título dorado: "HOY: SOLO COPAS". Subtítulo verde: "JUEVES 17 DE DICIEMBRE · ASÍ NOS FUE AYER". A la izquierda, una presentadora profesional (mujer joven adulta, ~28 años, sonriente, de medio cuerpo, traje sastre negro y blusa verde esmeralda, sin logos).
> En el centro, un recuadro con borde dorado brillante: a la izquierda el escudo oficial del Atlético Bucaramanga junto a su nombre y a la derecha el escudo oficial de Independiente Santa Fe junto a su nombre (fieles a los reales, sin deformar), el marcador "1-3" grande en dorado y debajo, en verde: "Partido del día · Final de la Liga BetPlay · Dimos Over 1.5 al 68 % · Hubo 4 goles ✔". Encima del recuadro, una cinta dorada "¡ACERTAMOS!".
> Después, un panel negro con borde dorado: "NUESTROS NÚMEROS" y debajo "GOL ÉLITE: 5 de 5 · Over 1.5 de 90 % o más: 58 de 67".
> Abajo, un botón dorado "MAÑANA VUELVEN SERIE A Y BUNDESLIGA" y en letra pequeña "Over 1.5 = 2 goles o más en el partido, sin importar quién gane · Over 2.5 = 3 goles o más · +18 · Probabilidades estadísticas, no garantías". Texto en español, legible y sin errores.

**ANTI-PROMPT**
> Sin logos de patrocinadores, marcas de ropa deportiva ni casas de apuestas; sin escudos deformados, inventados o de otros clubes; sin caras de futbolistas reales; sin poses provocativas; solo mujeres adultas; sin números distintos a los indicados; sin "apuesta segura", "gana seguro", "dinero fácil" ni promesas de ganancia; sin marcas de agua.

Nota: si el generador deforma los escudos, pegar encima el PNG oficial de cada club.

## Fuentes
- Resultado: [Gol Caracol · minuto a minuto Bucaramanga 1-3 Santa Fe](https://www.noticiascaracol.com/golcaracol/futbol-colombiano/bucaramanga-vs-santa-fe-en-vivo-minuto-a-minuto-de-la-final-de-la-liga-betplay-ii-2026-so35), [Publimetro](https://www.publimetro.co/deportes/2026/12/17/santa-fe-es-el-nuevo-campeon-del-fpc-infartante-final-ante-santa-fe-y-confirma-la-paternidad/) y [Estrella Digital](https://www.estrelladigital.es/deportes/santa-fe-campeon-colombia-remontada-bucaramanga-penaltis-estrella-11-liga-betplay-2026/20261217054000455282.html).
- Cifras: `public/api/records.json` (recalculado hoy), con la fuente de cada resultado en `data/<fecha>/auditoria.json`.
- Calendario de hoy (sin ligas): [Sport-Flash](https://www.sport-flash.com/sports/football/es/calendar/2026-12-17), [Líbero](https://libero.pe/futbol-internacional/2026/12/16/partidos-de-hoy-jueves-17-de-diciembre-en-vivo-programacion-horarios-donde-ver-futbol-gratis-625648) y [RPP](https://rpp.pe/futbol/futbol-mundial/partidos-de-hoy-jueves-17-de-diciembre-horarios-y-canales-de-tv-para-ver-en-vivo-copa-del-rey-noticia-1723144).
- Uniformes: no aplica hoy (el prompt opcional no lleva jugadoras con uniforme).
