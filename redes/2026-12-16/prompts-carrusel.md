# Prompts de carrusel · miércoles 16 de diciembre de 2026

**Hoy no hay prompts de partido con el modelo oficial.** `tools/plantilla-carrusel.md` pide un prompt por cada partido de Over 1.5 de 80 % o más que no haya empezado. Hoy el único partido con pronóstico, la final de vuelta de la Liga BetPlay (Atlético Bucaramanga vs Independiente Santa Fe, 19:30 ECU), está en **68 % (GOLES OPTIMISTAS)**, así que no entra. No se inflan números ni se inventan partidos.

El carrusel de hoy son las 5 láminas PNG de esta carpeta: 1) partido del día (Bucaramanga–Santa Fe), 2) estadísticas que lo justifican, 3) "hoy, el único partido de nuestras ligas", 4) nuestros números y 5) cierre con comentarios y Miembros Fundadores. Si el equipo quiere una portada ilustrada de la final, puede usar este prompt opcional (sin jugadoras con uniforme, para no depender de un uniforme no verificado).

## Prompt opcional · portada "FINAL DE LA LIGA BETPLAY" (4:5)
**PROMPT**
> Póster deportivo vertical 4:5 (1080x1350), estilo infografía premium. Estadio de noche con reflectores verdes, césped brillante y partículas doradas; paleta negro, verde neón y dorado metálico, con acentos amarillo y verde (Bucaramanga) y rojo y blanco (Santa Fe). Arriba, el logo "GOL ÉLITE PRO" (ÉLITE en dorado) con corona. Título dorado: "FINAL DE LA LIGA BETPLAY". Subtítulo verde: "MIÉRCOLES 16 DE DICIEMBRE · 19:30 (ECUADOR) · ESTADIO AMÉRICO MONTANINI". A la derecha, una presentadora profesional (mujer joven adulta, ~28 años, sonriente, de medio cuerpo, traje sastre negro y blusa verde esmeralda, sin logos).
> PRIMERO, el bloque "ESTADÍSTICAS CLAVE" (recuadro con borde dorado): a la izquierda el escudo oficial del Atlético Bucaramanga junto a su nombre y a la derecha el escudo oficial de Independiente Santa Fe junto a su nombre (fieles a los reales, sin deformar). Debajo, 4 líneas: "Ida: Santa Fe 0-2 Bucaramanga" · "Bucaramanga en casa: 1,62 goles a favor y 0,92 en contra por partido" · "Santa Fe de visita: 1,08 a favor y 0,92 en contra" · "Goles esperados: 2,3".
> AL FINAL, el bloque "NUESTRO PRONÓSTICO": "PROBABILIDAD OVER 1.5: 68%" en grande y verde neón; debajo, más pequeño, "Over 2.5: 40%" y "Marcador sugerido: 1-1"; una etiqueta "GOLES OPTIMISTAS".
> En letra pequeña al pie: "Over 1.5 = 2 goles o más en el partido, sin importar quién gane · +18 · Probabilidades estadísticas, no garantías". Texto en español, legible y sin errores.

**ANTI-PROMPT**
> Sin logos de patrocinadores, marcas de ropa deportiva ni casas de apuestas; sin escudos deformados, inventados o de otros clubes; sin caras de futbolistas reales; sin poses provocativas; solo mujeres adultas; sin números distintos a los indicados; sin "apuesta segura", "gana seguro", "dinero fácil" ni promesas de ganancia; sin marcas de agua.

Nota: si el generador deforma los escudos, pegar encima el PNG oficial de cada club.

## Fuentes
- Fecha, hora (19:30 hora de Colombia = Ecuador; miércoles 16-dic-2026) y estadio: [Publimetro](https://www.publimetro.co/deportes/2026/12/14/bucaramanga-vs-santa-fe-fecha-hora-y-donde-ver-la-final-de-vuelta-de-la-liga-betplay-2026/) y [Minuto60](https://www.minuto60.com/deportes/bucaramanga-vs-santa-fe-fecha-hora-estadio-final-vuelta-liga/20834).
- Estadísticas: tablas de local y visitante de `tools/datos.py` y `data/2026-12-16/pronosticos.json`.
- Uniformes: no aplica (el prompt opcional no lleva jugadoras con uniforme).
