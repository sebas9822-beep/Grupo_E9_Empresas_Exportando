"""Base para los indicadores de la sesión 6: lo que Antioquia vendió al exterior, por producto, país y año (2016-2025).

Lee la tabla `ant` que arma analisis.py (mercancía de origen Antioquia, sin zonas francas ni destino Colombia)
y la resume a una fila por año × partida × país de destino. No trae NIT ni nombres de empresas.

Uso (desde la raíz del repositorio, después de python resolver/scripts/analisis.py):
    python resolver/scripts/exportar_base_indicadores.py
Escribe datos/limpios/antioquia_partida_pais_anio.csv
"""
import os
import pathlib
import sys

import duckdb

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from nombres import NOMBRES  # nombres cortos en español de las partidas principales

BASE = pathlib.Path(__file__).parent
ANALISIS = os.environ.get("ANALISIS_DB", str(BASE / "analisis.duckdb"))
SALIDA = pathlib.Path("datos/limpios/antioquia_partida_pais_anio.csv")

con = duckdb.connect(ANALISIS, read_only=True)
con.register("nombres", __import__("pandas").DataFrame(list(NOMBRES.items()), columns=["HS4", "NOMBRE"]))
tabla = con.sql("""
    SELECT a.ANIO                                   AS anio,
           a.HS4                                    AS partida,
           coalesce(n.NOMBRE, 'Partida ' || a.HS4)  AS nombre_partida,
           any_value(a.SECTOR)                      AS sector,
           a.COD_PAIS                               AS cod_pais,
           any_value(p.PAIS)                        AS pais,
           round(sum(a.FOB), 2)                     AS fob_usd,
           round(coalesce(sum(a.FOB) FILTER (WHERE a.ES_ME), 0), 2) AS fob_minero_energetico_usd,
           count(*)                                 AS lineas
    FROM ant a
    LEFT JOIN paises p USING (COD_PAIS)
    LEFT JOIN nombres n USING (HS4)
    GROUP BY a.ANIO, a.HS4, n.NOMBRE, a.COD_PAIS
    HAVING sum(a.FOB) > 0
    ORDER BY anio, partida, fob_usd DESC
""").df()

SALIDA.parent.mkdir(parents=True, exist_ok=True)
tabla.to_csv(SALIDA, index=False)
print(f"{SALIDA}: {len(tabla):,} filas · {tabla.anio.min()}-{tabla.anio.max()} · "
      f"USD {tabla.fob_usd.sum() / 1e6:,.1f} M en total · {tabla.partida.nunique()} partidas · {tabla.cod_pais.nunique()} países")
print(tabla.groupby("anio").fob_usd.sum().div(1e6).round(1).to_string())
