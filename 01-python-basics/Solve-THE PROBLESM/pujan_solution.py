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
