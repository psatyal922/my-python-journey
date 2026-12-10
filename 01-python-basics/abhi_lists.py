
# ==================================================
# PYTHON LISTS
# ==================================================

# A list is a collection used to store multiple values in a single variable.

# For example, instead of creating separate variables for each programming language:

python = "Python"
java = "Java"
csharp = "C#"

# You can use a list:

programming_languages = ["Python", "Java", "C#"]


# ==================================================
# 1. CREATING LISTS
# ==================================================

# List of strings
languages = ["Python", "Java", "JavaScript"]

# List of integers
numbers = [10, 20, 30, 40]

# List of floating-point numbers
prices = [10.5, 20.75, 30.25]

# Empty list
items = []

print(languages)
print(numbers)
print(prices)
print(items)


# ==================================================
# 2. ACCESSING LIST ELEMENTS
# ==================================================

languages = ["Python", "Java", "JavaScript", "C++"]

print(languages[0])
print(languages[1])
print(languages[2])
print(languages[3])


# ==================================================
# 3. NEGATIVE INDEXING
# ==================================================

# Negative indexing allows you to access elements from the end of a list.

languages = ["Python", "Java", "JavaScript", "C++"]

print(languages[-1])  # C++
print(languages[-2])  # JavaScript
print(languages[-3])  # Java
print(languages[-4])  # Python


# ==================================================
# 4. LIST SLICING
# ==================================================

# Slicing allows you to access a range of elements from a list.

# Syntax:
# list_name[start:end:step]

numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])   # [20, 30, 40]
print(numbers[:3])    # [10, 20, 30]
print(numbers[2:])    # [30, 40, 50, 60]
print(numbers[:])     # Entire list
print(numbers[::2])   # Every second element
print(numbers[::-1])  # Reverse order


# ==================================================
# 5. CHANGING LIST ELEMENTS
# ==================================================

# Lists are mutable, meaning their elements can be changed.

languages = ["Python", "Java", "JavaScript"]

languages[1] = "C++"

print(languages)


# ==================================================
# 6. INSERTING ELEMENTS
# ==================================================

# insert() adds an element at a specific index.

# Syntax:
# list_name.insert(index, value)

languages = ["Python", "Java"]

languages.insert(1, "C++")

print(languages)


# ==================================================
# 7. APPENDING ELEMENTS
# ==================================================

# append() adds an element at the end of the list.

languages = ["Python", "Java"]

languages.append("JavaScript")

print(languages)


# ==================================================
# 8. EXTENDING A LIST
# ==================================================

# extend() adds multiple elements from another iterable.

languages = ["Python", "Java"]

languages.extend(["C++", "JavaScript"])

print(languages)


# Difference between append() and extend()

numbers = [10, 20]

numbers.append([30, 40])

print(numbers)
# [10, 20, [30, 40]]

numbers = [10, 20]

numbers.extend([30, 40])

print(numbers)
# [10, 20, 30, 40]


# ==================================================
# 9. REMOVING ELEMENTS USING remove()
# ==================================================

# remove() removes the first matching value.

languages = ["Python", "Java", "C++"]

languages.remove("Java")

print(languages)


# ==================================================
# 10. REMOVING ELEMENTS USING pop()
# ==================================================

# pop() removes and returns an element using its index.
# If no index is provided, it removes the last element.

languages = ["Python", "Java", "C++"]

removed_language = languages.pop(1)

print(removed_language)
print(languages)

languages.pop()

print(languages)


# ==================================================
# 11. DELETING ELEMENTS USING del
# ==================================================

# del deletes an element or a range of elements.

languages = ["Python", "Java", "C++", "JavaScript"]

del languages[1]

print(languages)

# Delete a range of elements
del languages[0:2]

print(languages)

# Delete the entire list
# del languages


# ==================================================
# 12. CLEARING A LIST
# ==================================================

# clear() removes all elements but keeps the list variable.

languages = ["Python", "Java", "C++"]

languages.clear()

print(languages)


# ==================================================
# 13. FINDING THE LENGTH OF A LIST
# ==================================================

# len() returns the total number of elements.

languages = ["Python", "Java", "C++"]

print(len(languages))


# ==================================================
# 14. CHECKING IF AN ELEMENT EXISTS
# ==================================================

# in checks whether an element exists.
# not in checks whether an element does not exist.

languages = ["Python", "Java", "C++"]

print("Python" in languages)
print("JavaScript" in languages)

print("JavaScript" not in languages)


# ==================================================
# 15. LOOPING THROUGH A LIST
# ==================================================

# Using for loop

languages = ["Python", "Java", "C++"]

for language in languages:
    print(language)


# Using while loop

languages = ["Python", "Java", "C++"]

i = 0

while i < len(languages):
    print(languages[i])
    i += 1


# Using enumerate()
# enumerate() provides both index and value.

languages = ["Python", "Java", "C++"]

for index, language in enumerate(languages):
    print(index, language)


# ==================================================
# 16. SORTING A LIST
# ==================================================

# sort() sorts the original list in ascending order.

numbers = [50, 10, 40, 20, 30]

numbers.sort()

print(numbers)


# Sorting in descending order

numbers = [50, 10, 40, 20, 30]

numbers.sort(reverse=True)

print(numbers)


# sorted() returns a new sorted list without modifying the original.

numbers = [50, 10, 40, 20, 30]

sorted_numbers = sorted(numbers)

print(sorted_numbers)
print(numbers)


# ==================================================
# 17. REVERSING A LIST
# ==================================================

# reverse() reverses the original list.

numbers = [10, 20, 30, 40]

numbers.reverse()

print(numbers)


# ==================================================
# 18. COUNTING ELEMENTS
# ==================================================

# count() returns how many times a value appears.

numbers = [10, 20, 10, 30, 10, 40]

print(numbers.count(10))


# ==================================================
# 19. FINDING THE INDEX OF AN ELEMENT
# ==================================================

# index() returns the index of the first matching element.

languages = ["Python", "Java", "C++"]

print(languages.index("Java"))


# ==================================================
# 20. COPYING A LIST
# ==================================================

# copy() creates a shallow copy of a list.

original = ["Python", "Java", "C++"]

copied = original.copy()

copied.append("JavaScript")

print(original)
print(copied)


# Assigning a list to another variable does not create a copy.

original = [10, 20, 30]

copied = original

copied.append(40)

print(original)
print(copied)

# Both variables refer to the same list.


# ==================================================
# 21. JOINING TWO LISTS
# ==================================================

# The + operator combines two lists.

list1 = [10, 20, 30]
list2 = [40, 50, 60]

result = list1 + list2

print(result)


# ==================================================
# 22. MULTIPLYING A LIST
# ==================================================

# The * operator repeats the elements of a list.

numbers = [10, 20]

result = numbers * 3

print(result)


# ==================================================
# 23. NESTED LISTS
# ==================================================

# A list can contain other lists.
# These are called nested lists.

students = [
    ["Abhi", 22],
    ["Rahul", 23],
    ["Arun", 21]
]

print(students[0])
print(students[0][0])
print(students[0][1])

print(students[1][0])
print(students[2][1])


# ==================================================
# 24. LIST COMPREHENSION
# ==================================================

# List comprehension provides a shorter way to create lists.

# Normal approach

numbers = [1, 2, 3, 4, 5]

squares = []

for number in numbers:
    squares.append(number ** 2)

print(squares)


# Using list comprehension

numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]

print(squares)


# List comprehension with conditions

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = [number for number in numbers if number % 2 == 0]

print(even_numbers)


# ==================================================
# 25. BUILT-IN FUNCTIONS WITH LISTS
# ==================================================

numbers = [10, 20, 30, 40, 50]

print(len(numbers))  # Number of elements
print(max(numbers))  # Largest element
print(min(numbers))  # Smallest element
print(sum(numbers))  # Sum of elements
print(sorted(numbers))  # Sorted copy


# ==================================================
# 26. DIFFERENT DATA TYPES IN A LIST
# ==================================================

# A list can contain different types of data.

data = [
    "Abhi",
    22,
    75.5,
    True,
    None
]

print(data)


# ==================================================
# 27. CHECKING THE TYPE OF A LIST
# ==================================================

# type() returns the data type of a variable.

languages = ["Python", "Java", "C++"]

print(type(languages))


# ==================================================
# 28. LIST MUTABILITY
# ==================================================

# Lists are mutable.
# This means we can modify their elements after creation.

numbers = [10, 20, 30]

numbers[0] = 100

print(numbers)


# ==================================================
# 29. ITERATING THROUGH LIST USING RANGE()
# ==================================================

# range() can be used to access list elements using indexes.

languages = ["Python", "Java", "C++"]

for i in range(len(languages)):
    print(i, languages[i])


# ==================================================
# 30. NESTED LIST USING LOOPS
# ==================================================

# A nested list can be accessed using nested loops.

students = [
    ["Abhi", 22],
    ["Rahul", 23],
    ["Arun", 21]
]

for student in students:
    for value in student:
        print(value)


# ==================================================
# 31. COPYING A LIST USING SLICING
# ==================================================

# Slicing [:] creates a shallow copy of a list.

original = [10, 20, 30]

copied = original[:]

copied.append(40)

print(original)
print(copied)


# ==================================================
# 32. LIST COMPREHENSION WITH IF-ELSE
# ==================================================

# We can use if-else conditions inside list comprehension.

numbers = [1, 2, 3, 4, 5, 6]

results = [
    "Even" if number % 2 == 0 else "Odd"
    for number in numbers
]

print(results)


# ==================================================
# 33. USING ANY() AND ALL()
# ==================================================

# any() returns True if at least one element is True.
# all() returns True if every element is True.

numbers = [2, 4, 6, 8]

print(any(number > 5 for number in numbers))
print(all(number % 2 == 0 for number in numbers))


# ==================================================
# 34. LIST UNPACKING
# ==================================================

# List unpacking assigns list elements to separate variables.

languages = ["Python", "Java", "C++"]

first, second, third = languages

print(first)
print(second)
print(third)


# Using * to collect remaining elements

numbers = [10, 20, 30, 40, 50]

first, *remaining = numbers

print(first)
print(remaining)


# ==================================================
# 35. CREATING A LIST USING range()
# ==================================================

# range() can be converted into a list using list().

numbers = list(range(1, 6))

print(numbers)

# Output: [1, 2, 3, 4, 5]


# ==================================================
# 36. REMOVING DUPLICATES
# ==================================================

# set() removes duplicate values.
# Converting back to a list creates a list of unique values.
# Note: set does not guarantee the original list order.

numbers = [10, 20, 10, 30, 20, 40]

unique_numbers = list(set(numbers))

print(unique_numbers)


# ==================================================
# 37. SHALLOW COPY AND NESTED LISTS
# ==================================================

# copy() creates a shallow copy.
# Nested lists are still shared between the original and copied lists.

original = [[10, 20], [30, 40]]

copied = original.copy()

copied[0][0] = 100

print(original)
print(copied)


# deepcopy() creates an independent copy, including nested lists.

import copy

original = [[10, 20], [30, 40]]

copied = copy.deepcopy(original)

copied[0][0] = 100

print(original)
print(copied)


# ==================================================
# END OF PYTHON LISTS
# ==================================================
