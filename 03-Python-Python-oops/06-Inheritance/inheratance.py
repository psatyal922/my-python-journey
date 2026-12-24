# 1. Single Inheritance
# One child class inherits from one parent class.

class Employee:
    def work(self):
        print("Employee is working")


class Developer(Employee):
    def code(self):
        print("Developer is coding")


dev = Developer()
dev.work()  # Inherited method
dev.code()

# 2. Multilevel Inheritance
# A class inherits from another child class, creating multiple levels.

class Person:
    def introduce(self):
        print("I am a person")


class Employee(Person):
    def work(self):
        print("I am working")


class Developer(Employee):
    def code(self):
        print("I am coding")


dev = Developer()
dev.introduce()
dev.work()
dev.code()


# 4. Using super()
# super() allows a child class to call methods from its parent class, commonly its constructor.


class Employee:
    def __init__(self, name):
        self.name = name


class Developer(Employee):
    def __init__(self, name, language):
        super().__init__(name)
        self.language = language


dev = Developer("Abhi", "Python")

print(dev.name)
print(dev.language)


# 5. Method Overriding
# A child class can provide its own implementation of a parent method.

class Employee:
    def work(self):
        print("General employee work")


class Developer(Employee):
    def work(self):
        print("Writing code")


dev = Developer()
dev.work()  # Writing code