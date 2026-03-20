"""
logger.py

Configura el sistema de logs del pipeline ETL.
Permite registrar información, advertencias y errores
durante la ejecución del proceso.
"""

# importar la librería logging incluida en Python
import logging


# función que configura el sistema de logs
def setup_logger():

    # configurar el logger básico del sistema
    logging.basicConfig(

        # archivo donde se guardarán los logs
        filename="logs/pipeline.log",

        # nivel mínimo de logs que se registrarán
        # INFO registra información general, advertencias y errores
        level=logging.INFO,

        # formato que tendrán los mensajes del log
        # asctime → fecha y hora
        # levelname → nivel del mensaje (INFO, ERROR, etc.)
        # message → texto del mensaje
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    # devolver el sistema de logging configurado
    return logging
