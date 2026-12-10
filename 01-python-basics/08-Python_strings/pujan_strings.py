# Python Strings

#1.create a string
string1 = "Hello, World!"
print(string1)

#2.assigning a string to a variable
string2 = 'Python is fun.'
print(string2[0])  # Accessing the first character
print(string2[3])
print(string2[8])

#3. Slicing a string
print(string2[0:6])  # Slicing the string
print(string2[7:10])  # Slicing the string

#4. string operators
string3 = "Hello"
print(string3 + " World!")  # Concatenation
print(string3 * 3)  # Repetition
print("Hello" in string3)  # Membership
print("Python" not in string3)  # Membership


#5. String methods
string4 = "python programming"
print(string4.upper())  # Convert to uppercase
print(string4.lower())  # Convert to lowercase
print(string4.capitalize())  # Capitalize the first letter
print(string4.title())  # Convert to title case
print(string4.replace("python", "Java"))  # Replace a substring


#6. String formatting
name = "Alice"  
age = 25
# Using f-strings (Python 3.6+)
print(f"Hello, my name is {name} and I am {age} years old.")


#7. Escape characters
print("Hello, \"World!\"")  # Double quotes
print('It\'s a beautiful day.')  # Single quote
print("First line\nSecond line")  # Newline
print("Tab\tSeparated")  # Tab


#8. String length
string5 = "Hello, World!"
print(len(string5))  # Length of the string 
