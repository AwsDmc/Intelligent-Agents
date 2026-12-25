#!/usr/bin/env python3
import requests

try:
    latitude = float(input("Latitude?: "))
    longitude = float(input("Longitude?: "))
except ValueError:
    print("Error: latitude and longitude must be numbers.")
    raise SystemExit(1)
except (KeyboardInterrupt, EOFError):
    print("\nGoodbye.")
    raise SystemExit(1)

if latitude < -90 or latitude > 90:
    print("Error: latitude must be between -90 and 90.")
    raise SystemExit(1)

if longitude < -180 or longitude > 180:
    print("Error: longitude must be between -180 and 180.")
    raise SystemExit(1)

params = {
    "latitude": latitude,
    "longitude": longitude,
    "current": "temperature_2m,relative_humidity_2m,cloud_cover,wind_speed_10m",
}

try:
    response = requests.get("https://api.open-meteo.com/v1/forecast", params=params, timeout=10)
    response.raise_for_status()
    current = response.json()["current"]
except (requests.RequestException, ValueError, KeyError):
    print("Error: could not get the weather. Check your connection and try again.")
    raise SystemExit(1)

print("The current weather for this location is:")
print(f"- temperature(C): {current['temperature_2m']}")
print(f"- humidity: {current['relative_humidity_2m']}%")
print(f"- cloud: {current['cloud_cover']}%")
print(f"- wind: {current['wind_speed_10m']}km/h")