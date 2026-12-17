# 1. What is Recursion?
# Recursion is a programming technique in which 
# a function calls itself to solve a problem.

# Instead of solving the entire problem at once, a r
# ecursive function breaks it into smaller problems until it
#  reaches a condition where it can stop.

# A recursive function generally has two important parts:
# 1. Base Case: The condition that stops the recursion.
# 2. Recursive Case: The part where the function calls itself.



# ==========================================
# PYTHON RECURSION
# ==========================================

# 1. Countdown
def countdown(n):
    if n == 0:
        return

    print(n)
    countdown(n - 1)


countdown(5)


# 2. Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


print(factorial(5))


# 3. Sum of numbers
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


print(sum_numbers(5))


# 4. Fibonacci
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


for i in range(8):
    print(fibonacci(i), end=" ")

print()


# 5. Reverse string
def reverse_string(text):
    if len(text) <= 1:
        return text

    return reverse_string(text[1:]) + text[0]


print(reverse_string("Python"))


# 6. Sum of list
def list_sum(numbers):
    if len(numbers) == 0:
        return 0

    return numbers[0] + list_sum(numbers[1:])


print(list_sum([10, 20, 30, 40]))
