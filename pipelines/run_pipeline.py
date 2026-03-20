"""
run_pipeline.py

Pipeline principal del proceso ETL.
Este script ejecuta todas las fases:
extracción, transformación, validación y carga.
"""

# importar función que extrae los datos del CSV
from src.extract import extract_data

# importar función que limpia y transforma los datos
from src.transform import transform_data

# importar función que valida calidad de datos
from src.validate import validate_data

# importar función que carga los datos en DuckDB
from src.load import load_data

# importar función que configura el sistema de logs
from src.logger import setup_logger


# función principal que ejecuta todo el pipeline
def run_pipeline():

    # configurar el sistema de logs
    log = setup_logger()

    # registrar inicio del pipeline
    log.info("Inicio del pipeline")

    # extraer datos desde el CSV
    df = extract_data()

    # registrar que los datos fueron extraídos
    log.info("Datos extraídos")

    # transformar y limpiar los datos
    df = transform_data(df)

    # registrar que los datos fueron transformados
    log.info("Datos transformados")

    # validar calidad de datos
    validate_data(df)

    # registrar que la validación terminó correctamente
    log.info("Validación completada")

    # cargar los datos en DuckDB
    load_data(df)

    # registrar que los datos fueron cargados
    log.info("Datos cargados en DuckDB")

    # registrar fin del pipeline
    log.info("Pipeline finalizado")


# ejecutar el pipeline solo si el script se ejecuta directamente
if __name__ == "__main__":
    run_pipeline()

from src.kpi import calcular_kpis, guardar_kpis

ruta_datos = "data/raw/superstore_2.csv"

kpis = calcular_kpis(ruta_datos)

print(kpis)

guardar_kpis(kpis, "out/kpis.csv")

print("KPI generados correctamente")
