# importar la librería pandas para trabajar con DataFrames
import pandas as pd

# importar la función transform_data que queremos probar
from src.transform import transform_data


# función de prueba para verificar que las ventas sean positivas
def test_sales_positive():

    # crear datos de prueba simulados
    data = {
        "Sales": [10, 20, 30],  # valores de ventas positivos
        "Quantity": [1, 2, 3],  # cantidades de productos
        "Order Date": ["2020-01-01"] * 3,  # fecha repetida 3 veces
        "Ship Date": ["2020-01-02"] * 3   # fecha repetida 3 veces
    }

    # convertir el diccionario en un DataFrame de pandas
    df = pd.DataFrame(data)

    # aplicar la función de transformación del pipeline
    result = transform_data(df)

    # verificar que todas las ventas sean mayores o iguales a 0
    # si alguna es negativa el test fallará
    assert (result["Sales"] >= 0).all()
