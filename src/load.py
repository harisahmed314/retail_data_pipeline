from sqlalchemy import create_engine
from src.config import DB_CONFIG

def load(df):

    engine = create_engine(
        f"postgresql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@"
        f"{DB_CONFIG['host']}:{DB_CONFIG['port']}/"
        f"{DB_CONFIG['database']}"
    )

    df.to_sql(
        "fact_sales",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data loaded successfully.")