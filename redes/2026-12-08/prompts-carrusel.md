# Prompts de carrusel · martes 8 de diciembre de 2026

Modelo oficial: `tools/plantilla-carrusel.md`. Un prompt completo por partido de Over 1.5 de 80 % o más (redondeado) que aún no empieza al publicar, en orden de hora, con el partido del día primero. Pronósticos sellados a las 05:28 ECU. El 8-dic-2026 es martes (verificado). Estadísticas: tablas de local y visitante verificadas con control de sumas (fuentes en `tools/datos.py`). Noticia de `data/2026-12-08/noticias.json` (previa abierta citada).
**Hoy entra 1 partido en el carrusel:** Universitario–Alianza Lima (81 %, GOLES ESTÁNDAR). Los otros dos del día (América–Bucaramanga 75 % y Millonarios–Deportivo Cali 63 %) no llegan a 80 % y no llevan prompt.

**Uniformes:** camisetas titulares 2026 verificadas en la web (fuentes al final): la crema de Universitario y la blanquiazul a rayas de Alianza Lima; no chocan entre sí. Escudos oficiales SÍ (si el generador los deforma, pegar el PNG oficial en edición). Sin patrocinadores ni marcas de ropa.

---
## 1. Universitario vs Alianza Lima · 18:00 ECU · GOLES ESTÁNDAR 81 % · PARTIDO DEL DÍA

> Póster deportivo vertical 4:5 (1080x1350), estilo infografía premium. Estadio de noche con reflectores verdes, césped brillante y partículas doradas; paleta negro, verde neón y dorado metálico. Arriba, el logo "GOL ÉLITE PRO" (ÉLITE en dorado) con corona y debajo la etiqueta "GOLES ESTÁNDAR · 81 %". Título dorado: "UNIVERSITARIO vs ALIANZA LIMA". Subtítulo verde: "LIGA 1 PERÚ · FINAL DE IDA · MARTES 8 DE DICIEMBRE · 18:00 HORA ECUADOR". A la izquierda, una mujer joven adulta (~27 años), sonriente, de medio cuerpo, pose de presentadora deportiva, con la camiseta titular 2026 de Universitario de Deportes: color crema, cuello y puños en guinda, tela con un patrón discreto de letras "U" tono sobre tono; a la derecha, otra con la camiseta titular 2026 de Alianza Lima: rayas verticales azul marino intenso y blanco, detalles en rojo y cuello dividido en azul marino y blanco. Camisetas con el escudo del club, sin logos de patrocinadores ni marcas de ropa. Junto al título, el escudo oficial de cada equipo, fiel al real, sin deformar.
> En el centro, un panel negro con borde dorado titulado "ESTADÍSTICAS CLAVE", con íconos dorados y estas líneas:
> • UNIVERSITARIO EN CASA: marca 2,22 y recibe 1,22 goles por partido (9 partidos)
> • UNIVERSITARIO EN CASA: 3,4 goles por partido en sus partidos · ALIANZA LIMA DE VISITA: 2,6
> • ALIANZA LIMA DE VISITA: marca 1,38 y recibe 1,25 goles por partido (8 partidos)
> • EN 2026 UNIVERSITARIO GANÓ LOS DOS CLÁSICOS: 1-0 Y 2-1
> Después, un recuadro destacado con fondo café oscuro, borde dorado brillante y un ícono de periódico, titulado "LA NOTICIA DEL PARTIDO", con el titular corto en mayúsculas "SE DEFINE EL CAMPEÓN DEL PERÚ" y una o dos frases: "Ida de la final en el Monumental; la vuelta es el domingo 13 en Matute. Universitario llegó tras vencer 3-1 a Sport Huancayo.", y en letra muy pequeña "Fuente: Caretas · Ahora".
> Al final, un panel destacado más grande titulado "NUESTRO PRONÓSTICO": "PROBABILIDAD OVER 1.5: 81%" (número enorme en verde neón), "Over 2.5: 58%" (más pequeño) y "MARCADOR SUGERIDO: 1-1" (grande, en dorado).
> Abajo, un botón dorado "¡SÍGUENOS!" y en letra pequeña "Over 1.5 = 2 goles o más en el partido, sin importar quién gane · +18 · Probabilidades estadísticas, no garantías". Texto en español, legible y sin errores.

**ANTI-PROMPT:** sin logos de patrocinadores, sin marcas de ropa deportiva, sin casas de apuestas; sin escudos deformados, inventados o de otros clubes; sin caras de futbolistas reales; sin poses provocativas; solo mujeres adultas; sin "apuesta segura", "dinero fácil", "gana seguro" ni promesas de ganancia; sin texto en inglés, sin letras deformadas ni números distintos a los indicados.

---
## Fuentes
- Universitario (camiseta titular 2026, crema con guinda): https://panamericana.pe/deportes/460799-tetracampeonato-universitario-deportes-lanzo-camiseta-2026 · https://eltiempo.pe/deportes/alianza-lima-y-universitario-presentan-sus-camisetas-2026-para-afrontar-la-nueva-temporada-de-la-liga-1/
- Alianza Lima (camiseta titular 2026, rayas azul marino y blanco): https://www.footyheadlines.com/es/presentacion-de-la-camiseta-local-del-alianza-lima-2026.html · https://eltiempo.pe/deportes/alianza-lima-y-universitario-presentan-sus-camisetas-2026-para-afrontar-la-nueva-temporada-de-la-liga-1/
- Noticia: [Caretas · final de la Liga 1](https://caretas.pe/deportes/universitario-alianza-lima-final-liga-1/) · [Ahora · Universitario 3-1 Sport Huancayo](https://ahora.com.pe/deportes/universitario-vencio-sport-huancayo-final-alianza-lima)
- Calendario y horas: ver `fuente_calendario` en data/2026-12-08/pronosticos.json (SportyTrader no accesible desde la rutina).
