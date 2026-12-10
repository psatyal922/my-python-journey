# Conditional statements allow a program to make decisions based on certain conditions.

# For example:
# - If a person's age is 18 or above, allow registration.
# - If a student's mark is above 50, display Pass.
# - If the username and password are correct, allow login.
# - Otherwise, display an error message.



# ////////////////////////////////////////////////////////////////////////////////////////

# The main conditional statements are:
# 1. if
# 2. if-else
# 3. if-elif-else
# 4. Nested if
# 5. Shorthand conditional expressions


# if statement:

age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible for registration.")
else:
    print("You are not eligible for registration.")

# Python Indentation
# Indentation means adding spaces at the beginning of a line.
  
if age >= 18:
    print("Eligible")
    print("Registration allowed")

print("Program completed")

# Notice:
# - The first two print statements are inside the if block.
# - The last print statement is outside the if block and will always execute.

# if-else Statement:
if age >= 18:
    print("Eligible")
    print("Registration allowed")
else:
    print("Not eligible")
    print("Registration not allowed")

print("Program completed")

# if-elif-else Statement:
if age < 18:
    print("Not eligible")
    print("Registration not allowed")
elif age >= 18 and age < 65:
    print("Eligible")
    print("Registration allowed")
else:
    print("Senior citizen")
    print("Special registration process applies")


# Nested if Statement:
if age >= 18:
    print("Eligible")
    if age < 65:
        print("Standard registration process applies")
    else:
        print("Senior citizen registration process applies")