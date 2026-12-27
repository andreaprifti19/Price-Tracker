import json

with open("price.json") as file:
    answer = json.load(file)

print(len(answer["data"]))
first = answer["data"][0]
print(first["timestamp"])
print(first["values"]["day_ahead_price"])