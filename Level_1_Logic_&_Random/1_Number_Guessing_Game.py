import random

def start_game():
    # Configuration: Set the range for random number generation
    min_val = 1
    max_val = 100
    target_number = random.randint(min_val, max_val)
    
    attempts = 0
    
    print(f"--- Number Guessing System initialized ({min_val}-{max_val}) ---")

    while True:
        try:
            # Request user input
            user_input = input("Enter your guess: ")
            
            # Validate input type
            guess = int(user_input)
            attempts += 1

            # Compare guess with target
            if guess < target_number:
                print("Result: Too low.")
            elif guess > target_number:
                print("Result: Too high.")
            else:
                # Correct guess
                print(f"Success! Target: {target_number}. Attempts: {attempts}")
                break
                
        except ValueError:
            # Handle invalid input format
            print("Error: Invalid input. Please enter an integer.")

if __name__ == "__main__":
    start_game()