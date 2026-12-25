#!/usr/bin/env python3
import requests

KEYWORDS = ("weather", "temperature", "humidity", "cloud", "wind")

while True:
    try:
        question = input("Ask?: ")
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")
        break

    text = question.lower().rstrip("?!. ")

    if text in ("exit", "quit"):
        break

    if not any(word in text for word in KEYWORDS):
        print("Sorry, I can only answer questions about the weather.")
        continue

    for word in (" right now", " today", " now", " currently"):
        text = text.removesuffix(word)

    parts = text.split(" in ")
    if len(parts) < 2:
        print("Please include a city, like: weather in Paris")
        continue
    location = parts[-1].strip()

    try:
        params = {"name": location, "count": 1}
        response = requests.get("https://geocoding-api.open-meteo.com/v1/search", params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        if "results" not in data:
            print(f"Error: location '{location}' not found.")
            continue

        first = data["results"][0]
        params = {
            "latitude": first["latitude"],
            "longitude": first["longitude"],
            "current": "temperature_2m,relative_humidity_2m,cloud_cover,wind_speed_10m",
        }
        response = requests.get("https://api.open-meteo.com/v1/forecast", params=params, timeout=10)
        response.raise_for_status()
        current = response.json()["current"]
    except KeyboardInterrupt:
        print("\nGoodbye.")
        break
    except (requests.RequestException, ValueError, KeyError):
        print("Error: could not get the weather. Check your connection and try again.")
        continue

    if current["cloud_cover"] < 20:
        sky = "there are almost no clouds"
    elif current["cloud_cover"] < 70:
        sky = "there are some clouds"
    else:
        sky = "there are a lot of clouds"

    print(f"The current weather in {first['name']} is a temperature of "
          f"{current['temperature_2m']} degrees (C), a humidity of "
          f"{current['relative_humidity_2m']}%, {sky} in the sky and a wind of "
          f"{current['wind_speed_10m']}km/h.")