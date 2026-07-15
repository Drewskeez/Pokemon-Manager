

def get_type2(pokemon_collection, pokemon_id):
    if 'type2' in pokemon_collection[pokemon_id]:
        return f"/{pokemon_collection[pokemon_id]['type2']}"
    return ""

def list_pokemon(pokemon_collection):
    for pokemon, info in pokemon_collection.items():
        print(f"\n{info['id']} -", info['name'], )
        print("   Level:", info['level'])
        print(f"   Type: {info['type']}{get_type2(pokemon_collection, pokemon)}")