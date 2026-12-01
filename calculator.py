import math

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\n--- Calculator Menu ---")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus")
print("6. Power")
print("7. Floor Division")
print("8. Square Root (First Number)")
print("9. Percentage")
print("10. Exit")

choice = input("Choose an operation: ")

if choice == "1":
    print("Result:", num1 + num2)

elif choice == "2":
    print("Result:", num1 - num2)

elif choice == "3":
    print("Result:", num1 * num2)

elif choice == "4":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero")

elif choice == "5":
    print("Result:", num1 % num2)

elif choice == "6":
    print("Result:", num1 ** num2)

elif choice == "7":
    print("Result:", num1 // num2)

elif choice == "8":
    if num1 >= 0:
        print("Result:", math.sqrt(num1))
    else:
        print("Cannot calculate square root of a negative number")

elif choice == "9":
    print("Result:", (num1 * num2) / 100)

elif choice == "10":
    print("Calculator closed")

else:
    print("Invalid choice")