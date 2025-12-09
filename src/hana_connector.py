import hdbcli.dbapi as dbapi
from config.config_dev import *
import utils as u

@u.handle_hana_error
def connect_to_hana():
    conn = dbapi.connect(
        address=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD
    )
    return conn

@u.handle_hana_error
def close_connection(conn):
    if conn:
        conn.close()

@u.handle_hana_error
def execute_query(conn, query):
    cursor = conn.cursor()
    cursor.execute(query)
    result = cursor.fetchall()
    return result

if __name__ == "__main__":
    conn = connect_to_hana()
    result = execute_query(conn, "SELECT * FROM \"_SYS_BIC\".\"gama.Validatios/ZVAL_TLOGF_HANA\" ")
    close_connection(conn)
    print(type(result),result)