from pathlib import Path
from json import load
from core.current_local import get_user_area

try:
    _CONFIG_PATH_JSON = Path(__file__).parent / "config.json"
    with _CONFIG_PATH_JSON.open("r") as f:
        config = load(f)
    
    if not config:
        raise RuntimeError("config.json is empty")

    if not config["system"]["bounding_box"]:
        config["system"]["bounding_box"] = get_user_area()["bounding_box"]

except FileNotFoundError:
    raise FileNotFoundError(f"JSON configuration file not found in {_CONFIG_PATH_JSON}")