# BW HANA Validation

Este proyecto consiste en un script automatizado para validar la consistencia de datos entre SAP HANA y SAP BW. El sistema ejecuta consultas SQL contra una base de datos HANA y, si detecta diferencias, notifica los detalles a través de un Webhook de chat.

## Estructura del Proyecto

- `src/`: Contiene el código fuente principal.
  - `validator.py`: Lógica principal de validación.
  - `hana_connector.py`: Módulo para la conexión y ejecución de consultas en SAP HANA.
  - `chat_notifier.py`: Módulo para el envío de notificaciones al chat.
- `config/`: Archivos de configuración por entorno.
  - `config_dev.py`: Configuración para desarrollo.
  - `config_prod.py`: Configuración para producción.
- `utils.py`: Decoradores y utilidades para manejo de errores y logging.
- `.env`: Archivo de variables de entorno (no incluido en el repositorio).

## Requisitos

- Python 3.x
- Cliente de SAP HANA (`hdbcli`)
- Conexión a internet para el envío de notificaciones.

## Instalación

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd BW_HANA_VALIDATION
   ```

2. **Crear y activar un entorno virtual**
   ```bash
   python -m venv bw_hana_validation-venv
   
   # En Windows
   .\bw_hana_validation-venv\Scripts\activate
   
   # En Linux/Mac
   source bw_hana_validation-venv/bin/activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

## Configuración

Crea un archivo `.env` en la raíz del proyecto con las siguientes variables. Asegúrate de definir las credenciales correspondientes a tu entorno (DEV o PROD).

```env
# Credenciales HANA (Ejemplo para DEV)
HANA_HOST_DEV=tu_host_hana
HANA_PORT_DEV=tu_puerto_hana
HANA_USER_DEV=tu_usuario
HANA_PASSWORD_DEV=tu_password

# Credenciales HANA (Ejemplo para PROD)
HANA_HOST_PROD=tu_host_hana_prod
HANA_PORT_PROD=tu_puerto_hana_prod
HANA_USER_PROD=tu_usuario_prod
HANA_PASSWORD_PROD=tu_password_prod

# Configuración de Chat
WEBHOOK_URL=tu_webhook_url

# Consultas SQL
QUERY_VALIDATION="SELECT count(*) FROM ..."
QUERY_VALIDATION_DET="SELECT * FROM ..."
```

## Ejecución

Para ejecutar la validación, utiliza el siguiente comando desde la raíz del proyecto. Es importante ejecutarlo como módulo o asegurando que el `PYTHONPATH` incluya el directorio raíz para evitar errores de importación.

**Opción 1: Configurando PYTHONPATH (Recomendado en Windows Powershell)**
```powershell
$env:PYTHONPATH = "$PWD;$PWD\src"
python src/validator.py
```

**Opción 2: Ejecución directa (si se ajustan los imports)**
```bash
python src/validator.py
```

## Logs

El sistema utiliza un mecanismo de logging para registrar errores críticos tanto en la conexión a HANA como en el envío de mensajes.
