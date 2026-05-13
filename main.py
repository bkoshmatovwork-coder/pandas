from data_generator import generate_data
from table_init import init_table
from loaders import (
    method_to_sql,
    method_executemany,
    method_copy_from
)

df_clean = generate_data()

init_table()

t1 = method_to_sql(df_clean)
t2 = method_executemany(df_clean)
t3 = method_copy_from(df_clean)

print(f"A. to_sql      : {t1:.4f} сек")
print(f"B. executemany : {t2:.4f} сек")
print(f"C. copy_from   : {t3:.4f} сек")