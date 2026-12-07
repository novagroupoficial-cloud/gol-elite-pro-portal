# Prompts de carrusel · lunes 7 de diciembre de 2026

Modelo oficial: `tools/plantilla-carrusel.md`. Un prompt completo por partido de Over 1.5 de 80 % o más (redondeado) que aún no empieza al publicar, en orden de hora, con el partido del día primero. Pronósticos sellados a las 05:39 ECU. El 7-dic-2026 es lunes (verificado). Estadísticas: tablas de local y visitante verificadas con control de sumas (fuentes en `tools/datos.py`, resultados sumados hasta el domingo 6-dic; los totales coinciden con la tabla de Fútbol Total: Fiorentina 13 PJ, 17-29; Cagliari 13 PJ, 10-18). Noticia de `data/2026-12-07/noticias.json` (previas abiertas citadas).
**Hoy entra 1 partido en el carrusel:** Fiorentina–Cagliari (81 %, GOLES ESTÁNDAR). Los otros tres del día (Venezia–Sassuolo 79 %, Sevilla–Málaga 72 %, Alverca–Moreirense 72 %) no llegan a 80 % y no llevan prompt.

**Uniformes:** diseño 2026-27 verificado en la web (fuentes al final). Para Cagliari se usa la camiseta de visita blanca, porque la titular rojiazul choca con el violeta de la Fiorentina (suposición razonable, no confirmada por el club: revisar la foto oficial del partido antes de generar). Escudos oficiales SÍ (si el generador los deforma, pegar el PNG oficial en edición). Sin patrocinadores ni marcas de ropa.

---
## 1. Fiorentina vs Cagliari · 14:45 ECU · GOLES ESTÁNDAR 81 % · PARTIDO DEL DÍA

> Póster deportivo vertical 4:5 (1080x1350), estilo infografía premium. Estadio de noche con reflectores verdes, césped brillante y partículas doradas; paleta negro, verde neón y dorado metálico. Arriba, el logo "GOL ÉLITE PRO" (ÉLITE en dorado) con corona y debajo la etiqueta "GOLES ESTÁNDAR · 81 %". Título dorado: "FIORENTINA vs CAGLIARI". Subtítulo verde: "SERIE A · LUNES 7 DE DICIEMBRE · 14:45 HORA ECUADOR". A la izquierda, una mujer joven adulta (~27 años), sonriente, de medio cuerpo, pose de presentadora deportiva, con la camiseta titular 2026-27 de la Fiorentina (edición del centenario): violeta oscuro, cuello en V con un triángulo blanco por dentro, patrón geométrico tono sobre tono de líneas entrelazadas y rombos, y el gráfico "1926-2026" bajo el cuello; a la derecha, otra con la camiseta de visita 2026-27 del Cagliari: blanca con detalles rojos y azul marino, mangas raglán con una línea diagonal en el hombro y cuello en V acanalado con un triángulo gris. Camisetas con el escudo del club, sin logos de patrocinadores ni marcas de ropa. Junto al título, el escudo oficial de cada equipo, fiel al real, sin deformar.
> En el centro, un panel negro con borde dorado titulado "ESTADÍSTICAS CLAVE", con íconos dorados y estas líneas:
> • FIORENTINA EN CASA: marca 1,17 y recibe 2,17 goles por partido (6 partidos)
> • FIORENTINA EN CASA: 3,3 goles por partido en sus partidos · CAGLIARI DE VISITA: 2,9
> • CAGLIARI DE VISITA: marca 1,00 y recibe 1,86 goles por partido (7 partidos)
> • FIORENTINA ES 16.ª CON 9 PUNTOS Y 29 GOLES EN CONTRA; CAGLIARI ES 12.º CON 16 PUNTOS
> Después, un recuadro destacado con fondo café oscuro, borde dorado brillante y un ícono de periódico, titulado "LA NOTICIA DEL PARTIDO", con el titular corto en mayúsculas "LA FIORENTINA, CON DE GEA EN DUDA, NECESITA REACCIONAR" y una o dos frases: "La Fiorentina viene de dos derrotas seguidas sin marcar (0-3 en Monza y 0-1 en Udine), donde De Gea salió lesionado del gemelo. El Cagliari solo marcó 10 goles en 13 jornadas.", y en letra muy pequeña "Fuente: Fútbol Total · Calciomercato".
> Al final, un panel destacado más grande titulado "NUESTRO PRONÓSTICO": "PROBABILIDAD OVER 1.5: 81%" (número enorme en verde neón), "Over 2.5: 58%" (más pequeño) y "MARCADOR SUGERIDO: 1-1" (grande, en dorado).
> Abajo, un botón dorado "¡SÍGUENOS!" y en letra pequeña "Over 1.5 = 2 goles o más en el partido, sin importar quién gane · +18 · Probabilidades estadísticas, no garantías". Texto en español, legible y sin errores.

**ANTI-PROMPT:** sin logos de patrocinadores, sin marcas de ropa deportiva, sin casas de apuestas; sin escudos deformados, inventados o de otros clubes; sin caras de futbolistas reales; sin poses provocativas; solo mujeres adultas; sin "apuesta segura", "dinero fácil", "gana seguro" ni promesas de ganancia; sin texto en inglés, sin letras deformadas ni números distintos a los indicados.

---
## Fuentes
- Fiorentina (camiseta titular 2026-27, centenario): https://www.footyheadlines.com/3437788331/no-more-kappa-joma-fiorentina-26-27-centenary-home-away-kits-released.html
- Cagliari (camiseta de visita 2026-27): https://www.footyheadlines.com/2026/05/new-cagliari-26-27-away-kit.html · oficial: https://cagliaricalcio.com/en/?p=24297
- Noticia y tabla: [Fútbol Total · Fiorentina vs Cagliari](https://futboltotal.futbol/partido/fiorentina-vs-cagliari-serie-a-1550219) · [Calciomercato · Udinese-Fiorentina](https://www.calciomercato.com/notizie/serie-a-udinese-fiorentina-live/blt7fa6014489da9c5f) · [FootballPredictions.com](https://footballpredictions.com/footballpredictions/serieapredictions/fiorentina-vs-cagliari-prediction-07-12-2026/)
- Calendario y horas: ver `fuente_calendario` en data/2026-12-07/pronosticos.json (SportyTrader no accesible desde la rutina).
