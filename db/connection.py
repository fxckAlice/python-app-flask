import psycopg2
from psycopg2.extras import RealDictCursor

# ================================
# SIMPLE DB CONNECTION WRAPPER
# ================================

def get_connection():
    return psycopg2.connect(
        host="localhost",
        port=5432,
        database="myapp_db",
        user="postgres",
        password="postgres",
        cursor_factory=RealDictCursor
    )
def execute_query(query, params=None, fetch=False, fetchone=False):
    conn = get_connection()

    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(query, params or ())

                if fetchone:
                    return cur.fetchone()

                if fetch:
                    return cur.fetchall()

    finally:
        conn.close()