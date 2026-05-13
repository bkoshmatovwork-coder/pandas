from sqlalchemy import create_engine
from config import PG_HBKBI

engine = create_engine(
    f"postgresql+psycopg2://{PG_HBKBI['user']}:{PG_HBKBI['password']}@"
    f"{PG_HBKBI['host']}:{PG_HBKBI['port']}/{PG_HBKBI['dbname']}"
)