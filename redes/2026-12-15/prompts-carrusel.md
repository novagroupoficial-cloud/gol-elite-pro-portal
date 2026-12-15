# Prompts de carrusel · martes 15 de diciembre de 2026

**Hoy no hay prompts de partido.** El modelo oficial (`tools/plantilla-carrusel.md`) pide un prompt por cada partido de Over 1.5 de 80 % o más que no haya empezado. Hoy no hay ninguno: no juega ninguna de las ligas que seguimos (solo Copa del Rey y la final de ida de la Copa BetPlay, que el modelo Nova Gol no pronostica porque usa tablas de liga de local y visitante). No se inventan partidos, estadísticas ni uniformes.

El carrusel de hoy son las 5 láminas PNG ya generadas en esta carpeta: 1) "Hoy: solo copas" con la auditoría del lunes, 2) aciertos del lunes, 3) nuestros números, 4) auditoría del lunes 14 y 5) cierre con comentarios y Miembros Fundadores. Si el equipo quiere una portada ilustrada para la lámina 1, puede usar este prompt opcional.

## Prompt opcional · portada "¡5 DE 5 EL LUNES!" (4:5)
**PROMPT**
> Póster deportivo vertical 4:5 (1080x1350), estilo infografía premium. Estadio de noche con reflectores verdes, césped brillante y partículas doradas; paleta negro, verde neón y dorado metálico. Arriba, el logo "GOL ÉLITE PRO" (ÉLITE en dorado) con corona. Título dorado: "HOY: SOLO COPAS". Subtítulo verde: "MARTES 15 DE DICIEMBRE · ASÍ NOS FUE EL LUNES". A la izquierda, una presentadora profesional (mujer joven adulta, ~28 años, sonriente, de medio cuerpo, traje sastre negro y blusa verde esmeralda, sin logos).
> En el centro, un recuadro con borde dorado brillante: a la izquierda el escudo oficial de la Atalanta junto a su nombre y a la derecha el escudo oficial del Genoa junto a su nombre (fieles a los reales, sin deformar), el marcador "3-0" grande en dorado y debajo, en verde: "Partido del día · Dimos Over 1.5 al 84 % · Hubo 3 goles ✔". Encima del recuadro, una cinta dorada "¡ACERTAMOS!".
> Debajo, un recuadro más pequeño: escudo oficial del RCD Espanyol junto a su nombre y escudo oficial del RC Celta junto a su nombre, "1-1" en dorado y "Dimos Over 1.5 al 68 % · Hubo 2 goles ✔ · Marcador exacto 🎯".
> Después, un panel negro con borde dorado: "LUNES 14 · 4 LIGAS: 5 DE 5" y "Nuestros números: GOL ÉLITE 5 de 5".
> Abajo, un botón dorado "MAÑANA: FINAL DE LA LIGA BETPLAY" y en letra pequeña "Over 1.5 = 2 goles o más en el partido, sin importar quién gane · Over 2.5 = 3 goles o más · +18 · Probabilidades estadísticas, no garantías". Texto en español, legible y sin errores.

**ANTI-PROMPT**
> Sin logos de patrocinadores, marcas de ropa deportiva ni casas de apuestas; sin escudos deformados, inventados o de otros clubes; sin caras de futbolistas reales; sin poses provocativas; solo mujeres adultas; sin números distintos a los indicados; sin "apuesta segura", "gana seguro", "dinero fácil" ni promesas de ganancia; sin marcas de agua.

Nota: si el generador deforma los escudos, pegar encima el PNG oficial de cada club.

## Fuentes
- Resultados: [ANSA · Atalanta 3-0 Genoa](https://www.ansa.it/liguria/notizie/2026/12/14/serie-a-atalanta-genoa-3-0_b18809a7-58b3-4ac1-992e-ec2ab0fb66fb.html) y [ESPN · Espanyol 1-1 Celta](https://www.espn.com/soccer/match/_/gameId/401882772).
- Cifras: `public/api/records.json` (recalculado hoy), con la fuente de cada resultado en `data/<fecha>/auditoria.json`.
- Calendario de hoy (sin ligas): [Sport-Flash](https://www.sport-flash.com/sports/football/es/calendar/2026-12-15) y [Depor](https://depor.com/resultados/2026-12-15/).
- Uniformes: no aplica hoy (el prompt opcional no lleva jugadoras con uniforme).
