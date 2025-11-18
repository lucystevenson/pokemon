import pokemon_api as api

# Player 1 vs Computer (Player 2)
player1 = api.pick_player()
player2 = api.get_random_pokemon() #computer

print("Players:", player1, "vs", player2)
api.get_details(player1, player2)

# battle part
p1_points, p2_points = api.battle(player1, player2)

# --- FINAL RESULT 🏆
api.print_final_result(player1,player2,p1_points,p2_points)