#!/usr/bin/env python3
import requests


try:
    location = input("Location?: ").strip()
except (KeyboardInterrupt, EOFError):
    print("\nGoodbye.")
    raise SystemExit(1)

if not location:
    print("Error: please type a location name.")
    raise SystemExit(1)

try:
    params = {"name": location, "count": 1}
    response = requests.get("https://geocoding-api.open-meteo.com/v1/search", params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    if "results" not in data:
        print(f"Error: location '{location}' not found.")
        raise SystemExit(1)

    first = data["results"][0]

    params = {
        "latitude": first["latitude"],
        "longitude": first["longitude"],
        "current": "temperature_2m,relative_humidity_2m,cloud_cover,wind_speed_10m",
    }
    response = requests.get("https://api.open-meteo.com/v1/forecast", params=params, timeout=10)
    response.raise_for_status()
    current = response.json()["current"]
except (requests.RequestException, ValueError, KeyError):
    print("Error: could not get the weather. Check your connection and try again.")
    raise SystemExit(1)

print(f"The current weather in {first['name']} is:")
print(f"- temperature(C): {current['temperature_2m']}")
print(f"- humidity: {current['relative_humidity_2m']}%")
print(f"- cloud: {current['cloud_cover']}%")
print(f"- wind: {current['wind_speed_10m']}km/h")