
# ==========================================
# PYTHON LAMBDA FUNCTIONS
# ==========================================
# lambda functions are anonymous functions defined 
# using the lambda keyword. They can take any number of arguments but 
# can only have one expression. Lambda functions are often used for short
# , simple operations and are commonly used with function
# s like map(), filter(), and sorted().

# 1. No arguments
greet = lambda: "Hello Python"
print(greet())

# 2. One argument
square = lambda x: x * x
print(square(5))

# 3. Multiple arguments
add = lambda a, b: a + b
print(add(10, 20))

# 4. Conditional expression
check_even = lambda x: "Even" if x % 2 == 0 else "Odd"
print(check_even(10))

# 5. Largest number
largest = lambda a, b: a if a > b else b
print(largest(10, 20))

# 6. map()
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)

# 7. filter()
even = list(filter(lambda x: x % 2 == 0, numbers))
print(even)

# 8. sorted()
names = ["John", "Alexander", "Sam", "Abhiram"]
sorted_names = sorted(names, key=lambda x: len(x))
print(sorted_names)

# 9. Sort dictionaries
students = [
    {"name": "John", "age": 22},
    {"name": "Alex", "age": 20},
    {"name": "Abhiram", "age": 24}
]

sorted_students = sorted(students, key=lambda x: x["age"])
print(sorted_students)
