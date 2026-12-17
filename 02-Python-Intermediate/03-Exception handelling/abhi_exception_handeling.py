# Exception handling allows you to 
# handle errors without unexpectedly terminating your program.


# PYTHON EXCEPTION HANDLING

# 1. Basic try-except
try:
    number = int("abc")
except ValueError:
    print("Invalid number.")


# 2. Multiple Exceptions
try:
    a = 10
    b = 0
    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero.")

except TypeError:
    print("Invalid data type.")


# 3. else
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Division error.")
else:
    print("Result:", result)


# 4. finally
try:
    print("Executing program.")
except Exception as error:
    print(error)
finally:
    print("Program completed.")


# 5. raise
def check_age(age):
    if age < 18:
        raise ValueError("You must be 18 or older.")
    return "Access granted."


try:
    print(check_age(20))
except ValueError as error:
    print("Error:", error)


# 6. Custom Exception
class InsufficientBalanceError(Exception):
    pass


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance.")
    return balance - amount


try:
    print("Remaining:", withdraw(5000, 6000))
except InsufficientBalanceError as error:
    print(error)


# 7. Catching General Exceptions
try:
    result = 10 / 0
except Exception as error:
    print("Unexpected error:", error)
