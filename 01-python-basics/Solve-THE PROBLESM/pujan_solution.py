#ans 1
name = str(input("Enter your name: "))
age = int(input("Enter your age: "))
city = str(input("Enter your city: "))
favorite_programming_language = str(input("Enter your favorite programming language: "))    
print(f"Hello {name}, you are {age} years old, live in {city}, and your favorite programming language is {favorite_programming_language}.")

#ANS 2

x=int(input("Enter a number: "))
y=int(input("Enter another number: "))
addition = x + y
subtraction = x - y
multiplication = x * y
division = x / y
floor_division = x // y
modulus = x % y
exponentiation = x ** y
print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")
print(f"Division: {division}")
print(f"Floor Division: {floor_division}")
print(f"Modulus: {modulus}")
print(f"Exponentiation: {exponentiation}")

#ans 3
a=12
b=5.5
c= True
d= "Hello, World!"
e= 0
print(f"a: {a}, type: {type(a)}")
print(f"b: {b}, type: {type(b)}")
print(f"c: {c}, type: {type(c)}")
print(f"d: {d}, type: {type(d)}")
print(f"e: {e}, type: {type(e)}")

#ans 4
temperature_celsius = float(input("Enter temperature in Celsius: "))
temperature_fahrenheit = (temperature_celsius * 9/5) + 32
print(f"Temperature in Fahrenheit: {temperature_fahrenheit}")

#ans 5
length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))  
if length <= 0 or width <= 0:
    print("Length and width must be positive numbers.") 
else:
    area = length * width
    perimeter = 2 * (length + width)
    print(f"Area of rectangle: {area}")
    print(f"Perimeter of rectangle: {perimeter}")

#ans 6
DOB=input("Enter your date of birth (YYYY-MM-DD): ")
from datetime import datetime, date
birth_date = datetime.strptime(DOB, "%Y-%m-%d").date()
today = date.today()
age = today.year - birth_date.year - (today.month < birth_date.month)
if (age>= 18):
    print("You are eligible to vote.")
print(f"Your age is: {age}")

#ans 7
number = int(input("Enter a number: "))
if number % 2 == 0:
    print(f"{number} is even.")
else:
    print(f"{number} is odd.")  
if number > 0:
    print(f"{number} is positive.")
elif number < 0:
    print(f"{number} is negative.")
else:
    print(f"{number} is zero.")

#ans 8
x = str(input("Enter a string: "))
uppercase_string = x.upper()
lowercase_string = x.lower()
titlecase_string = x.title()
length_of_string = len(x)
reverse_string = x[::-1]
print(f"Uppercase: {uppercase_string}")
print(f"Lowercase: {lowercase_string}")
print(f"Titlecase: {titlecase_string}")
print(f"Length: {length_of_string}")
print(f"Reverse: {reverse_string}")

#ans 9
product_name = str(input("Enter product name: "))
product_price = float(input("Enter product price: "))
product_quantity = int(input("Enter product quantity: "))
total_cost = product_price * product_quantity
print(f"Product Name: {product_name} and Total Cost: {total_cost}")

#ans 10
x = int(input("Enter a number: "))
y = int(input("Enter another number: "))
z = int(input("Enter a third number: "))
largest = max(x, y, z)
smallest = min(x, y, z)
if (x == y == z):
    print("All three numbers are equal.")
else:
    print(f"The largest number is: {largest}")
    print(f"The smallest number is: {smallest}")


#intermediate questions

#11.Accept marks for five subjects. Calculate total marks, average, percentage, and grade based on the percentage. Also check whether the student has passed all subjects.
subject1 = float(input("Enter marks for subject 1: "))
subject2 = float(input("Enter marks for subject 2: "))
subject3 = float(input("Enter marks for subject 3: "))
subject4 = float(input("Enter marks for subject 4: "))
subject5 = float(input("Enter marks for subject 5: "))

total_marks = subject1 + subject2 + subject3 + subject4 + subject5
average_marks = total_marks / 5
percentage = (total_marks / 500) * 100

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
else:
    grade = "D"

print(f"Total Marks: {total_marks}")
print(f"Average Marks: {average_marks}")
print(f"Percentage: {percentage}")
print(f"Grade: {grade}")

if subject1 >= 40 and subject2 >= 40 and subject3 >= 40 and subject4 >= 40 and subject5 >= 40:
    print("The student has passed all subjects.")
else:
    print("The student has not passed all subjects.")


#12.Accept a year and determine whether it is a leap year using conditional statements and logical operators.

year = int(input("Enter a year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a leap year.")
else:
    print(year, "is not a leap year.")

#13.Accept a number and print its multiplication table from 1 to 10 using a loop.
number = int(input("Enter a number: "))

print(f"Multiplication table for {number}:")
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

#14. Accept a positive integer and calculate the sum of all natural numbers from 1 up to that number.
n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    total = 0
    for i in range(1, n + 1):
        total += i
    print(f"The sum of all natural numbers from 1 to {n} is: {total}")

#15. Accept a number and calculate its factorial using a loop.
n = int(input("enter a number: "))
if n == 0:
    print("The factorial of 0 is 1.")
else:
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    print(f"The factorial of {n} is: {factorial}")


#16. Accept a sentence and count the total vowels, consonants, digits, spaces, and special characters.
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

print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")
print(f"Digits: {digits}")
print(f"Spaces: {spaces}")
print(f"Special Characters: {special_characters}")


#17. Accept a word and determine whether it is a palindrome. Ignore uppercase and lowercase differences.
word = input("Enter a word: ")
# Convert the word to lowercase for case-insensitive comparison     
word = word.lower()
# Check if the word is equal to its reverse
if word == word[::-1]:
    print(f"{word} is a palindrome.")
else:
    print(f"{word} is not a palindrome.")


#18. Accept a number and determine whether it is prime. Display an appropriate message.
number = int(input("Enter a number: "))
if number > 1:
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            print(f"{number} is not a prime number.")
            break
    else:
        print(f"{number} is a prime number.")


#19. Accept an integer and reverse its digits using a loop. Also calculate the sum of its digits.
num = int(input("Enter an integer: "))
original_num = num
reversed_num = 0
digit_sum = 0

while num > 0:
    digit = num % 10
    reversed_num = reversed_num * 10 + digit
    digit_sum += digit
    num //= 10

print(f"Original number: {original_num}")
print(f"Reversed number: {reversed_num}")
print(f"Sum of digits: {digit_sum}")


#20. Accept the number of terms and generate the Fibonacci sequence using a loop.
n = int(input("Enter the number of terms: "))
a, b = 0, 1
print("Fibonacci sequence:")
for _ in range(n):
    print(a)
    a, b = b, a + b