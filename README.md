# Superstore ETL Pipeline

Pipeline ETL reproducible usando Python, Pandas y DuckDB.

## Objetivo

Extraer, limpiar, tranformar, modelar y caragr datos estructurados para generar KPI analiticos sobre el comportamiento de los clientes.

## Dataset
Superstore dataset descargado de Kaggle.
Archivo CSV local: 'data/raw/superstore_2.csv'

## Arquitectura

- data/raw: fuente original
- out: reportes de calidad y métricas
- logs: registros de ejecución
- src: módulo de ETL/ETL
- pipelines:orquestación principal
- test: pruebas unitarias

## kpi obtenidos

- Ventas Totales
- Ganancia Total
- Promedio Ventas
- Categoria mas vendida
- Producto mas vendido

## Tecnologías necesarias

- Python
- Pandas
- DuckDB
- Pytest

## Ejecución

python -m pipelines.run_pipeline
