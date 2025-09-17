# Task 3
while True:
    password = input("Enter a password: ")
    errors = []

    if len(password) < 8:
        errors.append("Password must be at least 8 characters.")
    if not any(char.isdigit() for char in password):
        errors.append("Password must include at least one digit.")
    if not any(char.isupper() for char in password):
        errors.append("Password must include at least one uppercase letter.")

    if not errors:
        print("Password accepted.")
        break
    else:
        print("Invalid password:")
        for error in errors:
            print("*", error)
        print("Try again.\n")
