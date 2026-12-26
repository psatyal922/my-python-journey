# 1. What is OOP?
# Object-Oriented Programming (OOP) is a
#  programming approach where we organize
#  code using classes and objects.

# Instead of writing all functionality 
# separately, we group related data and functions together.

# For example, an employee has:
# - Data: name, employee ID, salary.
# - Behaviors: display details, calculate salary.
# OOP helps build reusable, organized and 
# maintainable applications.


# 2. What is a Class?
# A class is a blueprint for creating objects.

class Student:
    name = "Abhiram"
    age = 25


student = Student()

print(student.name)
print(student.age)

# 3. What is an Object?
# An object is an instance of a class.

class Employee:
    pass


employee1 = Employee()
employee2 = Employee()

print(employee1)
print(employee2)

# employee1 and employee2 are two 
# separate objects created 
# from the same class.

# 4. Adding Attributes and Methods

class Employee:

    def display(self):
        print("Employee details")


employee = Employee()

employee.display()

# 5. Multiple Objects
# Each object can maintain its own data.

class Employee:
    def set_details(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)


employee1 = Employee()
employee2 = Employee()

employee1.set_details("Abhiram", 25000)
employee2.set_details("John", 30000)

employee1.display()
employee2.display()

# 6. Why Use OOP?
# Without OOP	With OOP
# Code can become repetitive	Reusable structure
# Data and functions are separate	Data and methods are grouped
# Harder to maintain large programs	Easier to organize
# Less structured	More structured

# 7. Important OOP Terminology
# Term	Meaning
# Class	Blueprint
# Object	Instance of a class
# Attribute	Data belonging to an object
# Method	Function inside a class
# Instance	Another name for an object
# self	Reference to the current object



# MODULE 24 - OOP INTRODUCTION
# Classes and Objects


# 1. Create a Class
class Employee:
    pass


# 2. Create Objects
employee1 = Employee()
employee2 = Employee()

print(employee1)
print(employee2)


# 3. Class with Attributes and Methods
class Student:

    def display(self):
        print("Student details")


student = Student()
student.display()


# 4. Object Attributes
class Employee:

    def set_details(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


# Create separate objects
employee1 = Employee()
employee2 = Employee()

employee1.set_details("Abhiram", 25000)
employee2.set_details("John", 30000)

employee1.display()
employee2.display()


# 5. Multiple Objects
class Car:

    def set_details(self, brand, model):
        self.brand = brand
        self.model = model

    def start(self):
        print(self.brand, self.model, "started")


car1 = Car()
car2 = Car()

car1.set_details("Toyota", "Innova")
car2.set_details("Honda", "City")

car1.start()
car2.start()
