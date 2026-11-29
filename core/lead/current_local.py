from urllib.request import urlopen
from json import load
from math import cos, radians

def get_user_area(radius_km=1):
    with urlopen("http://ip-api.com/json/?fields=status,lat,lon", timeout=5) as response:
        data = load(response)

    if data["status"] != "success":
        return None

    lat = data["lat"]
    lon = data["lon"]

    lat_delta = radius_km / 111.32
    lon_delta = radius_km / (111.32 * cos(radians(lat)))

    bounding_box = (
        f"{lat - lat_delta:.2f}, "
        f"{lon - lon_delta:.2f}, "
        f"{lat + lat_delta:.2f}, "
        f"{lon + lon_delta:.2f}"
    )

    return {"bounding_box": bounding_box}