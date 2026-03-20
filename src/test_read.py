# Importamos la librería pandas y le damos el alias pd
import pandas as pd

# Usamos la funcion read_csv() de pandas para leer el dataset
# pandas abrira el archivo y lo convertira en dataframe (Tabla de datos) 
# y el resultado se guarda en la variable df
# se utiliza quotechar para que pandas sepa que las comillas en csv
# solo estan protegiendo el texto y no separan en columnas
df = pd.read_csv("data/raw/superstore_2.csv", encoding="utf-8", quotechar='"')

# Mostramos las primeras 5 filas del dataset
# Esto sirve para verificar que el archivo se cargó correctamente
print(df.head())
# shape sirve para saber cuantas filas y columnas hay
print(df.shape) 
# info me muestra tipos de datos, columnas, valores nulos, etc.
print(df.info())