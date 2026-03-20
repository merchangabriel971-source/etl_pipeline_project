"""
load.py

Propósito:
Cargar los datos transformados en una base de datos DuckDB.

Entradas:
DataFrame limpio proveniente del proceso ETL.

Salidas:
Tabla almacenada en una base de datos DuckDB.
"""

# importar la librería duckdb para trabajar con la base de datos
import duckdb


# función que cargará los datos en la base de datos
def load_data(df):

    # crear una conexión a la base de datos DuckDB
    # si la base de datos no existe, DuckDB la crea automáticamente
    con = duckdb.connect("out/superstore.duckdb")

    # ejecutar una consulta SQL para crear una tabla llamada "sales"
    # si la tabla ya existe se reemplaza
    # se copian todos los datos del DataFrame df
    con.execute("CREATE OR REPLACE TABLE sales AS SELECT * FROM df")

    # cerrar la conexión con la base de datos
    con.close()
