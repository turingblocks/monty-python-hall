import random

def monty_hall_game(switch=True):
    """
    Simulate one round of the Monty Hall game.
    
    Args:
        switch (bool): Whether the player switches doors or stays
    
    Returns:
        bool: True if player wins the car, False otherwise
    """
    # Setup: car is randomly placed behind one of three doors (1, 2, or 3)
    car_door = random.randint(1, 3)
    
    # Player makes initial choice
    player_choice = random.randint(1, 3)
    
    # Monty opens a door that:
    # 1. Doesn't have the car
    # 2. Wasn't chosen by the player
    available_doors = [1, 2, 3]
    available_doors.remove(car_door)  # Monty can't open the car door
    
    if player_choice in available_doors:
        available_doors.remove(player_choice)  # Monty can't open player's door
    
    monty_opens = random.choice(available_doors)
    
    if switch:
        # Player switches to the remaining unopened door
        remaining_doors = {1, 2, 3} - {player_choice, monty_opens}
        final_choice = remaining_doors.pop()
    else:
        # Player stays with original choice
        final_choice = player_choice
    
    # Player wins if their final choice has the car
    return final_choice == car_door

def run_simulation(num_trials=1000000):
    """
    Run the Monty Hall simulation for both strategies.
    
    Args:
        num_trials (int): Number of games to simulate
    """
    # Test switching strategy
    switch_wins = sum(monty_hall_game(switch=True) for _ in range(num_trials))
    switch_win_rate = switch_wins / num_trials
    
    # Test staying strategy  
    stay_wins = sum(monty_hall_game(switch=False) for _ in range(num_trials))
    stay_win_rate = stay_wins / num_trials
    
    print(f"Monty Hall Simulation Results ({num_trials:,} trials)")
    print("=" * 50)
    print(f"Switch strategy wins: {switch_wins:,} / {num_trials:,} ({switch_win_rate:.1%})")
    print(f"Stay strategy wins:   {stay_wins:,} / {num_trials:,} ({stay_win_rate:.1%})")
    print()
    print("Theoretical probabilities:")
    print("Switch strategy: 66.7% (2/3)")
    print("Stay strategy:   33.3% (1/3)")

if __name__ == "__main__":
    # Set seed for reproducible results (optional)
    random.seed(42)
    
    # Run the simulation
    run_simulation()
    
    # You can also run individual games to see the process
    print("\n" + "="*50)
    print("Sample individual games:")
    for i in range(3):
        result = monty_hall_game(switch=True)
        print(f"Game {i+1} (switching): {'Won!' if result else 'Lost'}")