types = [
    "Normal",
    "Fire",
    "Water",
    "Grass",
    "Electric",
    "Ice",
    "Fighting",
    "Poison",
    "Ground",
    "Flying",
    "Psychic",
    "Bug",
    "Rock",
    "Ghost",
    "Dragon",
    "Steel",
    "Dark",
    "Fairy"
]

def get_valid_type(typing):
    while typing not in types:
        typing = input("\nThat is not a valid Pokémon type. Please try again. ").title()
    return typing