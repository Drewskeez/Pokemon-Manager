import options
from modules import viewfunc
from modules import addfunc
from modules import removefunc
from modules import savefunc
from modules import loadfunc
from modules import editfunc

pokemon_collection = loadfunc.load_pokemon()
pokemon_collection = {
    int(key): value
    for key, value in pokemon_collection.items()
}

print("\nWelcome to Pokémon Manager!")

while True:
    options.display()
    choice = input("Enter your choice (1-5): ")
    if choice == "1":
        viewfunc.view_pokemon(pokemon_collection)
    elif choice == "2":
        addfunc.add_pokemon(pokemon_collection)
    elif choice == "3":
        editfunc.edit_pokemon(pokemon_collection)        
    elif choice == "4":
        removefunc.remove_pokemon(pokemon_collection)
    elif choice == "5":
        print("\nChoice 5: Exit\n")
        print("See you next time!\n")
        break
    else:
        print("\nInvalid choice. Please try again.\n")