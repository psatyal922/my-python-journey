
# 1. Basic Function
def greet():
    print("Hello, Python!")

greet()


# 2. Function with Parameters
def greet_user(name):
    print(f"Hello, {name}")

greet_user("Abhiram")


# 3. Return Statement
def add(a, b):
    return a + b

print(add(10, 20))


# 4. Default Parameters
def introduce(name, country="India"):
    print(name, country)

introduce("Abhiram")
introduce("John", "USA")


# 5. Keyword Arguments
def student(name, age):
    print(name, age)

student(age=25, name="Abhiram")


# 6. *args (Multiple Positional Arguments)
def total(*numbers):
    return sum(numbers)

print(total(10, 20, 30, 40))


# 7. **kwargs (Multiple Keyword Arguments)
def details(**info):
    for key, value in info.items():
        print(key, value)

details(name="Abhiram", age=25, city="Ernakulam")


# 8. Lambda Function
square = lambda x: x * x

print(square(5))


# 9. map() and filter()
numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x**2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))

print(squares)
print(evens)


# 10. Recursion
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))


# 11. Type Hints
def multiply(a: int, b: int) -> int:
    return a * b

print(multiply(5, 4))


# 12. Returning Multiple Values
def calculate(a, b):
    return a + b, a - b

addition, subtraction = calculate(20, 10)

print(addition, subtraction)


# 13. Local and Global Variables
message = "Global"

def show_message():
    local_message = "Local"
    print(message, local_message)

show_message()


# 14. Function as an Argument
def double(x):
    return x * 2

def process(value, function):
    return function(value)

print(process(10, double))


# 15. Main Function
def main():
    print("Python Functions Completed!")

if __name__ == "__main__":
    main()
