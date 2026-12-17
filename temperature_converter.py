"""Convert temperatures between Celsius and Fahrenheit."""


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def main():
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    choice = input("Choose 1 or 2: ").strip()

    if choice not in ("1", "2"):
        print("Please choose 1 or 2.")
        return

    try:
        temperature = float(input("Enter the temperature: "))
    except ValueError:
        print("Please enter a number.")
        return

    if choice == "1":
        print(f"{temperature:.1f}°C = {celsius_to_fahrenheit(temperature):.1f}°F")
    else:
        print(f"{temperature:.1f}°F = {fahrenheit_to_celsius(temperature):.1f}°C")


if __name__ == "__main__":
    main()
