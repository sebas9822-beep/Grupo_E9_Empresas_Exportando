# notebooks

Cuadernos de Google Colab del proyecto.

- `01_consultas.ipynb`: carga la muestra de la DIAN y le hace consultas SQL (DuckDB), con sus cifras de control. Al final consulta la BD depurada directamente desde GitHub. Para abrirlo en Colab: [colab.research.google.com/github/sebas9822-beep/Grupo_E9_Empresas_Exportando/blob/main/notebooks/01_consultas.ipynb](https://colab.research.google.com/github/sebas9822-beep/Grupo_E9_Empresas_Exportando/blob/main/notebooks/01_consultas.ipynb).
- `02_limpieza.ipynb` (sesión 5): parte de la muestra de `datos/originales/` y aplica las reglas una por una (dos de Julio César y las del equipo). Conciliación: 1.000 = 1.000 limpias + 0 quitadas + 0 a revisión. Deja `datos/limpios/exportaciones_muestra_limpio.csv` y `…_revision.csv`. La limpieza de la base completa está en `pipeline/p09_bd_depurada.py` y en [docs/limpieza_bd_depurada.md](../docs/limpieza_bd_depurada.md).
- `03_indicadores.ipynb` (sesión 6): los cuatro indicadores con su ficha, uno «no calculable», lo que quedó a revisión, las cuatro comprobaciones y los dos cortes del tablero, sobre `datos/limpios/antioquia_partida_pais_anio.csv`. Deja `tablero/antioquia_concentracion_por_producto.csv`.
