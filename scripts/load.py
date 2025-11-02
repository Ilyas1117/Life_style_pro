import pandas as pd
from sqlalchemy import create_engine


def load_data_to_postgres(cleaned_data_path: str, table_name: str, db_url: str):
    df = pd.read_csv(cleaned_data_path)

    engine = create_engine(db_url)

    df.to_sql(table_name, engine, index=False, if_exists='replace')
    print(f"[Load] Data successfully loaded into table '{table_name}'")


if __name__ == "__main__":
    DATABASE_URL = "postgresql://postgres:Krasava10&@localhost:5432/life_style_db"
    load_data_to_postgres("data/cleaned_data.csv",
                          "health_lifestyle", DATABASE_URL)
