from modules import funcs

def view_pokemon(pokemon_collection):
    print("\nChoice 1: View Pokémon\n")
    if not pokemon_collection:
        print("You currently have no Pokémon in your collection yet. Please add a Pokémon to your collection first.")
    else:
        print("Your Pokémon collection:")
        funcs.list_pokemon(pokemon_collection)