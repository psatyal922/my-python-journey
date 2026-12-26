# 1. Instance variables vs class variables

class Employee:
    company = "Kerala Vision"  # Class variable

    def __init__(self, name, salary):
        self.name = name       # Instance variable
        self.salary = salary   # Instance variable


emp1 = Employee("Abhi", 25000)
emp2 = Employee("Rahul", 28000)

print(emp1.name)       # Abhi
print(emp2.name)       # Rahul

print(Employee.company)  # Kerala Vision
print(emp1.company)       # Kerala Vision



class Employee:
    company = "Kerala Vision"
    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    def display(self):
        print(self.name, self.salary, self.company)

    @classmethod
    def change_company(cls, name):
        cls.company = name

    @classmethod
    def get_employee_count(cls):
        return cls.employee_count


emp1 = Employee("Abhi", 25000)
emp2 = Employee("Rahul", 28000)

emp1.display()
emp2.display()

Employee.change_company("New Company")

print("Updated company:", Employee.company)
print("Total employees:", Employee.get_employee_count())
