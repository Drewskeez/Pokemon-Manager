from resources.pokemon_names import pokemons
from resources.pokemon_types import get_valid_type
from modules.savefunc import save_pokemon

def add_pokemon(pokemon_collection):
    print("\nChoice 2: Add Pokémon\n")
    pokemon_name = input("Enter the name of the Pokémon to add: ").title()
    while pokemon_name not in pokemons:
        pokemon_name = input("\nThat is not a valid Pokémon name. Please try again. ").title()
    if pokemon_collection:
        pokemon_id = max(pokemon_collection) + 1
    else:
        pokemon_id = 1
    pokemon_collection[pokemon_id] = {}
    pokemon_collection[pokemon_id]['id'] = pokemon_id
    pokemon_collection[pokemon_id]['name'] = pokemon_name
    print(f"\nPokémon Selected: {pokemon_name}")
    pokemon_level = input("\nWhat is the level of your Pokémon? ")
    if pokemon_level.isdigit():
        pokemon_level = int(pokemon_level)
    while type(pokemon_level) is str or pokemon_level < 1 or pokemon_level > 100:
        print("\nThat is not a valid Pokémon level. Please try again. ")
        pokemon_level = input("\nWhat is the level of your Pokémon? ")
        if pokemon_level.isdigit():
            pokemon_level = int(pokemon_level)
    pokemon_collection[pokemon_id]['level'] = pokemon_level
    pokemon_type = input("\nWhat is the typing of your Pokémon? ").title()
    pokemon_type = get_valid_type(pokemon_type)
    pokemon_collection[pokemon_id]['type'] = pokemon_type
    print("\nType Selected:", pokemon_type)
    double_typing = input("\nDoes your Pokémon have a second type? Y/N ").title()
    while double_typing != "Y" and double_typing != "N":
        print("\nThat is not a valid answer. Please try again. ")
        double_typing = input("\nDoes your Pokémon have a second type? Y/N ").title()
    if double_typing == "Y":
        pokemon_type2 = input("\nWhat is the second typing of your Pokémon? ").title()
        pokemon_type2 = get_valid_type(pokemon_type2)
        pokemon_collection[pokemon_id]['type2'] = pokemon_type2
        print("\nSecond Type Selected:", pokemon_type2)
        print("\nLevel", int(pokemon_level), f"{pokemon_collection[pokemon_id]['type']}/{pokemon_collection[pokemon_id]['type2']} {pokemon_name} has been successfully added to your collection.")
    else:
        print("\nLevel", int(pokemon_level), pokemon_type, f"{pokemon_name} has been successfully added to your collection.")
    save_pokemon(pokemon_collection)