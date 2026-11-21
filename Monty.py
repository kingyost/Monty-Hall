import random

def monty_hall_simulation(strategy="switch", num_runs=10000):
    """
    Simulate the Monty Hall problem.
    
    Args:
        strategy: "switch" to switch doors, "stay" to keep original choice
        num_runs: number of simulations to run
    
    Returns:
        win_percentage: percentage of games won with given strategy
    """
    wins = 0
    
    for _ in range(num_runs):
        doors = [0, 0, 0]
        prize_door = random.randint(0, 2)
        doors[prize_door] = 1
        
        player_choice = random.randint(0, 2)
        
        available_to_open = [i for i in range(3) if i != player_choice and doors[i] == 0]
        host_opens = random.choice(available_to_open)
        
        if strategy == "switch":
            remaining_doors = [i for i in range(3) if i != player_choice and i != host_opens]
            player_choice = remaining_doors[0]
        
        if doors[player_choice] == 1:
            wins += 1
    
    win_percentage = (wins / num_runs) * 100
    return win_percentage, wins


print("===== Monty Hall Problem Simulator =====\n")

try:
    runs = int(input("How many simulations should we run? "))
    if runs <= 0:
        print("Number of runs must be positive!")
        exit()
except ValueError:
    print("Please enter a valid number!")
    exit()

print("\nWould you like to:")
print("1. Switch doors (statistically better strategy)")
print("2. Stay with original choice")
print("3. Compare both strategies")

choice = input("\nEnter 1, 2, or 3: ").strip()

if choice == "1":
    win_rate, wins = monty_hall_simulation("switch", runs)
    print(f"\n--- SWITCH STRATEGY ---")
    print(f"Wins: {wins}/{runs}")
    print(f"Win Rate: {win_rate:.2f}%")
    print(f"\nTheory: Switching gives ~66.67% win rate")

elif choice == "2":
    win_rate, wins = monty_hall_simulation("stay", runs)
    print(f"\n--- STAY STRATEGY ---")
    print(f"Wins: {wins}/{runs}")
    print(f"Win Rate: {win_rate:.2f}%")
    print(f"\nTheory: Staying gives ~33.33% win rate")

elif choice == "3":
    switch_rate, switch_wins = monty_hall_simulation("switch", runs)
    stay_rate, stay_wins = monty_hall_simulation("stay", runs)
    
    print(f"\n--- COMPARISON ---")
    print(f"{'Strategy':<15} {'Wins':<15} {'Win Rate':<15}")
    print("-" * 45)
    print(f"{'Switch':<15} {switch_wins:<15} {switch_rate:.2f}%")
    print(f"{'Stay':<15} {stay_wins:<15} {stay_rate:.2f}%")
    print(f"\nDifference: {abs(switch_rate - stay_rate):.2f}%")
    print(f"\nConclusion: Switching is better by ~{abs(switch_rate - stay_rate):.1f} percentage points!")

else:
    print("Invalid choice. Please enter 1, 2, or 3.")

