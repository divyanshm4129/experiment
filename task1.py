# Task 1
try:
    age = int(input("Enter your age: "))
    if age < 18:
        print("You are a minor.")
    elif 18 <= age <= 65:
        print("You are an adult.")
    elif age > 65:
        print("You are a senior.")
except ValueError:
    print("Invalid input. Please enter a numeric value for age.")
