# Prompts de carrusel · miércoles 23 de diciembre de 2026

**Hoy no hay prompts de partido.** El modelo oficial (`tools/plantilla-carrusel.md`) pide un prompt por cada partido de Over 1.5 de 80 % o más que no haya empezado. Hoy no hay ninguno: no juega ninguna de las ligas que seguimos (solo Escocia, Liga Portugal 2 y la Super League de Grecia, que el modelo Nova Gol no pronostica porque no tiene sus tablas de local y visitante verificadas). No se inventan partidos, estadísticas ni uniformes.

El carrusel de hoy son las 5 láminas PNG ya generadas en esta carpeta: 1) "Hoy: sin ligas" con la auditoría del martes, 2) aciertos del martes, 3) nuestros números, 4) auditoría del martes 22 y 5) cierre con comentarios y Miembros Fundadores. Si el equipo quiere una portada ilustrada para la lámina 1, puede usar este prompt opcional.

## Prompt opcional · portada "¡2 DE 2 EN LIGA PORTUGAL!" (4:5)
**PROMPT**
> Póster deportivo vertical 4:5 (1080x1350), estilo infografía premium. Estadio de noche con reflectores verdes, césped brillante y partículas doradas; paleta negro, verde neón y dorado metálico. Arriba, el logo "GOL ÉLITE PRO" (ÉLITE en dorado) con corona. Título dorado: "HOY: SIN LIGAS". Subtítulo verde: "MIÉRCOLES 23 DE DICIEMBRE · ASÍ NOS FUE AYER". A la izquierda, una presentadora profesional (mujer joven adulta, ~28 años, sonriente, de medio cuerpo, traje sastre negro y blusa verde esmeralda, sin logos).
> En el centro, dos recuadros con borde dorado brillante, uno debajo del otro. Primero: el escudo oficial del Sporting CP junto a su nombre y el escudo oficial del Estoril Praia junto a su nombre (fieles a los reales, sin deformar), el marcador "3-1" grande en dorado y debajo, en verde: "Partido del día · Dimos Over 1.5 al 81 % · Hubo 4 goles ✔". Segundo: el escudo oficial del SC Braga junto a su nombre y el escudo oficial del Académico de Viseu junto a su nombre, el marcador "3-2" en dorado y debajo, en verde: "Dimos Over 1.5 al 77 % · Hubo 5 goles ✔". Encima de los recuadros, una cinta dorada "¡2 DE 2!".
> Después, un panel negro con borde dorado: "NUESTROS NÚMEROS" y debajo "GOL ÉLITE: 5 de 5 · Over 1.5 de 90 % o más: 62 de 73".
> Abajo, un botón dorado "¿QUÉ PARTIDO ANALIZAMOS? COMENTA" y en letra pequeña "Over 1.5 = 2 goles o más en el partido, sin importar quién gane · Over 2.5 = 3 goles o más · +18 · Probabilidades estadísticas, no garantías". Texto en español, legible y sin errores.

**ANTI-PROMPT**
> Sin logos de patrocinadores, marcas de ropa deportiva ni casas de apuestas; sin escudos deformados, inventados o de otros clubes; sin caras de futbolistas reales; sin poses provocativas; solo mujeres adultas; sin números distintos a los indicados; sin "apuesta segura", "gana seguro", "dinero fácil" ni promesas de ganancia; sin marcas de agua.

Nota: si el generador deforma los escudos, pegar encima el PNG oficial de cada club.

## Fuentes
- Resultados: [Golo FM · Sporting 3-1 Estoril](https://golo.fm/destaque/i-liga-sporting-vira-resultado-e-mantem-distancias-para-benfica-e-fc-porto/) y [Sport.ua · Braga 3-2 Académico de Viseu](https://sport.ua/online/110137-braga-akademiku-de-vizeu-2026-12-22).
- Cifras: `public/api/records.json` (recalculado hoy), con la fuente de cada resultado en `data/<fecha>/auditoria.json`.
- Calendario de hoy (sin ligas): [Football Web Pages](https://www.footballwebpages.co.uk/20261223), [Sport-News](https://sport-news.co.uk/christmas-fixtures/) y [OddAlerts](https://www.oddalerts.com/bet-of-the-day).
- Uniformes: no aplica hoy (el prompt opcional no lleva jugadoras con uniforme).
