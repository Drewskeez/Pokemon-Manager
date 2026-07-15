import requests

print("Program started")

url = "https://pokeapi.co/api/v2/pokemon?limit=2000"

response = requests.get(url)
data = response.json()

pokemon_names = []

for pokemon in data["results"]:
    name = pokemon["name"]

    # Make names look nicer
    name = name.replace("-", " ")
    name = name.replace("'", "")
    name = name.title()

    # Handle a few special cases
    replacements = {
        "Nidoran F": "Nidoran F",
        "Nidoran M": "Nidoran M",
        "Farfetchd": "Farfetchd",
        "Mr Mime": "Mr Mime",
        "Mime Jr": "Mime Jr",
        "Type Null": "Type Null",
    }

    if name in replacements:
        name = replacements[name]

    pokemon_names.append(name)

with open("pokemon_names.py", "w", encoding="utf-8") as file:
    file.write("pokemon_names = [\n")

    for name in pokemon_names:
        file.write(f'    "{name}",\n')

    file.write("]\n")

print(f"Generated pokemon_names.py with {len(pokemon_names)} Pokemon!")