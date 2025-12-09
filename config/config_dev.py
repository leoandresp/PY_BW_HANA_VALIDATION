import os
import sys
from dotenv import load_dotenv
from pathlib import Path

#Cargamos las variables del archivo .env
load_dotenv()


HOST = os.getenv("HANA_HOST_DEV")
PORT = os.getenv("HANA_PORT_DEV")
USER = os.getenv("HANA_USER_DEV")
PASSWORD = os.getenv("HANA_PASSWORD_DEV")