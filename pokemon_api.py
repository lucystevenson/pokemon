import requests
import json
import random

def get_pokemon_data(character):
    # Get the pokemon's data from the API
    url = 'https://pokeapi.co/api/v2/pokemon/{}/'.format(character)
    response = requests.get(url)
    pokemon_data = json.loads(response.text)

    return pokemon_data

def get_pokemon_list():
    # get the list of pokemon from the API
    url = 'https://pokeapi.co/api/v2/pokemon/?limit=151'
    response = requests.get(url)
    pokemon_list = json.loads(response.text)['results']

    return pokemon_list

def pick_pokemon(character_name):

    # get the list of pokemon from the API
    pokemon_list = get_pokemon_list()

    print('Select from this list ',pokemon_list)
    if character_name in pokemon_list:
        print(f'You have picked {character_name}')
    else:
        print('Please pick a pokemon from the list')

    return character_name

def get_random_pokemon():
    pokemon_list = get_pokemon_list()
    character = random.choice(pokemon_list)
    return character['name']

def print_list(pokemon_list):
    for pokemon in pokemon_list:
        print(pokemon['name'])

def pick_player():
    print('Let the Pokemon battle commence!')
    pick = input('Do you want to pick your Pokemon? y/n  ').lower().strip()
    if pick == 'y':
        pokemon_list = get_pokemon_list()
        print("Select from this list: ")
        print_list(pokemon_list)
        name_in_list = False

        while not name_in_list:
            name = input('Enter your Pokemon name: ').lower().strip()
            picked = pick_pokemon(name)
            if picked:
                character = picked
                name_in_list = True
            else:
                print("❌ Not a valid Pokémon. Try again!")

    elif pick == 'n':
        character = get_random_pokemon()

    return(character)

def get_pokemon_abilities(character):
    pokemon_data = get_pokemon_data(character)
    # to get ability
    abilities = pokemon_data['abilities'][0]['ability']['name']

    return abilities

def get_pokemon_height(character):
    pokemon_data = get_pokemon_data(character)
    # to get ability
    height = pokemon_data['height']

    return height

def get_pokemon_weight(character):
    pokemon_data = get_pokemon_data(character)
    # to get ability
    weight = pokemon_data['weight']

    return weight

def get_details(p1, p2):
    print("\n=== Details ===")

    # Player 1
    print(f"\n➡️ {p1}:")
    print("Abilities:", get_pokemon_abilities(p1))
    print("Height:", get_pokemon_height(p1))
    print("Weight:", get_pokemon_weight(p1))

    # Player 2
    print(f"\n➡️ {p2}:")
    print("Abilities:", get_pokemon_abilities(p2))
    print("Height:", get_pokemon_height(p2))
    print("Weight:", get_pokemon_weight(p2))

def battle(player1, player2):
    p1_points = 0
    p2_points = 0

    # Get details both players
    p1_weight = get_pokemon_weight(player1)
    p2_weight = get_pokemon_weight(player2)

    p1_height = get_pokemon_height(player1)
    p2_height = get_pokemon_height(player2)

    p1_abilities = get_pokemon_abilities(player1)
    p2_abilities = get_pokemon_abilities(player2)

    # --- Weight battle ⚖️
    if p1_weight > p2_weight:
        p1_points += 1
    else:
        p2_points += 1

    # --- Height battle 📏
    if p1_height > p2_height:
        p1_points += 1
    else:
        p2_points += 1

    # --- Abilities battle ⭐
    if len(p1_abilities) > len(p2_abilities):
        p1_points += 1
    else:
        p2_points += 1

    return p1_points, p2_points

def print_final_result(player1,player2,p1_points,p2_points):
    print("\n--- Final Score ---")
    print(f"{player1}: {p1_points} points")
    print(f"{player2}: {p2_points} points")

    if p1_points > p2_points:
        print(f"\n🎉 WINNER: {player1}! You defeated {player2}!")
    elif p2_points > p1_points:
        print(f"\n💀 Unlucky… {player2} wins the battle!")
    else:
        print("\n🤝 It's a tie! What are the chances?!")

# bulbasaur
# ivysaur
# venusaur
# charmander
# charmeleon
# charizard
# squirtle
# wartortle
# blastoise
# caterpie
# metapod
# butterfree
# weedle
# kakuna
# beedrill
# pidgey
# pidgeotto
# pidgeot