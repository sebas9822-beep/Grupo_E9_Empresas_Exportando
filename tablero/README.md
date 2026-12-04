# Tablero

> **Sesión 7.** Llena cada sección. Si algo todavía no está, escribe **PENDIENTE:** y qué falta. Nada de datos personales en las capturas.

## 1. Para quién y qué decide

- **Usuario:** consultoras que acompañan a empresas exportadoras de Antioquia (Cámara de Comercio, ProColombia, áreas comerciales) y las mismas empresas. Deciden en qué productos buscar nuevos mercados.
- **Título del tablero (la pregunta del usuario):** ¿Qué tanto dependen de pocos países los productos que vende Antioquia?

## 2. Dónde verlo

- **Herramienta:** PENDIENTE: Data Studio (antes Looker Studio) o Power BI. La elige el equipo y la anota en la hoja Equipos.
- **Datos del tablero:** [`antioquia_concentracion_por_producto.csv`](antioquia_concentracion_por_producto.csv), una fila por producto y año (2.108 filas, 2016-2025). Sale de la celda 15 de [`notebooks/03_indicadores.ipynb`](../notebooks/03_indicadores.ipynb).
- **Enlace de solo lectura (Data Studio):** PENDIENTE.
- **Capturas (Power BI, o respaldo):** PENDIENTE: subir las imágenes a esta carpeta y nombrarlas aquí (`captura_1.png`, …). La foto del boceto en papel va como `boceto.jpg`.

## 3. Qué tiene

Propuesta para el boceto. PENDIENTE: ajustarla a lo que el equipo dibuje en papel.

| Pieza | Qué muestra (con su unidad) | Filtro y periodo |
|---|---|---|
| Tarjeta 1 | Concentración típica en los tres principales compradores: 73,06 % | Productos de USD 1 M o más · 2025 |
| Tarjeta 2 | Participación de Estados Unidos en las ventas al exterior: 28,93 % | Todo lo vendido al exterior · 2025 |
| Tarjeta 3 | Países compradores del producto típico: 18 países | Productos de USD 1 M o más · 2025 |
| Tarjeta 4 | Cambio de la concentración típica: −3,53 puntos porcentuales | 2016 → 2025 |
| Gráfico 1 (barras: comparar) | Los diez productos que más vende Antioquia y el % de cada uno que va a sus tres primeros compradores | 2025 |
| Gráfico 2 (líneas: tiempo) | Concentración típica de cada año, en % | 2016 a 2025 |
| Filtro | Sector del producto | — |

## 4. Conciliación: el tablero dice lo mismo que el cuaderno

| Indicador | Cuaderno (`03_indicadores`) | Tablero | ¿Coincide? | Si no: por qué y qué revisé |
|---|---|---|---|---|
| Concentración típica en los tres principales compradores | 73,06 % | PENDIENTE | | |
| Participación de Estados Unidos en las ventas al exterior | 28,93 % | PENDIENTE | | |
| Países compradores del producto típico | 18 países | PENDIENTE | | |
| Cambio de la concentración típica, 2016 → 2025 | −3,53 puntos porcentuales | PENDIENTE | | |

**Cifra de control:** 225 productos en 2025 en el cuaderno · PENDIENTE en el tablero.

Si no coincide, revisa en este orden: mismas filas (filtros), mismo periodo, misma unidad, misma agregación (suma, promedio, recuento). El redondeo, al final.

## 5. Prueba de lectura

Alguien del equipo que **no** armó el tablero lo abre y responde sin ayuda:

| Pregunta del usuario | ¿La respondió sin ayuda? | Lo que cambiamos |
|---|---|---|
| ¿Cuál es la cifra principal? | PENDIENTE | |
| ¿Qué cambia si muevo el filtro? | PENDIENTE | |

## 6. Límites

Lo que este tablero no muestra o no permite afirmar:

- No dice **por qué** un producto depende de pocos países ni qué pasará después: muestra lo que pasó de 2016 a 2025.
- La exposición a un comprador es directa: lo que se dejaría de vender si ese país deja de comprar, sin suponer que esas ventas se van a otros mercados.
- Los productos con menos de USD 1 M en el año no entran a la concentración.
- 0 filas a revisión en la limpieza: ningún indicador cambia por eso.
