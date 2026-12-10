# Bitácora

Una línea por decisión: qué decidimos y por qué. Lo más reciente arriba.

## Decisiones

- 2026-12-03 · Los indicadores se calculan sobre `datos/limpios/antioquia_partida_pais_anio.csv` (año × partida × país, 2016-2025) y no sobre la muestra limpia de la sesión 5 · La muestra solo tiene septiembre de 2026; la pregunta pide cada producto y diez años. La tabla sale de `resolver/` con las mismas reglas de la BD depurada.
- 2026-12-03 · La concentración se resume con la mediana entre productos (el producto típico: 73,06 % en 2025); la cifra pesada por valor (70,1 %) queda como referencia · El oro es el 40 % del valor y mueve la cifra pesada; la mediana describe mejor al producto de en medio.
- 2026-12-03 · Solo entran a la concentración los productos con USD 1 M o más en el año (225 en 2025, el 99 % del valor) · Con menos, un solo envío cambia el porcentaje. Es la misma regla de `resolver/`.
- 2026-12-03 · El cambio 2016 → 2025 se da en puntos porcentuales (−3,53), no como variación en % · La variación en % de un porcentaje confunde.
- 2026-12-03 · Los nombres de los cuatro indicadores de la ficha v2 se volvieron cifras con población y periodo: la participación «de cada país» quedó como la de EE. UU., el principal comprador, y los países «por producto», como la mediana entre productos · Un indicador es una sola cifra; las tablas por país y por producto van en el tablero.
- 2026-11-26 · Todo cambio entra por PR con `santiagom26cc` como revisor, y el merge lo hace él · Los PR #6, #7 y #8 se fusionaron antes de su revisión; la regla queda escrita en el README.
- 2026-11-26 · Los porcentajes se calculan con los valores completos y se redondean solo al final · En la guía de la S3, EE. UU. salía con 26,3 % por calcularlo con valores ya redondeados; con los completos es 26,2 % (revisión del PR #7).
- 2026-11-26 · Ficha v2: la pregunta se responde con las líneas de declaración (una fila = un producto de una declaración, con exportador, país, mes y valor FOB), sumadas a producto × país × año · La v1 listaba columnas del directorio por empresa, que no es la tabla con la que se calcula la concentración.
- 2026-11-26 · Periodo del proyecto: 2016-2025 · Diez años completos para ver la evolución de la concentración. 2024-2025 salen de la BD principal y 2016-2023 de las bases de la DIAN con las mismas reglas, validadas contra la BD principal y contra cifras publicadas. 2026 queda fuera por estar incompleto.
- 2026-11-26 · Alcance: entra la exposición directa a cada comprador (lo que se dejaría de vender si deja de comprar, sin reasignación); sigue fuera el impacto económico total · El «resolver» ya medía la exposición directa y la ficha v1 la dejaba fuera de alcance.
- 2026-11-19 · Tabla para la sesión 3: hechos de septiembre de 2026 de la BD depurada (`hechos_2026_09.parquet`, 115.049 filas) · Trae producto, país y valor por línea, lo que pide la pregunta principal.
- 2026-11-19 · La cargamos en Colab con `pd.read_parquet` en la celda 2 · La función `cargar()` del cuaderno solo lee CSV y Excel.
- 2026-11-19 · Para después: `directorio_exportadores_antioquenos.csv` · Aportaría: sector, tamaño y vínculo con Antioquia de cada empresa (se une por `NIT_EXPORTADOR`).
- 2026-11-19 · Para después: `dim_pais.parquet` y `dim_subpartida.parquet` · Aportarían: nombres de países y clasificación de productos (se unen por `COD_PAIS_DESTINO` y `SUBPARTIDA`).
- 2026-11-19 · Para después: BD principal completa (33 meses) · Aportaría: enero de 2024 a septiembre de 2026 y las banderas de calidad.
- 2026-11-19 · La BD principal para trabajar es `BD_exportaciones_Colombia_analitica` (paso 10), una capa sobre la depurada · Reúne en un solo lugar llaves, catálogos, banderas de calidad, magnitudes corregidas y panel por empresa; la depurada queda como insumo sin cambios.
- 2026-11-19 · La BD principal se versiona sin repetir los hechos: un parquet complementario por `ID_REGISTRO`, las tablas nuevas y `esquema.sql`; se arma con `python crear_bd_analitica.py` · Las 3,6 millones de líneas ya están en `bd_depurada/`; duplicarlas inflaría el repositorio y GitHub no acepta archivos de más de 100 MB.
- 2026-11-19 · Conservamos el origen "00 Departamentos varios" y lo excluimos solo en `vw_exportaciones_origen_asignado` · Son 1.251 líneas por USD 30.340 M (81 % del crudo); borrarlas rompería el cuadre con DANE y MinCIT.
- 2026-11-19 · Conservamos julio a septiembre de 2026 · El DANE ya los publicó (boletín del 4-nov-2026) y la base coincide: USD 42.301,8 M en enero-septiembre.
- 2026-11-19 · Conservamos a Maquinarias para Áreas Verdes S.A. y solo dejamos nulo su total SECOP (más de COP 100 billones, imposible) · Sí exportó (USD 2.236 a EE. UU. en dic-2025).
- 2026-11-19 · Retiramos `OFICINA` y `COD_MODALIDAD_PRECEDENTE` de la BD principal; los demás códigos sin descripción reciben un catálogo con fuente y confianza · Esas dos columnas no tienen tabla oficial ni un uso interpretable; `TIPO_USUARIO` se conserva porque su código 22 identifica hidrocarburos (25 % del FOB).
- 2026-11-19 · Los precios atípicos se marcan con la regla de Tukey en logaritmo (k = 3) por subpartida, con referencia en exportaciones comerciales · Separa lo inusual de lo imposible sin borrar; las muestras sin valor contaminaban la referencia.
- 2026-11-19 · Peso y cantidad se reconstruyen solo a 100 veces o más de la mediana, primero desde la otra magnitud y luego desde el FOB; el FOB nunca se modifica · Con 30 veces se ajustaban cafés especiales, y con FOB / precio unas flores quedaban con 499 t; el FOB es la cifra oficial.
- 2026-11-19 · Supersociedades en pesos de diciembre de 2025 con el IPC del DANE · Cada empresa reporta con un año de corte distinto (2021 a 2025) y las cifras no eran comparables.
- 2026-11-19 · Llaves primarias en todas las tablas; las 21 relaciones de la tabla de hechos se validan en cada construcción en lugar de declararse · Cada llave foránea sobre 3,6 millones de líneas crea un índice de ~47 MB (medido): el archivo pasaría de ~375 MB a ~1,3 GB.
- 2026-11-17 · Organizamos el repositorio con la plantilla del curso: ficha en el README, bitácora, diccionario, `datos/originales`, `datos/limpios`, `consultas`, `notebooks` y `tablero` · Es el estándar de Estud-IA y permite revisar el proyecto igual que los demás.
- 2026-11-17 · No publicamos el nombre ni el domicilio del comprador en el exterior, ni la dirección de las personas naturales · El repositorio es público y esos datos pueden ser de una persona. Se conservan la ciudad y el país del comprador.
- 2026-11-17 · En `datos/limpios/` solo va la BD depurada y sus copias en CSV y Excel. Las salidas de los pasos 7 y 8 pasan a `datos/intermedios/` y no se suben · Repetían la misma información (Antioquia era un pedazo de lo nacional) y traían errores que la BD depurada ya corrige.
- 2026-11-17 · `datos/originales/` guarda una muestra de 1.000 filas y no los archivos completos · Los completos pesan 1,5 GB. La plantilla pide subir una muestra cuando el archivo es muy grande.
- 2026-11-17 · El archivo `.duckdb` no se sube: se arma con `python crear_bd_depurada.py` · Pesa unos 270 MB y GitHub no acepta archivos de más de 100 MB. Sus tablas sí están en parquet.
- 2026-11-17 · Conservamos 10 líneas idénticas a otra y las marcamos con `FLAG_REGISTRO_IDENTICO` · Sin ellas, el total de 2025-T1 queda 0,28 % por debajo de la cifra oficial de MinCIT.
- 2026-11-17 · Las zonas francas colombianas son un destino aparte (código XCF), con su nombre real · No son exportaciones al exterior, y antes las 31 aparecían como «ZFP de Rionegro».
- 2026-11-17 · Persona natural es quien no tiene NIT publicado; no lo decidimos por la razón social · En septiembre de 2024 la DIAN publicó «PERSONA NATURAL» como razón social de 3.927 empresas.
- 2026-11-17 · País de destino y bandera con un solo código (ISO alfa-3) y un solo nombre · La DIAN cambió de esquema en 2025 y los nombres de 2024 vienen en mayúscula.
- 2026-11-17 · El domicilio de la empresa sale del RUES (cámara de comercio) y no de la dirección DIAN · La dirección DIAN suele ser la de la agencia de aduanas: una sola de Bogotá aparece en 1.183 NIT.
- 2026-11-17 · Empresa antioqueña = vínculo A (matrícula en una cámara de Antioquia). Exportador antioqueño = A o B (B: mercancía principalmente antioqueña) · Separa dónde está la empresa de dónde se produce lo que vende.
- 2026-11-17 · Exportador = al menos USD 1.000 FOB en el año · Es el umbral de Analdex y permite comparar con sus cifras (2.316 frente a 2.395 en 2024).
- 2026-11-17 · Minero-energético = capítulos 26 y 27, oro, plata, platino, ferroníquel y piedras preciosas · Con esa lista la serie cuadra con la de MinCIT a menos del 0,25 % por trimestre.
- 2026-11-17 · Solo usamos fuentes oficiales abiertas · Kaggle y MEData no tienen exportaciones por empresa, y Legiscomex, BACEX y Datasur son de pago ([docs/fuentes.md](docs/fuentes.md)).

## Limpieza (desde la sesión 4)

El detalle con el FOB afectado está en [docs/limpieza_bd_depurada.md](docs/limpieza_bd_depurada.md) y en [docs/log_bd_depurada.csv](docs/log_bd_depurada.csv).

### Cuaderno de limpieza de la muestra (sesión 5, `notebooks/02_limpieza.ipynb`)

Líneas de la celda 10. Ninguna regla quita filas: no hay copias exactas ni la misma línea repetida, y lo demás se corrige sin perder filas. Conciliación: original 1.000 = limpias 1.000 + quitadas 0 + a revisión 0 (cuadra).

- Copias exactas · 0 filas · quitar · La misma línea de una declaración registrada dos veces
- Misma línea con contenido distinto · 0 filas · revisar · Si el mismo formulario y serie aparece dos veces con datos distintos, no sabemos cuál es la buena
- Valor FOB en cero o negativo · 0 filas · revisar · Una exportación sin valor no se puede sumar; no se inventa el valor
- Peso neto mayor que el bruto · 0 filas · revisar · El peso sin empaque no puede ser mayor que con empaque
- Quitar la columna FECHA_PROCESO · 0 filas · corregir · Tiene un solo valor en todas las filas (202609): no distingue ninguna línea (regla de Julio César)
- Fecha imposible · 0 filas · revisar · La fecha no existe o no tiene el formato AAAAMMDD; no se inventa (regla de Julio César)
- Reemplazar en TIPO_DESPACHO: Correción -> Corrección · 6 filas · corregir · Error de digitación de la DIAN: es la misma categoría
- Código COD_REGION_ORIGEN con 2 dígitos · 141 filas · corregir · El departamento de origen es un código de 2 dígitos: Antioquia es 05, no 5
- Código COD_DPTO_EXPORTADOR con 5 dígitos · 118 filas · corregir · El municipio es un código DIVIPOLA de 5 dígitos: Medellín es 05001, no 5001
- Unificar escritura de ADUANA_DESPACHO · 887 filas · corregir · Espacios dobles o al borde del texto: el mismo nombre se vería como dos
- Unificar escritura de ADUANA_SALIDA · 968 filas · corregir · Espacios dobles o al borde del texto: el mismo nombre se vería como dos
- Unificar escritura de RAZON_SOCIAL_EXPORTADOR · 351 filas · corregir · Espacios dobles o al borde del texto: el mismo nombre se vería como dos
- Unificar escritura de RAZON_SOCIAL_DECLARANTE · 323 filas · corregir · Espacios dobles o al borde del texto: el mismo nombre se vería como dos
- NIT 0 a vacío · 5 filas · corregir · Persona natural: la DIAN oculta su documento. Vacío = no se publica, no es un NIT
- Cifra antes · después · por qué: la consulta 1 sobre la muestra (origen Antioquia al exterior) da 0 líneas en el original y 140 líneas (USD 0,407 M) en la base limpia · En el original el código de Antioquia viene como 5 y la consulta filtra el texto '05'.

### Base completa (paso 9 del pipeline)

- Persona natural por NIT y líneas de septiembre de 2024 atribuidas a su empresa · 107.212 líneas (USD 4.102 M) · La DIAN enmascaró la razón social de 3.927 empresas.
- NIT sin dígito de verificación ni ceros a la izquierda; NIT «0» de personas naturales a vacío · 16.714 líneas de personas naturales · Un mismo NIT debe escribirse igual en todas las tablas.
- Nombre y domicilio del comprador retirados; dirección de personas naturales vacía · 3.611.689 líneas con comprador y 67 con dirección de persona · Datos personales en un repositorio público.
- Zonas francas con código propio (XCF) y nombre real · 38.520 líneas (USD 2.616 M) · Todas aparecían como «ZFP de Rionegro», y 2 con el código de Puerto Rico.
- Países y banderas homologados a ISO alfa-3 · 1.302.673 líneas de 2024 · Dos esquemas de códigos (2024 frente a 2025).
- Errores de digitación («Correción», «despúes», «Unico») · 1.030.911 líneas, más «Único» en todas · Errores de la fuente.
- Espacios dobles, tabulaciones, comillas y entidades HTML («&#304STANBUL») · 3.574.240 líneas · Textos sucios que impiden agrupar.
- Códigos con ceros a la izquierda («2» → «002») · 24.736 líneas en modalidad · El mismo código escrito de dos formas.
- «0» que significa «no aplica» pasa a vacío; las 1.690 líneas sin formulario se conservan · casi todas las líneas · Un cero se confunde con un dato.
- Fechas como texto pasan a tipo fecha · todas las líneas · Para poder filtrar y ordenar por fecha.
- Peso en cero, marcado con `FLAG_PESO_CERO` · 33 líneas · Dato a revisar; no se borra.
- Columnas redundantes o casi vacías retiradas de la tabla de hechos · de 99 a 61 columnas · Repetían otras columnas o el directorio.
- Una razón social por NIT (la más reciente) y sus variantes en `NOMBRES_EN_FUENTE` · 332 NIT con varios nombres; 119 toman el del RUES · La misma empresa aparecía con varios nombres.
- Revisiones sin hallazgos: FOB ≤ 0, peso neto > bruto, fechas inválidas, tasa de cambio fuera de rango, doble conteo de correcciones · 0 líneas · Se verificó y no hizo falta corregir.

Retos avanzados de la sesión 4, sobre los hechos de septiembre de 2026 (115.049 líneas). Hoy no se borra nada: se detecta y se cuenta; la limpieza con pandas es el jueves, desde el original. El detalle está en [retos/S4_retos_avanzados.md](retos/S4_retos_avanzados.md).

- Origen Antioquia con destino Colombia (COL) · 220 líneas (USD 86.409) · Se excluyen de «vendido al exterior»: el comprador está en Medellín o Bogotá y la mercancía no sale del país. La bandera `ES_DESTINO_ZONA_FRANCA` no las quita, así que la definición lleva también `COD_PAIS_DESTINO <> 'COL'` (A1).
- Ciudad del comprador con un carácter dañado («MEDELL�N») · 140 líneas; ninguna dentro del filtro de la consulta 1 · No afecta la pregunta (no se agrupa por ciudad); se normaliza el jueves con pandas (A1).
- Partidas con 3 países o menos · 318 de 566 partidas (6,7 % del FOB) · No entran al indicador, porque en ellas la concentración en 3 países da 100 % por construcción; se reportan aparte con su número de países y la parte del comprador principal (A2).
- Partidas con 4 países o más pero menos de USD 100.000 en el mes · 81 partidas · No entran al indicador: un envío pequeño mueve su cifra; se cuentan aparte (A2).
- Llave de la tabla de países · 0 repetidos en 215 códigos · Antes de cada unión se comprueba que la llave no se repite y se cuentan las líneas antes y después: un código repetido (Estados Unidos) inflaría la unión en 7.742 líneas y USD 320,3 M sin dar error (A4).
- Una partida domina el valor (7108, oro) · 170 líneas, 55,0 % del FOB · Se reporta aparte: decide el total y la ponderada; sin ella, la concentración en 3 países baja de 53,0 % a 44,6 % (A5).

## Limpieza de la BD principal (paso 10)

El detalle está en [docs/bd_principal_capa_analitica.md](docs/bd_principal_capa_analitica.md) y en [docs/log_bd_analitica.csv](docs/log_bd_analitica.csv).

- Precio por kilo atípico (`FLAG_PRECIO_KG_ATIPICO`) · 80.836 líneas · Tukey en logaritmo, k = 3, por subpartida o SA6.
- Precio por unidad atípico (`FLAG_CANTIDAD_ATIPICA`) · 90.072 líneas · Cantidades imposibles para su producto y unidad.
- Cualquiera de las dos (`FLAG_ATIPICO`) · 113.790 líneas (USD 998 M, 0,70 % del FOB) · Filtro recomendado para análisis de precios.
- Peso reconstruido · 5.742 líneas · Error de unidades o decimales en exportaciones comerciales (100 veces o más de la mediana, o peso en cero).
- Cantidad reconstruida · 6.534 líneas · Mismo criterio; el FOB no cambia y los originales se conservan.
- Posible error de FOB marcado y sin ajustar · 2.784 líneas (USD 15,7 M) · Precio por kilo y por unidad extremos a la vez: no se sabe qué campo falla.
- Zona franca nula a FALSO · 5 líneas de Namibia · Su código ISO "NA" se leyó como nulo.
- Total SECOP imposible a nulo · 1 NIT · Valor mayor a COP 100 billones.
- Directorio: año de renovación 0 a nulo, entidades HTML y comillas, FOB anual nulo a 0 · 7.861 valores · Restos de formato.
- Ciudad del comprador normalizada (aproximada) · 21.460 → 17.729 combinaciones ciudad-país · Texto libre con tildes, códigos postales y estados; 2.051 NIT quedan por completar.
- Columnas retiradas: `OFICINA` y `COD_MODALIDAD_PRECEDENTE` · 51.467 líneas con valor · Sin tabla oficial.

## Uso de IA

- Le pedimos a Claude resolver los retos avanzados de la sesión 4 (A1 a A5) sobre los hechos de septiembre de 2026, con una consulta por pregunta y su cifra de control · Aceptamos la definición 1 de origen Antioquia, la partida como producto, la regla de 4 países y USD 100.000, y reportar la mediana con el oro aparte; A6 lo hacemos en la sala sin IA y cada reto lo firma quien lo explica · Claude corrió cada consulta sobre el parquet del repositorio y cruzó los totales con la consulta 1 (26.152 líneas, USD 1.220,1 M); nosotros las volvemos a correr en Colab, prediciendo antes cada número.
- Le pedimos a varias IAs (DeepSeek, Gemini, Grok, Kimi y Claude Opus) que buscaran fuentes de datos de empresas exportadoras · Aceptamos solo fuentes oficiales con NIT y descartamos las de pago y las que no tenían exportaciones · Abrimos cada fuente y dejamos la lista con enlaces en [docs/fuentes.md](docs/fuentes.md).
- Le pedimos a Claude (Anthropic) el código que descarga y une las fuentes (pasos 1 a 8 de `pipeline/`) · Aceptamos el proceso y la regla de domicilio por RUES · Lo verificamos cuadrando los totales con MinCIT, MinAgricultura y Analdex.
- Le pedimos a Claude que depurara la base (paso 9) y organizara el repositorio con la plantilla del curso · Aceptamos las reglas de limpieza. Cambiamos dos cosas: no borrar las 10 líneas idénticas, porque sin ellas el total no cuadra con MinCIT, y quitar el nombre y el domicilio del comprador por la regla de datos personales · Lo verificamos con conteos antes y después, llaves sin huérfanos, el cuadre con MinCIT y las cifras de control de `consultas/`.
- Le pedimos a Claude un diagnóstico de la BD depurada y una capa de preparación para analizarla (paso 10, BD principal) · Aceptamos las 10 propuestas con cambios: no borrar "Departamentos varios", la empresa del SECOP imposible ni julio a septiembre de 2026; no tocar el FOB; subir el umbral de ajuste de 30 a 100 veces la mediana · Lo verificamos con aserciones (mismas líneas y FOB que la depurada), cuadre con DANE y MinCIT, revisión manual de casos ajustados (café, flores, plásticos), cero huérfanos y una reconstrucción idéntica desde los parquet del repositorio.
- Le pedimos a Claude diligenciar la guía 2 de la sesión 3 (dos consultas por PR) con la BD depurada · Aceptamos la tabla de hechos de septiembre de 2026 y el filtro de origen Antioquia sin zonas francas ni destino Colombia · Lo verificamos corriendo las consultas sobre el archivo de GitHub: 115.049 filas, 26.152 filtradas y 109 países que suman esas 26.152.
- Le pedimos a Claude explicar paso a paso cómo se resolvió la pregunta de concentración de las exportaciones de Antioquia por país y producto (2016-2025), con las consultas en el formato de la guía 2 · Aceptamos traer 2016-2023 de las bases mensuales de la DIAN con las mismas reglas de la BD principal, y medir la vulnerabilidad como la pérdida directa si un comprador deja de importar · Lo verificamos con el cuadre contra la BD principal en enero y julio de 2024 (5.641 combinaciones, 0 diferencias), los totales anuales frente a cifras publicadas y un segundo cálculo en pandas del dato a confirmar (225 productos, 70,1 % ponderado, 73,1 % mediana). Queda en [resolver/](resolver/).
- Le pedimos a una IA adaptar el cuaderno `02_limpieza` de la plantilla del curso a nuestra muestra, conservando las dos reglas de Julio César · Qué aceptamos o cambiamos: PENDIENTE (lo escribe el equipo después de revisarlo) · Lo verificamos con la conciliación (1.000 = 1.000 + 0 + 0), con «Reiniciar y ejecutar todo» y comparando cada regla con las de la base completa (paso 9).
- Le pedimos a Claude aplicar los comentarios del profe sobre los PR #6 a #8 y sobre la formulación · Decidimos nosotros el periodo (2016-2025) y el alcance (entra la exposición directa, no el impacto económico total); Claude redactó la ficha v2 y las correcciones · Lo verificamos recalculando el porcentaje de EE. UU. sobre el parquet de septiembre de 2026 con los valores completos (26,25 % → 26,2 %) y revisando que la ficha, el «resolver» y la bitácora digan el mismo periodo y el mismo alcance.
- Le pedimos a una IA adaptar el cuaderno `03_indicadores` de la plantilla del curso a nuestra base y armar la base de indicadores con `resolver/scripts/exportar_base_indicadores.py` · Qué aceptamos o cambiamos: PENDIENTE (lo escribe el equipo después de revisarlo) · Lo verificamos: los cuatro indicadores coinciden con SQL o con una cuenta a mano, y las cifras son las de `resolver/` (73,1 %, 70,1 %, 28,9 % y 145 países en 2025).
