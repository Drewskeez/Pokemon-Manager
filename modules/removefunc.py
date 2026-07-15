from modules.savefunc import save_pokemon
from modules import funcs

def remove_pokemon(pokemon_collection):
    print("\nChoice 4: Remove Pokémon")
    if not pokemon_collection:
        print("You currently have no Pokémon in your collection yet. Please add a Pokémon to your collection first.\n")
    else:
        funcs.list_pokemon(pokemon_collection)
        pokemon_id = input("\nPlease enter the box number of the Pokémon you would like to remove. ").title()
        if pokemon_id.isdigit():
            pokemon_id = int(pokemon_id)
        while pokemon_id not in pokemon_collection:
            print("\nThat is not a valid box number in your collection. Please try again. ")
            funcs.list_pokemon(pokemon_collection)
            pokemon_id = input("\nPlease enter the box number of the Pokémon you would like to remove. ").title()
            if pokemon_id.isdigit():
                pokemon_id = int(pokemon_id)
        if "type2" in pokemon_collection[pokemon_id]:
            print(f"\n{pokemon_collection[pokemon_id]['id']} - Level {pokemon_collection[pokemon_id]['level']} {pokemon_collection[pokemon_id]['type']}/{pokemon_collection[pokemon_id]['type2']} {pokemon_collection[pokemon_id]['name']} has been removed from your collection.")
        else:
            print(f"\n{pokemon_collection[pokemon_id]['id']} - Level {pokemon_collection[pokemon_id]['level']} {pokemon_collection[pokemon_id]['type']} {pokemon_collection[pokemon_id]['name']} has been removed from your collection.")
        for pokemon in range(pokemon_id, max(pokemon_collection) + 1):
            if pokemon_id == max(pokemon_collection):
                del pokemon_collection[pokemon_id]
            if pokemon > pokemon_id:
                pokemon_collection[pokemon]['id'] -= 1
                pokemon_collection[pokemon - 1] = pokemon_collection[pokemon]
                del pokemon_collection[pokemon]
        save_pokemon(pokemon_collection)