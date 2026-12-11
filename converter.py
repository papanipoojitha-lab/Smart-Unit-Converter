def length_converter(value, from_unit, to_unit):
    """Convert length between km, m, cm and inch."""
    factors = {"km": 1000, "m": 1, "cm": 0.01, "inch": 0.0254}
    if from_unit not in factors or to_unit not in factors:
        raise ValueError("Unknown length unit")
    return value * factors[from_unit] / factors[to_unit]


def weight_converter(value, from_unit, to_unit):
    """Convert weight between kg, g and lb."""
    factors = {"kg": 1, "g": 0.001, "lb": 0.45359237}
    if from_unit not in factors or to_unit not in factors:
        raise ValueError("Unknown weight unit")
    return value * factors[from_unit] / factors[to_unit]


def temperature_converter(value, from_unit, to_unit):
    """Convert temperature between C, F and K."""
    units = ["C", "F", "K"]
    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown temperature unit")

    if from_unit == "C":
        celsius = value
    elif from_unit == "F":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if celsius < -273.15:
        raise ValueError("Temperature below absolute zero")

    if to_unit == "C":
        return celsius
    elif to_unit == "F":
        return (celsius * 9 / 5) + 32
    else:
        return celsius + 273.15


def main():
    """Run the unit converter menu."""
    while True:
        print("\n===== SMART UNIT CONVERTER =====")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Quit")

        try:
            choice = input("Enter your choice: ")

            if choice == "4":
                print("Thank you for using the converter!")
                break

            if choice not in ["1", "2", "3"]:
                print("Invalid choice. Try again.")
                continue

            value = float(input("Enter value: "))
            from_unit = input("From unit: ").strip().lower()
            to_unit = input("To unit: ").strip().lower()

            if choice == "1":
                result = length_converter(value, from_unit, to_unit)
            elif choice == "2":
                result = weight_converter(value, from_unit, to_unit)
            else:
                result = temperature_converter(
                    value, from_unit.upper(), to_unit.upper()
                )

            print(f"Result: {result:.4f} {to_unit}")

        except ValueError as error:
            print("Error:", error)
        except (EOFError, KeyboardInterrupt):
            print("\nProgram closed.")
            break


if __name__ == "__main__":
    main()