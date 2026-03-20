"""
transform.py

Propósito:
Limpiar y transformar los datos del dataset Superstore.

Entradas:
DataFrame con datos crudos del CSV.

Salidas:
DataFrame limpio y listo para análisis.
"""

# importar la librería pandas para trabajar con datos
import pandas as pd


# función que recibirá un DataFrame y aplicará transformaciones
def transform_data(df):

    # convertir la columna "Order Date" a formato de fecha
    # esto permite hacer análisis temporal como ordenar o filtrar por fechas
    df["Order Date"] = pd.to_datetime(df["Order Date"])

    # convertir la columna "Ship Date" a formato de fecha
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    # eliminar filas donde la columna "Sales" tenga valores nulos (NaN)
    # subset indica que solo revisamos la columna Sales
    df = df.dropna(subset=["Sales"])

    # eliminar filas donde las ventas sean negativas
    # solo se conservan las filas donde Sales es mayor o igual a 0
    df = df[df["Sales"] >= 0]

    # devolver el DataFrame limpio después de aplicar las transformaciones
    return df
