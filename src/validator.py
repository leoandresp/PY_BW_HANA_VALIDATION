import src.hana_connector as hc
import src.chat_notifier as cn
from config.config_dev import *

def validator():
    """Valida si existen diferencias entre HANA y BW, en caso de ser así, envia un mensaje al chat del  
    equipo de BI para notificar cuales son las transacciones faltantes."""
    try:
        conn = hc.connect_to_hana()
        result = hc.execute_query(conn, QUERY_VALIDATION)
        #Si hay diferencias, consultamos los detalles de dichas diferencias y enviamos el mensaje al grupo
        if result[0][0] != 0:
            transactions = hc.execute_query(conn, QUERY_VALIDATION_DET)
            #Damos formato a la lista de transacciones  
            transaction_string = "\n".join([f"{i[0]}, {i[1]}, {i[2]}, {i[3]}" for i in transactions])

            cn.send_message_to_chat(
                WEBHOOK_URL, MESSAGE_FOR_DIFFERENCES.format(len(transactions), transaction_string)
            )

    except Exception as e:
        cn.send_message_to_chat(WEBHOOK_URL, f"Error al realizar la validación HANA-BW: {str(e)}")
    finally:
        hc.close_connection(conn)

if __name__ == "__main__":
    validator()
