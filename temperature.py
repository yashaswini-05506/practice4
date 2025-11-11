import sys

def classify_temperature(temp_string):
    try:
        # Convert string to float
        temperature = float(temp_string)

        # Classify temperature
        if temperature < 15:
            print("Cold")
        elif 15 <= temperature <= 30:
            print("Normal")
        else:
            print("Hot")
    except ValueError:
        print("Invalid input. Please enter a numeric temperature.")

# Entry point
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python temperature.py <temperature_in_Celsius>")
        sys.exit(1)
    classify_temperature(sys.argv[1])
