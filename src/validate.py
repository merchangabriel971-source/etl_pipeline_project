"""
validate.py

Propósito:
Validar la calidad de los datos antes de cargarlos o analizarlos.

Entradas:
DataFrame limpio proveniente del proceso de transformación.

Salidas:
Advertencias o errores si existen problemas de calidad en los datos.
"""


# función que valida la calidad del DataFrame
def validate_data(df):

    # verificar si existen valores nulos en el dataset
    # isnull() detecta valores vacíos
    # sum() cuenta cuántos hay por columna
    # el segundo sum() suma todos los nulos del DataFrame
    if df.isnull().sum().sum() > 0:

        # mostrar advertencia si existen valores faltantes
        print("Advertencia: existen valores nulos")

    # verificar si existen ventas negativas en la columna Sales
    if (df["Sales"] < 0).any():

        # si existe al menos una venta negativa, lanzar un error
        # esto detiene el pipeline porque los datos son inválidos
        raise ValueError("Existen ventas negativas")

    # verificar si existen cantidades menores o iguales a cero
    if (df["Quantity"] <= 0).any():

        # si existe una cantidad inválida se lanza un error
        raise ValueError("Existen cantidades inválidas")
