import random

def roll_dice(amount=1):
    # Container for dice results
    results = []
    
    # Generate 'amount' number of random integers between 1 and 6
    for _ in range(amount):
        roll = random.randint(1, 6)
        results.append(roll)
    
    return results

def run_simulator():
    print("--- Dice Rolling Simulator ---")
    
    while True:
        user_input = input("\nPress Enter to roll (or type 'q' to quit): ")
        
        if user_input.lower() == 'q':
            print("Exiting simulator.")
            break
        
        try:
            # Optional: Allow user to specify number of dice, default to 1 if empty
            qty_input = input("How many dice? (Default 1): ")
            
            # Use 1 if input is empty, otherwise convert to int
            if qty_input.strip() == "":
                qty = 1
            else:
                qty = int(qty_input)
            
            if qty <= 0:
                print("Error: Quantity must be at least 1.")
                continue

            # Execute logic
            dice_results = roll_dice(qty)
            total_sum = sum(dice_results)
            
            # Display results
            print(f"Rolls: {dice_results}")
            print(f"Total: {total_sum}")

        except ValueError:
            print("Error: Please enter a valid number for dice quantity.")

if __name__ == "__main__":
    run_simulator()