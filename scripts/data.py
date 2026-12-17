import os

import pandas as pd
import yaml
from dotenv import load_dotenv
from sqlalchemy import create_engine


def create_connection():
    load_dotenv()
    host = os.environ.get("DB_DESTINATION_HOST")
    port = os.environ.get("DB_DESTINATION_PORT")
    db = os.environ.get("DB_DESTINATION_NAME")
    username = os.environ.get("DB_DESTINATION_USER")
    password = os.environ.get("DB_DESTINATION_PASSWORD")
    connect_args = {"sslmode": "require"}
    cert = os.path.join(os.path.dirname(__file__), "..", "certs", "root.crt")
    if os.path.isfile(cert):
        connect_args["sslrootcert"] = cert
    return create_engine(
        f"postgresql://{username}:{password}@{host}:{port}/{db}",
        connect_args=connect_args,
    )


def get_data():
    with open("params.yaml", "r", encoding="utf-8") as fd:
        params = yaml.safe_load(fd)

    conn = create_connection()
    data = pd.read_sql(
        "select * from clean_users_churn",
        conn,
        index_col=params["index_col"],
    )
    conn.dispose()

    os.makedirs("data", exist_ok=True)
    data.to_csv("data/initial_data.csv", index=False)


if __name__ == "__main__":
    get_data()
