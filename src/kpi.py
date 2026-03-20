import pandas as pd

def calcular_kpis(ruta_archivo):
    df = pd.read_csv(ruta_archivo)

    kpis = {}

    # KPI 1: Ventas Totales
    kpis["ventas_totales"] = df['Sales'].sum()

    # KPI 2: Ganancia Total
    kpis["ganancia_total"] = df['Profit'].sum()

    # KPI 3: Promedio de ventas
    kpis["promedio_ventas"] = df['Sales'].mean()

    # KPI 4: Categoría más vendida
    kpis["categoria_top"] = df.groupby('Category')['Sales'].sum().idxmax()

    # KPI 5: Producto más vendido
    kpis["producto_top"] = df.groupby('Product Name')['Sales'].sum().idxmax()

    return kpis


def guardar_kpis(kpis, ruta_salida):
    df_kpi = pd.DataFrame(list(kpis.items()), columns=['KPI', 'Valor'])
    df_kpi.to_csv(ruta_salida, index=False)
