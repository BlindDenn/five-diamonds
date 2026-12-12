import json
from pathlib import Path

CONFIG_FILE = Path("config.json")
                   
                   
def load_config():
    with open(CONFIG_FILE, encoding="utf-8") as f:
        return json.load(f)
                   