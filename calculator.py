while True:

    print("\n===== INTERACTIVE CALCULATOR =====")

    print("1. Calculator")
    print("2. Unit Converter")
    print("3. Currency Converter")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        op = int(input("Select operation: "))

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if op == 1:
            print("Result:", a + b)

        elif op == 2:
            print("Result:", a - b)

        elif op == 3:
            print("Result:", a * b)

        elif op == 4:
            if b != 0:
                print("Result:", a / b)
            else:
                print("Cannot divide by zero")

        else:
            print("Invalid operation")

    elif choice == 2:

        print("\n1. KM to Miles")
        print("2. KG to Pounds")
        print("3. Celsius to Fahrenheit")

        op = int(input("Select conversion: "))
        value = float(input("Enter value: "))

        if op == 1:
            print("Miles:", value * 0.621371)

        elif op == 2:
            print("Pounds:", value * 2.20462)

        elif op == 3:
            print("Fahrenheit:", (value * 9/5) + 32)

        else:
            print("Invalid choice")

    elif choice == 3:

        print("\n1. INR to USD")
        print("2. USD to INR")

        op = int(input("Select conversion: "))
        amount = float(input("Enter amount: "))

        rate = 85

        if op == 1:
            print("USD:", amount / rate)

        elif op == 2:
            print("INR:", amount * rate)

        else:
            print("Invalid choice")

    elif choice == 4:
        print("Thank you for using our calculator!")
        break

    else:
        print("Invalid choice")