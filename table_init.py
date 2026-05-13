from sqlalchemy import text
from db import engine

def init_table():
    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS reporting_analysis.bkoshmatov_test (
                transaction_id INTEGER PRIMARY KEY,
                date DATE,
                product TEXT,
                category TEXT,
                price NUMERIC,
                quantity INTEGER,
                customer_city TEXT
            )
        """))