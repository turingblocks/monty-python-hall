import secrets

def monty_hall_secrets():
    # Car is behind door 1, 2, or 3
    car_door = secrets.randbelow(3) + 1
    
    # Player picks a door
    player_choice = secrets.randbelow(3) + 1
    
    # Monty opens a door (not car, not player's choice)
    doors = {1, 2, 3}
    doors.remove(car_door)
    if player_choice != car_door:
        doors.remove(player_choice)
    monty_opens = secrets.choice(list(doors))
    
    # Player switches to remaining door
    remaining_doors = {1, 2, 3} - {player_choice, monty_opens}
    switch_choice = remaining_doors.pop()
    
    return switch_choice == car_door

# Run simulation
wins = sum(monty_hall_secrets() for _ in range(10000000))
print(f"Switch strategy wins: {wins/10000000:.3f}")