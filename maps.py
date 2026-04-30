import requests

HEADERS = {
    "User-Agent": "swasthya-connect-app (student project)"
}


def get_coordinates(city):
    """Convert city → lat/lon using OSM"""

    try:
        url = "https://nominatim.openstreetmap.org/search"
        params = {
            "q": city,
            "format": "json",
            "limit": 1
        }

        res = requests.get(url, params=params, headers=HEADERS, timeout=10)

        if res.status_code != 200:
            print("Geocode failed:", res.status_code)
            return None, None

        data = res.json()

        if not data:
            print("No geocode result")
            return None, None

        lat = float(data[0]["lat"])
        lon = float(data[0]["lon"])

        print("Coordinates:", lat, lon)  # DEBUG

        return lat, lon

    except Exception as e:
        print("Geocode error:", e)
        return None, None


def get_nearby_hospitals(city):
    """Find hospitals using Overpass"""

    try:
        lat, lon = get_coordinates(city)

        if lat is None or lon is None:
            return []

        bbox = f"{lat-0.05},{lon-0.05},{lat+0.05},{lon+0.05}"

        query = f"""
        [out:json];
        (
          node["amenity"="hospital"]({bbox});
          way["amenity"="hospital"]({bbox});
          relation["amenity"="hospital"]({bbox});
        );
        out center;
        """

        url = "https://overpass-api.de/api/interpreter"

        res = requests.post(url, data=query, headers=HEADERS, timeout=20)

        if res.status_code != 200:
            print("Overpass failed:", res.status_code)
            return []

        data = res.json()

        print("Raw data:", data)  # DEBUG

        hospitals = []

        for el in data.get("elements", [])[:5]:
            name = el.get("tags", {}).get("name", "Unknown Hospital")

            if "lat" in el and "lon" in el:
                lat, lon = el["lat"], el["lon"]
            else:
                center = el.get("center", {})
                lat, lon = center.get("lat"), center.get("lon")

            hospitals.append({
                "name": name,
                "address": f"Lat: {lat}, Lon: {lon}",
                "lat": lat,
                "lon": lon
            })

        return hospitals

    except Exception as e:
        print("Overpass error:", e)
        return []