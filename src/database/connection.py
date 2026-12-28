import os

import psycopg
from dotenv import load_dotenv


load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def get_connection():
    if not DATABASE_URL:
        raise ValueError("DATABASE_URL is not configured")

    return psycopg.connect(DATABASE_URL)


if __name__ == "__main__":

    with get_connection() as conn:

        with conn.cursor() as cur:

            cur.execute("""
                SELECT
                    current_database(),
                    current_user,
                    version();
            """)

            result = cur.fetchone()

            print("Database:", result[0])
            print("User:", result[1])
            print("Version:", result[2])