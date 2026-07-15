from pathlib import Path
import json

def save_pokemon(pokemon_collection):
    SAVE_FILE = Path("data/pokemon_save.json")
    with open(SAVE_FILE, "w") as file:
        json.dump(pokemon_collection, file, indent=4)