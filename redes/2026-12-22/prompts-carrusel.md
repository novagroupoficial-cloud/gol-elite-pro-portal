# Prompts del carrusel · martes 22 de diciembre de 2026

Modelo oficial: `tools/plantilla-carrusel.md` (aprobado 11-oct-2026). Un prompt por partido con Over 1.5 de 80 % o más que aún no ha empezado; el partido del día primero y luego por hora. Porcentajes enteros redondeados (,5 o más sube). Pronósticos sellados a las 05:33 ECU en `data/2026-12-22/pronosticos.json`. Fechas verificadas: el 22 de diciembre de 2026 es **martes**.

Hoy solo un partido llega a 80 %: **Sporting CP vs Estoril**. Braga–Académico de Viseu (13:45 ECU) queda en 77 % (GOLES OPTIMISTAS) y no lleva prompt propio; aparece en la lámina 3 del carrusel.

Escudos: van los escudos oficiales de cada club junto a su nombre y en la camiseta de cada chica (regla de Marco, 12-oct-2026). Si el generador los deforma, pegar el PNG oficial en edición. Nada de patrocinadores, marcas de ropa ni casas de apuestas.

## 1. PARTIDO DEL DÍA · Sporting CP vs Estoril (Liga Portugal · 15:45 ECU)

> Póster deportivo vertical 4:5 (1080x1350), estilo infografía premium. Estadio de noche con reflectores verdes, césped brillante y partículas doradas; paleta negro, verde neón y dorado metálico. Arriba, el logo "GOL ÉLITE PRO" (ÉLITE en dorado) con corona y, debajo, una etiqueta "GOLES ESTÁNDAR". Título dorado: "SPORTING CP vs ESTORIL". Subtítulo verde: "LIGA PORTUGAL · MARTES 22 DE DICIEMBRE · 15:45 HORA ECUADOR". A la izquierda, una mujer joven adulta (~27 años), sonriente, de medio cuerpo, pose de presentadora deportiva, con la camiseta titular 2026-27 del Sporting CP: rayas horizontales verdes y blancas tradicionales, sin otros colores, con el escudo clásico del león del club (fuente 1); a la derecha, otra mujer joven adulta con la camiseta titular 2026-27 del Estoril Praia: base amarilla con rayas blancas, cuello y puños con detalles amarillos, blancos y azules, y el escudo del club en azul (fuente 2). Camisetas con el escudo del club, sin logos de patrocinadores ni marcas de ropa. Junto al título, el escudo oficial de cada equipo, fiel al real, sin deformar.
> En el centro, un panel negro con borde dorado titulado "ESTADÍSTICAS CLAVE", con íconos dorados y estas líneas:
> • SPORTING EN CASA: marca 2,1 y recibe 1,3 goles por partido
> • ESTORIL DE VISITA: marca 0,5 y recibe 2,5 goles por partido
> • Estoril perdió sus 6 partidos fuera (3 goles a favor, 15 en contra)
> • Sporting 3.º con 30 puntos; Estoril último con 6
> Después, un recuadro destacado con fondo café oscuro, borde dorado brillante y un ícono de periódico, titulado "LA NOTICIA DEL PARTIDO", con un titular corto en mayúsculas ("SPORTING GANÓ LOS ÚLTIMOS 5 DUELOS") y una o dos frases: "El Sporting viene de golear 0-4 en Gil Vicente. El Estoril celebró su primera victoria de liga (2-0 al Santa Clara), pero fuera aún no suma.", y en letra muy pequeña "Fuente: Futbol24 · Sportschau".
> Al final, un panel destacado más grande titulado "NUESTRO PRONÓSTICO": "PROBABILIDAD OVER 1.5: 81%" (número enorme en verde neón), "Over 2.5: 58%" (más pequeño) y "MARCADOR SUGERIDO: 1-1" (grande, en dorado).
> Abajo, un botón dorado "¡SÍGUENOS!" y en letra pequeña "Over 1.5 = 2 goles o más en el partido, sin importar quién gane · +18 · Probabilidades estadísticas, no garantías". Texto en español, legible y sin errores.

**ANTI-PROMPT:** sin logos de patrocinadores, sin marcas de ropa deportiva (ni logos de fabricante), sin casas de apuestas; sin escudos deformados, inventados o de otros clubes; sin caras de futbolistas reales; sin poses provocativas; solo mujeres adultas; sin "apuesta segura", "dinero fácil", "gana seguro" ni promesas de ganancia; sin texto en inglés, sin letras deformadas ni números distintos a los indicados.

## Fuentes
- Uniformes 2026-27: (1) Sporting CP: [Footy Headlines](https://www.footyheadlines.com/es/6425/se-ha-presentado-la-camiseta-local-del-sporting-cp-para-la-temporada-26-27.html) · (2) Estoril Praia: [Footy Headlines](https://www.footyheadlines.com/es/6498/se-acabo-kappa-ya-se-ha-presentado-la-camiseta-local-del-estoril-26-27-de-reebok.html).
- Estadísticas de local y visitante: `tools/datos.py` (control de sumas: GF casa = GC fuera, PJ casa = PJ fuera), cruzadas con la tabla de [Futbol24](https://www.futbol24.com/pt/apostas-palpites/previa/22-12-2026-sporting-gd-estoril-dica/) (Sporting 14 PJ 31-15; Estoril 13 PJ 8-23).
- Noticia: [Futbol24 · Sporting vs Estoril](https://www.futbol24.com/pt/apostas-palpites/previa/22-12-2026-sporting-gd-estoril-dica/) · [Sportschau · duelos directos](https://www.sportschau.de/live-und-ergebnisse/fussball/portugal-primeira-liga/ma12223957/sporting-cp_gd-estoril/info).
- Fecha y hora: Futbol24 (20:45 de Lisboa = 15:45 ECU) y Sportschau (21:45 de Europa central); jornada 15, Estádio José Alvalade.
