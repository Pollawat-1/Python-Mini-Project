import random

def play_rps():
    # Define valid choices
    options = ["rock", "paper", "scissors"]
    
    print("--- Rock, Paper, Scissors initialized ---")
    
    while True:
        # Get user input and normalize to lowercase
        user_input = input("\nEnter rock, paper, scissors (or 'q' to quit): ").lower()
        
        # Exit condition
        if user_input == 'q':
            print("Terminating program.")
            break
            
        # Input validation
        if user_input not in options:
            print("Error: Invalid selection. Please check spelling.")
            continue
            
        # Computer selection
        computer_choice = random.choice(options)
        print(f"System chose: {computer_choice}")
        
        # Determine outcome
        if user_input == computer_choice:
            print("Result: It's a Tie.")
        
        # Win conditions: Rock > Scissors, Scissors > Paper, Paper > Rock
        elif (user_input == "rock" and computer_choice == "scissors") or \
             (user_input == "scissors" and computer_choice == "paper") or \
             (user_input == "paper" and computer_choice == "rock"):
            print("Result: You Win.")
            
        else:
            print("Result: You Lose.")

if __name__ == "__main__":
    play_rps()