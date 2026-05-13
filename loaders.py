import io
import time
import psycopg2
from sqlalchemy import text

from db import engine
from config import PG_HBKBI


def clear_table():
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE reporting_analysis.bkoshmatov_test"))


def method_to_sql(df):
    clear_table()
    start = time.time()

    df.to_sql(
        name='bkoshmatov_test',
        schema='reporting_analysis',
        con=engine,
        if_exists='append',
        index=False,
        method='multi',
        chunksize=1000
    )

    return time.time() - start

def method_executemany(df):
    clear_table()

    conn = psycopg2.connect(**PG_HBKBI)
    cur = conn.cursor()

    query = """
            INSERT INTO reporting_analysis.bkoshmatov_test (transaction_id, date, product, category, price, quantity,
                                                            customer_city)
            VALUES (%s, %s, %s, %s, %s, %s, %s) \
            """

    data = list(df.itertuples(index=False, name=None))

    start = time.time()
    cur.executemany(query, data)

    conn.commit()

    cur.close()
    conn.close()

    return time.time() - start

def method_copy_from(df):
    clear_table()

    conn = psycopg2.connect(**PG_HBKBI)
    cur = conn.cursor()

    cur.execute("SET search_path TO reporting_analysis")

    output = io.StringIO()
    df.to_csv(output, sep='\t', index=False, header=False)
    output.seek(0)

    start = time.time()

    cur.copy_from(
        output,
        'bkoshmatov_test',
        sep='\t',
        null=''
    )

    conn.commit()

    cur.close()
    conn.close()

    return time.time() - start
