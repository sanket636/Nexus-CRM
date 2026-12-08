import getpass
import psycopg
from psycopg import sql

DB_HOST = "localhost"
DB_PORT = "5432"
DB_USER = "postgres"
DB_NAME = "nexus_crm_db"

print("====================================")
print("       NEXUS CRM DATABASE SETUP")
print("====================================")

password = getpass.getpass("Enter PostgreSQL Password: ")

try:
    with psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=password,
        dbname="postgres",
        autocommit=True
    ) as conn:

        with conn.cursor() as cur:
            cur.execute(
                "SELECT 1 FROM pg_database WHERE datname = %s",
                (DB_NAME,)
            )

            if cur.fetchone():
                print(f"\nDatabase '{DB_NAME}' already exists.")
            else:
                cur.execute(
                    sql.SQL("CREATE DATABASE {}").format(
                        sql.Identifier(DB_NAME)
                    )
                )
                print(f"\nDatabase '{DB_NAME}' created successfully!")

    print("\nPostgreSQL Setup Completed Successfully!")

except Exception as e:
    print("\nDatabase Creation Failed!")
    print("Error:", e)