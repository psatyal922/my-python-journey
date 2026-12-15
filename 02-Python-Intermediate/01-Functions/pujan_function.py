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