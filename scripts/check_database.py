import psycopg

from app.core.config import get_settings


def main():
    settings = get_settings()

    if settings.database_url is None:
        raise RuntimeError(
            "DATABASE_URL is not configured"
        )

    database_url = settings.database_url.get_secret_value()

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


if __name__ == "__main__":
    main()
