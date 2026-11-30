# Prompts de carrusel · lunes 30 de noviembre de 2026

Modelo oficial: `tools/plantilla-carrusel.md`. Un prompt completo por partido de Over 1.5 de 80 % o más (redondeado) que aún no empieza al publicar, en orden de hora, con el partido del día primero. Pronósticos sellados a las 05:38 ECU. El 30-nov-2026 es lunes (verificado). Estadísticas: tablas de local y visitante verificadas con control de sumas (fuentes en `tools/datos.py`, resultados sumados hasta el domingo 29-nov). Noticia de `data/2026-11-30/noticias.json` (previas abiertas de Tuttosport, BergamoNews y Oddslot).
**Hoy solo 1 partido entra en el carrusel**: Lecce–Atalanta (GOLES ESTÁNDAR, 83 %), que es el partido del día. Los otros 5 partidos del día están por debajo de 80 % (Benfica–Famalicão 77 %, Espanyol–Getafe 74 %, Cagliari–Milan 72 %, Casa Pia–Braga 72 %, Mushuc Runa–Técnico Universitario 65 %) y no llevan prompt.

**Uniformes:** local con su camiseta local 2026-27 y visitante con la local (no hay choque de colores: rojo y amarillo contra negro y azul). Ambos verificados en la web (fuentes al final). Escudos oficiales SÍ (si el generador los deforma, pegar el PNG oficial en edición). Sin patrocinadores ni marcas de ropa.

## 1. Lecce vs Atalanta · 12:30 ECU · GOLES ESTÁNDAR 83 % · PARTIDO DEL DÍA

> Póster deportivo vertical 4:5 (1080x1350), estilo infografía premium. Estadio de noche con reflectores verdes, césped brillante y partículas doradas; paleta negro, verde neón y dorado metálico. Arriba, el logo "GOL ÉLITE PRO" (ÉLITE en dorado) con corona y debajo la etiqueta "GOLES ESTÁNDAR · 83 %". Título dorado: "LECCE vs ATALANTA". Subtítulo verde: "SERIE A · LUNES 30 DE NOVIEMBRE · 12:30 HORA ECUADOR". A la izquierda, una mujer joven adulta (~27 años), sonriente, de medio cuerpo, pose de presentadora deportiva, con la camiseta local del Lecce: camiseta a franjas verticales rojas y amarillas, cuello polo y detalles azul marino; a la derecha, otra con la camiseta local de la Atalanta: camiseta a rayas verticales negras y azules (azul medio), con pantalón y medias negros. Camisetas con el escudo del club, sin logos de patrocinadores ni marcas de ropa. Junto al título, el escudo oficial de cada equipo, fiel al real, sin deformar.
> En el centro, un panel negro con borde dorado titulado "ESTADÍSTICAS CLAVE", con íconos dorados y estas líneas:
> • LECCE EN CASA: marca 1,00 y recibe 2,40 goles por partido (5 partidos)
> • LECCE EN CASA: 3,4 goles por partido en sus partidos · ATALANTA DE VISITA: 3,0
> • ATALANTA DE VISITA: marca 1,20 y recibe 1,80 goles por partido (5 partidos)
> • LECCE, 15.º CON 10 PUNTOS · ATALANTA, 12.ª CON 15 PUNTOS
> Después, un recuadro destacado con fondo café oscuro, borde dorado brillante y un ícono de periódico, titulado "LA NOTICIA DEL PARTIDO", con el titular corto en mayúsculas "UN LECCE EN CAÍDA RECIBE A UNA ATALANTA CON CINCO BAJAS Y GOLES EN SUS ÚLTIMOS PARTIDOS" y una o dos frases: "El Lecce sumó solo 1 punto de los últimos 15, con 13 goles en contra. La Atalanta viene de empatar 4-4 con el Inter y de remontar 3-2 en la Conference, y ganó sus tres últimas visitas a Via del Mare.", y en letra muy pequeña "Fuente: Tuttosport · Oddslot".
> Al final, un panel destacado más grande titulado "NUESTRO PRONÓSTICO": "PROBABILIDAD OVER 1.5: 83%" (número enorme en verde neón), "Over 2.5: 60%" (más pequeño) y "MARCADOR SUGERIDO: 1-1" (grande, en dorado).
> Abajo, un botón dorado "¡SÍGUENOS!" y en letra pequeña "Over 1.5 = 2 goles o más en el partido, sin importar quién gane · +18 · Probabilidades estadísticas, no garantías". Texto en español, legible y sin errores.

**ANTI-PROMPT:** sin logos de patrocinadores, sin marcas de ropa deportiva, sin casas de apuestas; sin escudos deformados, inventados o de otros clubes; sin caras de futbolistas reales; sin poses provocativas ni ropa reveladora; sin "apuesta segura", "dinero fácil", "gana seguro" ni promesas de ganancia; sin texto en inglés; sin cifras distintas de las indicadas; sin la palabra "tarjeta".

## Fuentes
- Calendario: https://www.fantacalcio.it/serie-a/calendario/13/2026-27/lecce-atalanta/18079 · https://www.sport-flash.com/sports/football/it/events/serie-a-2026-2027/lecce-atalanta (18:30 en Italia = 12:30 Ecuador; lunes 30-nov-2026).
- Estadísticas: `tools/datos.py` (ITA, tablas casa/fuera con control de sumas, resultados hasta el domingo 29-nov).
- Posiciones y racha: https://oddslot.com/football/match/serie-a/lecce/atalanta/30-nov-2026/ (Lecce 15.º, 10 pts; Atalanta 12.ª, 15 pts, confirmado también por Tuttosport).
- Noticia: https://www.tuttosport.com/news/calcio/serie-a/2026/11/30-152892074/lecce-atalanta_probabili_formazioni_aggiornate_e_diretta_dove_si_vede_in_tv_e_streaming · https://www.bergamonews.it/2026/11/30/prepartita-probabili-formazioni-lecce-atalanta-giornata-13-serie-a-2026-27/941140
- Uniforme Lecce 2026-27 (local): https://www.footyheadlines.com/3670764410/adidas-lecce-26-27-home-kit-released-no-more-in-house-kits.html
- Uniforme Atalanta 2026-27 (local): https://en.atalanta.it/news/atalanta-and-new-balance-unveil-home-kit-for-2026-27-season (visitante, blanca: https://en.atalanta.it/news/atalanta-and-new-balance-unveil-away-kit-for-2026-27-season)
