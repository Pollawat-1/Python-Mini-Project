import random
import string

def generate_password(length):
    # Define character pools
    letters = string.ascii_letters   # a-z, A-Z
    digits = string.digits           # 0-9
    symbols = string.punctuation     # !@#$%^&*...

    # Combine all pools into one comprehensive list
    # You can customize this (e.g., remove symbols if not wanted)
    all_characters = letters + digits + symbols

    if length < 4:
        print("Warning: Password length is too short for security.")

    # Randomly select 'length' number of characters from the pool
    # k=length specifies how many characters to pick
    password_list = random.choices(all_characters, k=length)

    # Join the list into a single string
    password = "".join(password_list)
    
    return password

def run_generator():
    print("--- Secure Password Generator ---")
    
    while True:
        user_input = input("\nEnter password length (or 'q' to quit): ")
        
        if user_input.lower() == 'q':
            break
            
        try:
            length = int(user_input)
            
            if length <= 0:
                print("Error: Length must be a positive integer.")
                continue
                
            # Generate and display
            result = generate_password(length)
            print(f"Generated Password: {result}")
            
        except ValueError:
            print("Error: Please enter a valid number.")

if __name__ == "__main__":
    run_generator()