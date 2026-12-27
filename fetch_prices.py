import requests

url = "https://api.energy-charts.info/v2/price"
question = {"bzn": "DE-LU", "start": "2026-06-07", "end": "2026-06-07"}

response = requests.get(url, params=question, timeout=30)
response.raise_for_status()
answer = response.json()

print(len(answer["data"]))