def get_exchange_rates():
    # Base Currency: USD (1.00)
    # You can update these values manually based on current market rates
    return {
        "USD": 1.00,
        "THB": 34.50,  # Thai Baht
        "EUR": 0.92,   # Euro
        "JPY": 150.0,  # Japanese Yen
        "GBP": 0.79    # British Pound
    }

def convert_currency(amount, from_currency, to_currency, rates):
    # 1. Convert 'from_currency' to USD (Base)
    if from_currency == "USD":
        amount_in_usd = amount
    else:
        # Inverse calculation to get back to base
        amount_in_usd = amount / rates[from_currency]

    # 2. Convert USD to 'to_currency'
    converted_amount = amount_in_usd * rates[to_currency]
    
    return converted_amount

def main():
    rates = get_exchange_rates()
    print("--- Currency Converter ---")
    print(f"Supported Currencies: {', '.join(rates.keys())}")

    while True:
        try:
            # Input Section
            print("\n--- New Conversion ---")
            from_curr = input("From Currency (e.g., THB): ").upper()
            if from_curr not in rates:
                print("Error: Currency not supported.")
                continue

            to_curr = input("To Currency (e.g., USD): ").upper()
            if to_curr not in rates:
                print("Error: Currency not supported.")
                continue

            amount_input = input(f"Enter amount in {from_curr}: ")
            amount = float(amount_input)

            # Logic Execution
            result = convert_currency(amount, from_curr, to_curr, rates)

            # Output
            # :.2f ensures the output has exactly 2 decimal places
            print(f"{amount} {from_curr} = {result:.2f} {to_curr}")

            # Exit check
            again = input("Convert another? (y/n): ")
            if again.lower() != 'y':
                break

        except ValueError:
            print("Error: Please enter a valid numeric amount.")

if __name__ == "__main__":
    main()