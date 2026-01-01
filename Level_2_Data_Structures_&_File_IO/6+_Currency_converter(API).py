import requests
import sys

def get_real_time_rate(from_curr, to_curr, amount):
    # API Endpoint configuration
    # We use f-strings to insert user variables directly into the URL
    url = f"https://api.frankfurter.app/latest?amount={amount}&from={from_curr}&to={to_curr}"
    
    try:
        # Send GET request to the API
        response = requests.get(url)
        
        # Check if the request was successful (HTTP Status Code 200)
        if response.status_code == 200:
            data = response.json()
            
            # The API returns data in this format:
            # {"amount": 100, "base": "USD", "date": "2023-10-01", "rates": {"THB": 36.5}}
            converted_value = data["rates"][to_curr]
            date_updated = data["date"]
            
            return converted_value, date_updated
        
        elif response.status_code == 404:
            print("Error: Currency code not found or invalid.")
            return None, None
        else:
            print(f"Error: API returned status code {response.status_code}")
            return None, None

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection.")
        return None, None

def main():
    print("--- Real-Time Currency Converter (via Frankfurter API) ---")
    print("Note: Use standard codes like USD, THB, EUR, JPY")

    while True:
        try:
            # Input Section
            print("\n--- New Conversion ---")
            from_curr = input("From Currency (e.g., USD): ").strip().upper()
            if not from_curr: break # Exit on empty input
            
            to_curr = input("To Currency (e.g., THB): ").strip().upper()
            
            amount_input = input(f"Enter amount in {from_curr}: ")
            amount = float(amount_input)

            # Logic Execution
            print("Fetching data...")
            result, date = get_real_time_rate(from_curr, to_curr, amount)

            # Output
            if result is not None:
                print(f"Result: {amount} {from_curr} = {result} {to_curr}")
                print(f"(Rate updated: {date})")

            # Simple exit check
            again = input("Convert another? (y/n): ")
            if again.lower() != 'y':
                break

        except ValueError:
            print("Error: Please enter a valid numeric amount.")

if __name__ == "__main__":
    main()