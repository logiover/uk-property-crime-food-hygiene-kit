import os
import requests

KEY = os.environ["RAPIDAPI_KEY"]

def enrich_postcode(postcode: str):
    crime_host = "uk-street-crime-neighborhood-safety-police-data-api.p.rapidapi.com"
    crime = requests.get(
        f"https://{crime_host}/street-crimes",
        headers={"X-RapidAPI-Key": KEY, "X-RapidAPI-Host": crime_host},
        params={"postcode": postcode},
        timeout=20,
    ).json()["data"]

    grid_host = "uk-grid-carbon-intensity-clean-energy-forecast-api.p.rapidapi.com"
    outward = postcode.strip().split()[0]
    grid = requests.get(
        f"https://{grid_host}/postcode",
        headers={"X-RapidAPI-Key": KEY, "X-RapidAPI-Host": grid_host},
        params={"postcode": outward},
        timeout=15,
    ).json()["data"]

    return {"postcode": postcode, "crime_safety": crime, "grid_carbon": grid}

if __name__ == "__main__":
    print(enrich_postcode("SW1A 1AA"))
