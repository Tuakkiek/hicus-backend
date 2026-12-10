import psycopg
from getpass import getpass

database_url = getpass("Enter PostgreSQL URI: ")

with psycopg.connect(
    database_url,
    sslmode="require",
    connect_timeout=10
) as conn:

    print("Connected successfully!")

    with conn.cursor() as cursor:

        cursor.execute("SELECT version();")

        result = cursor.fetchone()

        print(result)
