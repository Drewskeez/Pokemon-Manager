from modules.savefunc import save_pokemon
from resources.pokemon_types import get_valid_type
import options
from modules import funcs

def edit_pokemon(pokemon_collection):
    print("\nChoice 3: Edit Pokémon")
    if not pokemon_collection:
        print("\nYou currently have no Pokémon in your collection yet. Please add a Pokémon to your collection first.\n")
    else:
        for pokemon, info in pokemon_collection.items():
            print(f"\n{info['id']} -", info['name'], )
            print("   Level:", info['level'])
            print(f"   Type: {info['type']}{funcs.get_type2(pokemon_collection, pokemon)}")
        pokemon_id = input("\nPlease enter the box number of the Pokémon you would like to edit. ").title()
        if pokemon_id.isdigit():
            pokemon_id = int(pokemon_id)
        while pokemon_id not in pokemon_collection:
            print("\nThat is not a valid box number in your collection. Please try again. ")
            funcs.list_pokemon(pokemon_collection)
            pokemon_id = input("\nPlease enter the box number of the Pokémon you would like to edit. ").title()
            if pokemon_id.isdigit():
                pokemon_id = int(pokemon_id)
        print(f"\nPokémon Selected: Level {pokemon_collection[pokemon_id]['level']} {pokemon_collection[pokemon_id]['type']}{funcs.get_type2(pokemon_collection, pokemon_id)} {pokemon_collection[pokemon_id]['name']}")
        options.attributes()
        pokemon_attribute = input("\nWhich stat would you like to change? Enter your choice (1-2): ").title()
        while pokemon_attribute != "1" and pokemon_attribute != "2":
            print("\nInvalid choice. Please try again. ")
            print(f"\nPokémon Selected: Level {pokemon_collection[pokemon_id]['level']} {pokemon_collection[pokemon_id]['type']}{funcs.get_type2(pokemon_collection, pokemon_id)} {pokemon_collection[pokemon_id]['name']}")
            options.attributes()
            pokemon_attribute = input("\nWhich stat would you like to change? Enter your choice (1-2): ").title()
        if pokemon_attribute == "1":
            print("\nChoice 1: Level")
            print(f"\nCurrent Level: {pokemon_collection[pokemon_id]['level']}")
            new_level = input("\nWhat would you like to change the level to? ")
            if new_level.isdigit():
                new_level = int(new_level)
            while type(new_level) is str or new_level < 1 or new_level > 100:
                print("\nThat is not a valid Pokémon level. Please try again. ")
                print(f"\nCurrent Level: {pokemon_collection[pokemon_id]['level']}")
                new_level = input("\nWhat would you like to change the level to? ")
                if new_level.isdigit():
                    new_level = int(new_level)
            if new_level == pokemon_collection[pokemon_id]['level']:
                print("\nYour Pokémon is already that level!")
            else:
                print(f"\nYour {pokemon_collection[pokemon_id]['name']}'s level has been successfully changed from {pokemon_collection[pokemon_id]['level']} to {new_level}.")
                pokemon_collection[pokemon_id]['level'] = new_level
        elif pokemon_attribute == "2":
            print("\nChoice 2: Type")
            print(f"\nCurrent Type: {pokemon_collection[pokemon_id]['type']}{funcs.get_type2(pokemon_collection, pokemon_id)}")
            new_type = input("\nWhat would you like the new typing of your Pokémon to be? ")
            new_type = get_valid_type(new_type)
            print("\nType Selected:", new_type)
            double_typing = input("\nDoes your Pokémon have a second type? Y/N ").title()
            while double_typing != "Y" and double_typing != "N":
                print("\nThat is not a valid answer. Please try again. ")
                double_typing = input("\nDoes your Pokémon have a second type? Y/N ").title()
            if double_typing == "Y":
                new_type2 = input("\nWhat is the second typing of your Pokémon? ").title()
                new_type2 = get_valid_type(new_type2)
                print("\nSecond Type Selected:", new_type2)
                print(f"\nYour level {pokemon_collection[pokemon_id]['level']} {pokemon_collection[pokemon_id]['type']}{funcs.get_type2(pokemon_collection, pokemon_id)} {pokemon_collection[pokemon_id]['name']} has been successfully changed to {new_type}/{new_type2}.")
                pokemon_collection[pokemon_id]['type'] = new_type
                pokemon_collection[pokemon_id]['type2'] = new_type2
            else:
                print(f"\nYour level {pokemon_collection[pokemon_id]['level']} {pokemon_collection[pokemon_id]['type']}{funcs.get_type2(pokemon_collection, pokemon_id)} {pokemon_collection[pokemon_id]['name']} has been successfully changed to {new_type}.")
                pokemon_collection[pokemon_id]['type'] = new_type
        save_pokemon(pokemon_collection)