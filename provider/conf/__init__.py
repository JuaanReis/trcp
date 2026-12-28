from pathlib import Path
from json import load

try:
    _CONFIG_PATH_JSON = Path(__file__).parent / "config.json"
    with _CONFIG_PATH_JSON.open("r") as f:
        config = load(f)    
    
    if not config:
        raise RuntimeError("config.json is empty")

except FileNotFoundError:
    raise FileNotFoundError(f"JSON configuration file not found in {_CONFIG_PATH_JSON}")