from pathlib import Path
import json

def load_pokemon():
    SAVE_FILE = Path("data/pokemon_save.json")
    if SAVE_FILE.is_file():
        with open(SAVE_FILE, "r") as file:
            return json.load(file)
    else:
        return {}