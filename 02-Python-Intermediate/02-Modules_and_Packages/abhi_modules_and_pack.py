# 1. What is a Module?
# A module is a Python file containing reusable
# code, such as functions, variables and classes.

# Instead of writing everything in one file, you
# can split your code into multiple files.


# ==================================================
# PYTHON MODULES AND PACKAGES
# ==================================================


# 1. Import a Complete Module

import math

print("Square Root:", math.sqrt(25))
print("Pi:", math.pi)
print("Factorial:", math.factorial(5))


# 2. Import Specific Functions

from math import sqrt, pow

print("Square Root:", sqrt(64))
print("Power:", pow(2, 3))


# 3. Import Using an Alias

import random as r

print("Random Number:", r.randint(1, 100))


# 4. Import Multiple Standard Library Modules

import datetime
import statistics

today = datetime.date.today()

numbers = [10, 20, 30, 40, 50]

print("Today's Date:", today)
print("Average:", statistics.mean(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))


# 5. Create and Use a Custom Module
# Example structure:
#
# project/
#   main.py
#   calculator.py
#
# calculator.py:
# def add(a, b):
#     return a + b
#
# main.py:

# import calculator
# print(calculator.add(10, 20))


# 6. Import a Specific Function from a Module

# from calculator import add
# print(add(10, 20))


# 7. Module Alias

# import calculator as calc
# print(calc.add(10, 20))


# 8. The __name__ Variable

def greet():
    print("Hello from Python Modules!")


if __name__ == "__main__":
    greet()


# 9. Working with the os Module

import os

print("Current Directory:", os.getcwd())
print("Operating System:", os.name)


# 10. Working with the pathlib Module

from pathlib import Path

current_path = Path.cwd()

print("Current Path:", current_path)
print("Path Exists:", current_path.exists())


# 11. Working with the json Module

import json

user = {
    "name": "Abhiram",
    "age": 25,
    "language": "Python"
}

json_data = json.dumps(user, indent=4)

print("JSON Data:")
print(json_data)

converted_data = json.loads(json_data)

print("User Name:", converted_data["name"])


# 12. pip - External Package Installation
#
# Install:
# py -m pip install requests
#
# List installed packages:
# py -m pip list
#
# Show package details:
# py -m pip show requests
#
# Uninstall:
# py -m pip uninstall requests


# 13. Virtual Environment
#
# Create:
# py -m venv .venv
#
# Activate (Windows PowerShell):
# .venv\Scripts\Activate.ps1
#
# Deactivate:
# deactivate


# 14. requirements.txt
#
# Save installed packages:
# py -m pip freeze > requirements.txt
#
# Install dependencies:
# py -m pip install -r requirements.txt


# ==================================================
# END OF MODULES AND PACKAGES
# ==================================================
