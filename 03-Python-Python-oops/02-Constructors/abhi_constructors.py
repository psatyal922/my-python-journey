# # 1. What is a Constructor?
# # A constructor is a special method that Python 
# # calls automatically when you create an object.

# In Python, we use __init__()
#  to initialize an object's attributes.

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


employee = Employee("Abhiram", 25000)

print(employee.name)
print(employee.salary)

# Practical Example – Employee Management



class Employee:

    def __init__(self, name, employee_id, department, salary):
        self.name = name
        self.employee_id = employee_id
        self.department = department
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("ID:", self.employee_id)
        print("Department:", self.department)
        print("Salary:", self.salary)


# Creating Objects
employee1 = Employee(
    "Abhiram",
    101,
    "Software Development",
    25000
)

employee2 = Employee(
    "John",
    102,
    "Technical Support",
    30000
)


# Display Details
employee1.display()

print("----------------")

employee2.display()
