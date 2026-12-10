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

age = 20

if age >= 18:
    print("You are eligible to vote")



# //////////////////////////////////////////////////////////////////////////////////////////

# Python Indentation
# Indentation means adding spaces at the beginning of a line.

# Python uses indentation to identify blocks of code.

# example 

age = 20

if age >= 18:
    print("Eligible")
    print("Registration allowed")

print("Program completed")


# Notice:
# - The first two print statements are inside the if block.
# - The last print statement is outside the if block.
# Important rules:
# - Python conventionally uses four spaces for indentation.
# - Statements inside the same block should have consistent indentation.
# - Incorrect indentation can cause IndentationError.
# Unlike Java, Python does not use curly braces {} to define code blocks.


# ////////////////////////////////////////////////////////////////////////////////////////

# The if-else Statement

# The if-else statement provides two possible execution paths.
# - If the condition is true, execute the if block.
# - If the condition is false, execute the else block.

age = 16

if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")


# ///////////////////////////////////////////////////////////////////////////////////////////

# . The if-elif-else Statement

mark = 85

if mark >= 90:
    print("Grade A")
elif mark >= 80:
    print("Grade B")
elif mark >= 70:
    print("Grade C")
elif mark >= 50:
    print("Grade D")
else:
    print("Fail")

# ///////////////////////////////////////////////////////////////////////////////////////////////

# Nested if Statements

# if condition1:
#     if condition2:
#         # Executes if both conditions are true
#     else:
#         # Executes if condition1 is true
#         # but condition2 is false
# else:
#     # Executes if condition1 is false

# example :

age = 25
has_license = True

if age >= 18:
    if has_license:
        print("You can drive")
    else:
        print("You need a driving license")
else:
    print("You are not eligible to drive")






