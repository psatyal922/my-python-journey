# 1. What are Instance Variables?
# Instance variables are variables 
# that belong to individual objects.

# Each object can have its own values.
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


employee1 = Employee("Abhiram", 25000)
employee2 = Employee("John", 30000)

print(employee1.name)
print(employee2.name)

# 2. Instance Attributes
# Attributes represent the data stored 
# in an object.

# You can access them using dot notation.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age


student = Student("Abhiram", 25)

print(student.name)
print(student.age)


# 3. Instance Methods
# Instance methods are functions
# inside a class that operate on individual objects.

# They receive self as the first parameter.


class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)

    def increase_salary(self, amount):
        self.salary += amount


employee = Employee("Abhiram", 25000)

employee.display()

employee.increase_salary(5000)

employee.display()



# 5. Instance Variables vs Class Variables
# Instance Variable	Class Variable
# Belongs to an object	Belongs to the class
# Each object can have a different value	Shared by instances unless shadowed
# Usually defined using self	Defined directly inside the class




class Employee:
    company = "Kerala Vision"

    def __init__(self, name):
        self.name = name


emp1 = Employee("Abhiram")
emp2 = Employee("John")

print(emp1.name)
print(emp2.name)

print(emp1.company)
print(emp2.company)