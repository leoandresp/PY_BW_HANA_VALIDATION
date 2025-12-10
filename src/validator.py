import src.hana_connector as hc
import src.chat_notifier as cn
from config.config_dev import *

def validator():
    try:
        conn = hc.connect_to_hana()
        result = hc.execute_query(conn, "SELECT * FROM \"_SYS_BIC\".\"gama.Validatios/ZVAL_TLOGF_HANA\" ")
        if result[0][0] != 0:
            cn.send_message_to_chat(WEBHOOK_URL, f"Hay diferencias entre HANA y BW")
    except Exception as e:
        cn.send_message_to_chat(WEBHOOK_URL, f"Error al realizar la validación HANA-BW: {str(e)}")
    finally:
        hc.close_connection(conn)

if __name__ == "__main__":
    validator()
