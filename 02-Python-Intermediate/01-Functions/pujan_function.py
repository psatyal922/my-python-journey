#function
# A function is a reusable block of code that performs a specific task.
# syntax:
''''def function_name(parameters):
    # Function body
    statements
    return value'''

#example
def add(a, b):
    print(a + b)

add(10, 20)

#output: 30

# Return statement: The return statement sends a value from a function back to the place where the function was called.

def add(a, b):
    return a + b

result = add(10, 20)

print(result)
#or
def add(a, b):
    return a + b

print(add(10, 20))

#output: 30


#multiple return values: A function can return multiple values by separating them with commas. The returned values can be assigned to multiple variables.
def calculate(a, b):
    sum_result = a + b
    difference = a - b
    return sum_result, difference

x, y = calculate(20, 10)

print("Sum:", x)
print("Difference:", y)
#output:
#Sum: 30
#Difference: 10

#pass statement: The pass statement is used as a placeholder for future code. It allows you to define a function without any implementation.
def my_function():
    pass    

#built-in functions: Python provides a wide range of built-in functions that can be used without the need for importing any modules. Some commonly used built-in functions include print(), len(), type(), str(), int(), float(), list(), dict(), and many more.

#function arguments:
# Python functions can accept arguments, which are values passed to the function when it is called. There are different types of function arguments:
# 1. default arguments: Default arguments are values that are assigned to function parameters if no value is provided during the function call. They allow you to define functions with optional parameters.
def greet(name, message="Hello"):
    print(message, name)
greet("Alice")
greet("Bob", "Hi")

#keyword arguments: Keyword arguments allow you to specify the values of function parameters by explicitly naming them during the function call. This provides clarity and flexibility in passing arguments.
greet(name="Charlie", message="Hey there!")
