import psycopg
import requests

url = "https://api.energy-charts.info/v2/price"
question = {"bzn": "DE-LU", "start": "2026-06-07", "end": "2026-06-07"}
database = "host=localhost port=5433 dbname=energy user=postgres password=practice"

response = requests.get(url, params=question, timeout=30)
response.raise_for_status()
answer = response.json()

with psycopg.connect(database) as connection:
    for entry in answer["data"]:
        time = entry["timestamp"]
        price = entry["values"]["day_ahead_price"]
        connection.execute(
            """
            INSERT INTO prices (starts_at, price_eur)
            VALUES (%s, %s)
            ON CONFLICT (starts_at) DO UPDATE SET price_eur = EXCLUDED.price_eur
            """,
            (time, price),
        )

    result = connection.execute("SELECT count(*) FROM prices")
    print(result.fetchone())