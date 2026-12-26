# Encapsulation is an OOP concept that combines data and methods inside a class and 
#     controls how that data is accessed or modified.

# For example, in a bank account, you shouldn't directly
#  change the account balance without validation.


# 1. Public attributes
# Public attributes can be accessed and modified from anywhere.


class Employee:
    def __init__(self, name):
        self.name = name


emp = Employee("Abhi")
print(emp.name)

emp.name = "Rahul"
print(emp.name)


# 2. Protected attributes (_)

# A single underscore indicates that an attribute is
# intended for internal or subclass use.

# It is a convention, not strict access protection.


class Employee:
    def __init__(self):
        self._salary = 25000


emp = Employee()
print(emp._salary)  # Accessible, but intended for internal use



# 3. Private attributes (__)
# A double underscore triggers name mangling. This makes accidental access from outside the class harder.


class Employee:
    def __init__(self):
        self.__salary = 25000

    def get_salary(self):
        return self.__salary


emp = Employee()
print(emp.get_salary())




# 4. Getters and setters
# Getters retrieve values, while setters modify values with validation.


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance")


account = BankAccount(5000)

print(account.get_balance())

account.set_balance(8000)
print(account.get_balance())

account.set_balance(-100)


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance")


account = BankAccount(5000)

print(account.get_balance())

account.set_balance(8000)
print(account.get_balance())

account.set_balance(-100)


# 5. Python properties (@property)
# Python provides @property to access methods like attributes.

# This is a cleaner way to implement getters and setters.


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            raise ValueError("Balance cannot be negative")


account = BankAccount(5000)

print(account.balance)  # Getter

account.balance = 8000  # Setter
print(account.balance)


