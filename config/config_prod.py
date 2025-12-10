import os
import sys
from dotenv import load_dotenv
from pathlib import Path

#Cargamos las variables del archivo .env
load_dotenv()

#Configuración de SAP HANA
HOST = os.getenv("HANA_HOST_PROD")
PORT = os.getenv("HANA_PORT_PROD")
USER = os.getenv("HANA_USER_PROD")
PASSWORD = os.getenv("HANA_PASSWORD_PROD")

QUERY_VALIDATION = os.getenv("QUERY_VALIDATION")
QUERY_VALIDATION_DET = os.getenv("QUERY_VALIDATION_DET")

#Configuración de Chat
WEBHOOK_URL = os.getenv("WEBHOOK_URL")
MESSAGE_FOR_DIFFERENCES = """Hay diferencias entre HANA y BW, las transacciones son:\nTotal de Transacciones: {}    
                \nFECHA, SUCURSAL, CAJA, NUMERO TRANSACCION \n{}"""