import functools
import logging

# Obtener una instancia del logger
logger = logging.getLogger(__name__)

def handle_hana_error(func):
    """
    Decorador para capturar y registrar errores en funciones de conexión o consulta a SAP HANA.
    
    Si ocurre un error:
    1. Lo registra en el log con nivel ERROR y el traceback completo.
    2. Re-lanza la excepción para que el flujo principal pueda decidir si detenerse o continuar.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logger.error(f"Error crítico en operación HANA [{func.__name__}]: {str(e)}", exc_info=True)
            # Re-lanzamos la excepción para no ocultar el fallo al flujo principal
            raise e
    return wrapper

def handle_chat_error(func):
    """
    Decorador para capturar y registrar errores en funciones de envío de mensajes a chat.
    
    Si ocurre un error:
    1. Lo registra en el log con nivel ERROR y el traceback completo.
    2. Re-lanza la excepción para que el flujo principal pueda decidir si detenerse o continuar.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logger.error(f"Error crítico en operación Chat [{func.__name__}]: {str(e)}", exc_info=True)
            # Re-lanzamos la excepción para no ocultar el fallo al flujo principal
            raise e
    return wrapper
