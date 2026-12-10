
# =====================================================
# PYTHON STRINGS - COMPLETE GUIDE
# =====================================================

# 1. Creating Strings
print("\n--- 1. Creating Strings ---")

name = "Abhiram"
message = 'Hello Python'
multiline = """This is
a multiline
string."""

print(name)
print(message)
print(multiline)


# 2. String Length
print("\n--- 2. String Length ---")

text = "Python Programming"

print(len(text))  # Total number of characters


# 3. Accessing Characters (Indexing)
print("\n--- 3. String Indexing ---")

language = "Python"

print(language[0])   # P (First character)
print(language[1])   # y
print(language[5])   # n (Last character)
print(language[-1])  # n (Last character)
print(language[-2])  # o (Second last)


# 4. String Slicing
print("\n--- 4. String Slicing ---")

word = "Programming"

print(word[0:4])    # Prog
print(word[4:])     # ramming
print(word[:6])     # Progra
print(word[::2])    # Every second character
print(word[::-1])   # Reverse string


# 5. String Concatenation
print("\n--- 5. String Concatenation ---")

first_name = "Abhiram"
last_name = "T"

full_name = first_name + " " + last_name

print(full_name)


# 6. String Repetition
print("\n--- 6. String Repetition ---")

print("Python " * 3)
print("-" * 30)


# 7. String Membership
print("\n--- 7. String Membership ---")

sentence = "Python is easy to learn"

print("Python" in sentence)       # True
print("Java" in sentence)         # False
print("Java" not in sentence)     # True


# 8. Changing Uppercase and Lowercase
print("\n--- 8. Case Conversion ---")

text = "Hello Python"

print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.title())
print(text.swapcase())


# 9. Removing Spaces
print("\n--- 9. Removing Spaces ---")

text = "   Hello Python   "

print(text.strip())   # Remove both sides
print(text.lstrip())  # Remove left spaces
print(text.rstrip())  # Remove right spaces


# 10. Finding and Counting
print("\n--- 10. Find and Count ---")

text = "Python is easy. Python is powerful."

print(text.find("Python"))    # First position
print(text.rfind("Python"))   # Last position
print(text.count("Python"))   # Number of occurrences


# 11. Replacing Strings
print("\n--- 11. Replace ---")

text = "I love Java"

new_text = text.replace("Java", "Python")

print(new_text)


# 12. Splitting Strings
print("\n--- 12. Split ---")

data = "Apple,Banana,Orange"

fruits = data.split(",")

print(fruits)
print(fruits[0])
print(fruits[1])


# 13. Joining Strings
print("\n--- 13. Join ---")

fruits = ["Apple", "Banana", "Orange"]

result = ", ".join(fruits)

print(result)


# 14. Checking String Content
print("\n--- 14. String Validation ---")

print("Python".isalpha())      # Only alphabets
print("12345".isdigit())       # Only digits
print("Python123".isalnum())   # Alphabets and digits
print("hello".islower())       # Lowercase
print("HELLO".isupper())       # Uppercase
print("Hello World".istitle()) # Title case
print("   ".isspace())         # Only whitespace


# 15. Checking Starting and Ending
print("\n--- 15. Startswith and Endswith ---")

text = "Python Programming"

print(text.startswith("Python"))
print(text.endswith("Programming"))


# 16. String Formatting (f-Strings)
print("\n--- 16. F-String Formatting ---")

name = "Abhiram"
age = 24
language = "Python"

print(f"My name is {name}")
print(f"I am {age} years old")
print(f"I am learning {language}")

# Expressions inside f-strings
print(f"Next year I will be {age + 1}")


# 17. Format Method
print("\n--- 17. Format Method ---")

name = "Abhiram"
age = 24

print("My name is {} and I am {} years old".format(name, age))


# 18. Escape Characters
print("\n--- 18. Escape Characters ---")

print("Hello\nPython")       # New line
print("Hello\tPython")       # Tab space
print("He said \"Hello\"")   # Double quote
print('It\'s Python')        # Single quote
print("C:\\Users\\Abhi")     # Backslash


# 19. Raw Strings
print("\n--- 19. Raw Strings ---")

path = r"C:\Users\Abhi\Documents"

print(path)


# 20. Multiline Strings
print("\n--- 20. Multiline Strings ---")

message = """Welcome to Python.
Learn programming.
Build real-world projects."""

print(message)


# 21. String Alignment
print("\n--- 21. String Alignment ---")

text = "Python"

print(text.center(20, "-"))
print(text.ljust(20, "-"))
print(text.rjust(20, "-"))


# 22. Padding with Zeros
print("\n--- 22. Zero Padding ---")

number = "25"

print(number.zfill(5))  # 00025


# 23. Partition
print("\n--- 23. Partition ---")

text = "Python is powerful"

print(text.partition("is"))
print(text.rpartition("is"))


# 24. String Immutability
print("\n--- 24. String Immutability ---")

text = "Python"

# Strings cannot be modified directly.
# text[0] = "J"  # This causes TypeError

# Create a new string instead.
text = "J" + text[1:]

print(text)  # Jython


# 25. Comparing Strings
print("\n--- 25. String Comparison ---")

print("Python" == "Python")
print("Python" != "Java")
print("Apple" < "Banana")


# 26. Ord and Chr
print("\n--- 26. ASCII / Unicode ---")

print(ord("A"))  # Character to Unicode number
print(chr(65))   # Unicode number to character


# 27. Formatting Numbers Inside Strings
print("\n--- 27. Number Formatting ---")

price = 1250.5678

print(f"Price: {price:.2f}")
print(f"Price: {price:,.2f}")


# 28. Enumerate Characters
print("\n--- 28. Enumerate ---")

word = "Python"

for index, character in enumerate(word):
    print(index, character)


# 29. Loop Through a String
print("\n--- 29. String Loop ---")

for character in "Python":
    print(character)


# 30. Practical Example
print("\n--- 30. Practical Example ---")

full_name = "  abhiram t  "

# Clean the name
clean_name = full_name.strip().title()

# Count characters
length = len(clean_name)

# Display formatted output
print(f"Name: {clean_name}")
print(f"Characters: {length}")
print(f"Uppercase: {clean_name.upper()}")
print(f"Lowercase: {clean_name.lower()}")

print("\n--- END OF PYTHON STRING GUIDE ---")
