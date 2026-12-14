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

## Intermediate Level (11–20)

# 11. **Student Grade Calculator:** Accept marks for five subjects.
#  Calculate total marks, average, percentage, 
# and grade based on the percentage. Also check whether 
# the student has passed all subjects.


# Student Grade Calculator

mark1 = int(input("Enter subject 1 marks: "))
mark2 = int(input("Enter subject 2 marks: "))
mark3 = int(input("Enter subject 3 marks: "))
mark4 = int(input("Enter subject 4 marks: "))
mark5 = int(input("Enter subject 5 marks: "))

# Calculate total
total = mark1 + mark2 + mark3 + mark4 + mark5

# Calculate average
average = total / 5

# Calculate percentage
percentage = (total / 500) * 100

# Calculate grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

# Check pass or fail (minimum 35 in each subject)
if (mark1 >= 35 and mark2 >= 35 and mark3 >= 35
    and mark4 >= 35 and mark5 >= 35):
    result = "Passed"
else:
    result = "Failed"

# Display results
print("\n----- STUDENT RESULT -----")
print("Total Marks:", total, "/ 500")
print("Average:", average)
print("Percentage:", percentage, "%")
print("Grade:", grade)
print("Result:", result)


# 12. **Leap Year Checker:** Accept a year and 
# determine whether it is a leap year using conditional 
# statements and logical operators.
# Leap Year Checker

year = int(input("Enter a year: "))

if year % 400 == 0:
    print(year, "is a Leap Year")

elif year % 100 == 0:
    print(year, "is NOT a Leap Year")

elif year % 4 == 0:
    print(year, "is a Leap Year")

else:
    print(year, "is NOT a Leap Year")

# 13. **Multiplication Table:** 
# Accept a number and print its multiplication table 
# from 1 to 10 using a loop.


number = int(input("Enter a number: "))

for i in range(1, 11):
    result = number * i
    print(number, "x", i, "=", result)

# 14. **Sum of Natural Numbers:** Accept a 
# positive integer and calculate the sum of all natural 
# numbers from 1 up to that number.

number = int(input("Enter a number: "))

total = 0

for i in range(1, number + 1):
    total = total + i

print("Sum:", total)


# 15. **Factorial Calculator:** Accept 
# a number and calculate its factorial using a loop.

number = int(input("Enter a number: "))

factorial = 1

if number < 0:
    print("Factorial is not defined for negative numbers")

else:
    for i in range(1, number + 1):
        factorial = factorial * i

    print("Factorial:", factorial)

# 16. **Vowel and Consonant Counter:**
#  Accept a sentence and count the total vowels, 
# consonants, digits, spaces, and special characters.

sentence = input("Enter a sentence: ")

vowels = 0
consonants = 0
digits = 0
spaces = 0
special_characters = 0

for char in sentence:

    if char.lower() in "aeiou":
        vowels += 1

    elif char.isalpha():
        consonants += 1

    elif char.isdigit():
        digits += 1

    elif char == " ":
        spaces += 1

    else:
        special_characters += 1


print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)
print("Special Characters:", special_characters)

# 17. **Palindrome Checker:** Accept a 
# word and determine whether it is a palindrome. 
# Ignore uppercase and lowercase differences.

word = input("Enter a word: ")

word = word.lower()

reverse_word = word[::-1]

if word == reverse_word:
    print("It is a Palindrome")

else:
    print("It is not a Palindrome")

# 18. **Prime Number Checker:** Accept a
#  number and determine whether it is prime. 
# Display an appropriate message.

number = int(input("Enter a number: "))

is_prime = True

if number <= 1:
    is_prime = False

else:
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break

if is_prime:
    print(number, "is a Prime Number")
else:
    print(number, "is Not a Prime Number")

# 19. **Number Reversal:** Accept an integer 
# and reverse its digits using a loop. Also calculate
#  the sum of its digits.

number = int(input("Enter a number: "))

temp = abs(number)
reverse = 0
digit_sum = 0

while temp > 0:
    digit = temp % 10

    reverse = (reverse * 10) + digit
    digit_sum += digit

    temp = temp // 10

if number < 0:
    reverse = -reverse

print("Reversed number:", reverse)
print("Sum of digits:", digit_sum)

# 20. **Fibonacci Sequence:** Accept the number
#  of terms and generate the Fibonacci 
# sequence using a loop.

terms = int(input("Enter the number of terms: "))

first = 0
second = 1

for i in range(terms):
    print(first, end=" ")

    next_number = first + second

    first = second
    second = next_number