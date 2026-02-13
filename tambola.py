import random

numbers = list(range(1, 21))
players = {}
player_count = 5

print("--- Welcome to 5-Player Tambola ---")

for i in range(1, player_count + 1):
    name = input(f"\nEnter Name for Player {i}: ")
    ticket = []
    print(f"Hi {name}! Pick 5 unique numbers between 1 and 20.")
    
    while len(ticket) < 5:
        try:
            choice = int(input(f"Pick number {len(ticket) + 1}: "))
            if choice < 1 or choice > 20:
                print("Keep it between 1 and 20!")
            elif choice in ticket:
                print("You already picked that one.")
            else:
                ticket.append(choice)
        except ValueError:
            print("Please enter a valid number.")
    
    players[name] = {"ticket": ticket, "marked": []}

print("\n" + "="*30)
print("FINAL TICKETS:")
for name, data in players.items():
    print(f"{name}: {data['ticket']}")
print("="*30)

random.shuffle(numbers)
game_won = False

for num in numbers:
    if game_won:
        break
        
    input(f"\nPress Enter to draw...")
    print(f"--- NUMBER DRAWN: {num} ---")
    
    for name, data in players.items():
        if num in data['ticket']:
            print(f"-> {name} matches {num}! (Say YES!)")
            data['marked'].append(num)
            print(f"   {name}'s Progress: {data['marked']}")
            
            if len(data['marked']) == 5:
                print(f"\n!!! EARLY FIVE !!!")
                print(f"CONGRATULATIONS {name.upper()}, YOU WON!")
                game_won = True
                break

print("\nGame Over. Thanks for playing!")