import psycopg2
import os

def get_conn():
    return psycopg2.connect(
        host="localhost",
        database="rsj",
        user="postgres",
        password="yourpassword"
    )

def init_db():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS menu (
        id SERIAL PRIMARY KEY,
        name TEXT,
        price INT,
        image BYTEA
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id SERIAL PRIMARY KEY,
        item TEXT,
        qty INT,
        status TEXT
    )
    """)

    conn.commit()
    cur.close()
    conn.close()