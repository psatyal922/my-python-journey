### Section 1 – Functions

# **Q1.** Create a function called `greet()` that prints 
# `"Welcome to Python Programming!"`. Call the function three times.


def greet():
    print("Welcome to Python Programming!")

greet()
greet()
greet()


# **Q2.** Create a function called `calculate_area()` 
# that accepts the length and width of a rectangle and returns its area.


def calculate_area(length, width):
    return length * width



# **Q3.** Create a function called `is_even()` that accepts a numbe
# r and returns `True` if the number is even, otherwise returns `False`.

def is_even(number):
    return number % 2 == 0


# ### Section 2 – Function Arguments

# **Q4.** Create a function called `student_details()`
#  that accepts a student's name, age, and course using keyword
#  arguments. Print all the details.

def student_details(name, age, course):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Course: {course}")

# **Q5.** Create a function called `calculate_total()
# ` that accepts two required numbers and one optional discount
#  percentage (default value: 0). Return the final amount after applying the discount.

def calculate_total(price, quantity, discount=0):
    total = price * quantity
    final_amount = total - (total * discount)
    return final_amount

# **Q6.** Create a function using `*args` that accepts
#  any number of integers and returns their sum.

def sum_numbers(*args):
    return sum(args)

# **Q7.** Create a function using `**kwargs`
#  that accepts any number of student details and prints
#  each key-value pair.

def print_student_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


### Section 3 – Scope

# **Q8.** Create a global variable called `company = "Kerala Vision"`.
# Create a function that accesses and prints this global variable.


company = "Kerala Vision"
def print_company():
    print(company)

# **Q9.** Create a function with a local variable called `salary`.
# Try accessing it outside the function. Observe the result and explain 
# why it happens.

def print_salary():
    salary = 50000
    print(salary)

# **Q10.** Create a global variable `count = 0`. Write a function that
# uses the `global` keyword to increase its value by 1
# every time the function is called.

count = 0
def increase_count():
    global count
    count += 1
    return count


### Section 4 – Lambda Functions

# **Q11.** Create a lambda function that
# accepts two numbers and returns their multiplication.

multiply = lambda x, y: x * y





# **Q12.** Use a lambda function with `map()
# ` to convert the following list of temperatures
#  from Celsius to Fahrenheit:

# ```python
# temperatures = [0, 10, 20, 30, 40]
# ```
fahrenheit = list(map(lambda c: (c * 9/5) + 32, [0, 10, 20, 30, 40]))

# Formula: Fahrenheit = (Celsius × 9/5) + 32.

# **Q13.** Use a lambda function with `filter()` to 
# extract all numbers greater than 50 from the following list:


# ```python
# numbers = [12, 65, 34, 89, 45, 72, 10, 55]
# ```

filtered_numbers = list(filter(lambda x: x > 50, [12, 65, 34, 89, 45, 72, 10, 55]))
# ---

### Section 5 – Recursion

# **Q14.** Create a recursive function to calculate 
# the factorial of a given number.

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)



# Example: 5! = 5 × 4 × 3 × 2 × 1 = 120.

# **Q15.** Create a recursive function that calculates
#  the sum of all integers from 1 to N.



def sum_integers(n):
    if n == 1:
        return 1
    else:
        return n + sum_integers(n - 1)
# Example: N = 5 → 1 + 2 + 3 + 4 + 5 = 15.

# **Q16.** Create a recursive function to generate
#  the Fibonacci sequence up to N terms.

# Example: N = 7 → 0, 1, 1, 2, 3, 5, 8.

def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        seq = fibonacci(n - 1)
        seq.append(seq[-1] + seq[-2])
        return seq

    ### Section 6 – Modules

# **Q17.** Create your own Python module named `calculator.py`
#  containing the following functions:

# - add(a, b)
# - subtract(a, b)
# - multiply(a, b)
# - divide(a, b)

# Create another file named `main.py` and import the calculator module. Use all four functions.

# ---

# ### Section 7 – Packages

# **Q18.** Create a Python package named `math_operations` with the following structure:

# ```text
# math_operations/
#     __init__.py
#     arithmetic.py
#     geometry.py

# main.py
# ```

# Requirements:

# - In `arithmetic.py`, create addition, subtraction, multiplication, and division functions.
# - In `geometry.py`, create functions to calculate the area of a circle and rectangle.
# - Import and use these functions in `main.py`.

# ---

# ### Section 8 – Virtual Environments

# **Q19.** Create a virtual environment
#  named `.venv` for a Python project.

# Perform the following tasks:

# 1. Create the virtual environment.
# 2. Activate it using Windows PowerShell.
# 3. Install the `requests` package.
# 4. Check the installed packages using `pip list`.
# 5. Deactivate the virtual environment.

# ---

# ### Section 9 – Practical Application

# **Q20.** Build a command-line Student Management System
#  using functions, modules, packages, and a virtual environment.

# Requirements:

# 1. Create a function to add a student.
# 2. Create a function to display all students.
# 3. Create a function to search for a student by name.
# 4. Create a function to calculate the average marks.
# 5. Use `*args` or `**kwargs` in at least one function.
# 6. Use lambda functions to sort students by marks.
# 7. Organize your code into separate modules.
# 8. Create a package for student-related operations.
# 9. Use a virtual environment for the project.
# 10. Store student information using dictionaries and lists.

# **Expected Output:**

# ```text
# ===== Student Management System =====

# 1. Add Student
# 2. Display Students
# 3. Search Student
# 4. Calculate Average Marks
# 5. Sort Students by Marks
# 6. Exit

# Enter your choice:
# ```

# ---

# ## Completion Checklist

# - [ ] Q1–Q3: Functions
# - [ ] Q4–Q7: Function Arguments
# - [ ] Q8–Q10: Scope
# - [ ] Q11–Q13: Lambda Functions
# - [ ] Q14–Q16: Recursion
# - [ ] Q17: Modules
# - [ ] Q18: Packages
# - [ ] Q19: Virtual Environments
# - [ ] Q20: Mini Project

# **Goal:** Complete all 20 questions independently before moving to Phase 3.