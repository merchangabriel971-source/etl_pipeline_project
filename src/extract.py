"""
extract.py

Este módulo se encarga de extraer los datos
desde el dataset superstore.csv.
Forma parte de la etapa "Extract" del proceso ETL.
"""

# Importamos la librería pandas para trabajar con datos
import pandas as pd


# Definimos una función llamada extract_data
# Esta función se encargará de leer el archivo CSV
def extract_data():

    # Guardamos en la variable "path" la ruta donde está el dataset
    path = "data/raw/superstore_2.csv"

    # Usamos pandas para leer el archivo CSV
    # read_csv abre el archivo y lo convierte en un DataFrame (tabla de datos)
    df = pd.read_csv(path)

    # Devolvemos el DataFrame con los datos extraídos
    return df
