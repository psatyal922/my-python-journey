# ## Beginner Level (1–10)

# 1. **Personal Information:** Write a Python program that accepts your name,
#  age, city, and favourite programming language and displays them in 
#  a formatted profile.
name = "abhi"
city ="kochi"
favourite_lang ="python"

print("Profile\nName:", name, "\nCity:", city ,"\nFavourite_lang:",favourite_lang)

    

# 2. **Basic Calculator:** Accept two numbers from 
# the user and display their addition, subtraction, multiplication, 
# division, floor division, modulus, and exponentiation results.

numb_1 =int(input("enter number 1"));

numb_2 = int(input("input number 2"));

print("sum:",numb_1+ numb_2);
print("subtract:",numb_1 - numb_2);
print("multiplay:",numb_1*numb_2);
print("devision:",numb_1/numb_2);
print("floordivision:",numb_1//numb_2);
print("modulus:",numb_1%numb_2);
print("exponent:",numb_1**numb_2);

# 3. **Data Types:** Create variables using all basic
#  Python data types (`int`, `float`, `str`, `bool`, and `NoneType`). 
# Display their values and data types using `type()`.
# Integer (int) - Whole numbers
age = 25

# Float (float) - Decimal numbers
height = 5.8

# String (str) - Text
name = "Abhi"

# Boolean (bool) - True or False
is_learning = True

# NoneType - Represents no value
address = None


# Display values and their data types
print("Name:", name, "| Type:", type(name))
print("Age:", age, "| Type:", type(age))
print("Height:", height, "| Type:", type(height))
print("Is Learning:", is_learning, "| Type:", type(is_learning))
print("Address:", address, "| Type:", type(address))


# 4. **Temperature Converter:** Accept temperature in Celsius
#  and convert it into Fahrenheit. Use explicit type conversion for user input.
temp =int(input("enter temperature in celsious : "))

print ("temperature F : ",(temp*1.8)+32);


# 5. **Rectangle Calculator:** Accept the length and
#  width of a rectangle. Calculate its area and perimeter 
# and display the results.
length = int(input("enter the length : "))
width = int(input("enter the width: "))

print("area; ",length*width )


# 6. **Age Calculator:** Accept the user's birth year and 
# calculate their approximate age. Display
#  whether they are eligible to vote.

birth_year = int(input("Enter your birth year: "))

age = 2026 - birth_year

eligible_vote = False

if age >= 18:
    eligible_vote = True

print("Your age:", age)
print("Eligible to vote:", eligible_vote)




# 7. **Even or Odd:** Accept an integer and 
# determine whether it is even or odd. Also
#  check whether it is positive, negative, or zero.

number = int(input("Enter a number: "))

# Check Even or Odd
if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# Check Positive, Negative, or Zero
if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")

# 8. **String Operations:** Accept a 
# full name and display it in uppercase, 
# lowercase, and title case. Also display its length and reversed value.

full_name = input("Enter your full name: ")

# Uppercase
print("Uppercase:", full_name.upper())

# Lowercase
print("Lowercase:", full_name.lower())

# Title Case
print("Title Case:", full_name.title())

# Length
print("Length:", len(full_name))

# Reverse
print("Reversed:", full_name[::-1])



# 9. **Shopping Bill:** Accept a product
#  name, price, and quantity. Calculate the total 
# amount and display a formatted bill.

# Accept user inputs
product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

# Calculate total
total_amount = price * quantity

# Display shopping bill
print("\n========== SHOPPING BILL ==========")
print("Product Name:", product_name)
print("Price       : ₹", price)
print("Quantity    :", quantity)
print("----------------------------------")
print("Total Amount: ₹", total_amount)
print("==================================")




# 10. **Number Comparison:** Accept 
# three numbers and identify the largest, smallest, 
# and whether any numbers are equal.


num_1 = float(input("Enter first number: "))
num_2 = float(input("Enter second number: "))
num_3 = float(input("Enter third number: "))

# Find the largest number
if num_1 >= num_2 and num_1 >= num_3:
    largest = num_1
elif num_2 >= num_1 and num_2 >= num_3:
    largest = num_2
else:
    largest = num_3

# Find the smallest number
if num_1 <= num_2 and num_1 <= num_3:
    smallest = num_1
elif num_2 <= num_1 and num_2 <= num_3:
    smallest = num_2
else:
    smallest = num_3

# Check whether any numbers are equal
if num_1 == num_2 or num_2 == num_3 or num_1 == num_3:
    print("Some numbers are equal!")
else:
    print("All numbers are different.")

print("Largest number:", largest)
print("Smallest number:", smallest)

