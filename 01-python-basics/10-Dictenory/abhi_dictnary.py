
# Python Dictionaries
# Key-value pairs

# 1. Creating a Dictionary
student = {
    "name": "Abhiram",
    "age": 24,
    "course": "Python",
    "marks": 85
}

# 2. Accessing Values
print(student["name"])
print(student.get("age"))

# 3. Adding Items
student["city"] = "Kerala"

# 4. Updating Values
student["marks"] = 95

# 5. Removing Items
student.pop("age")

# 6. Dictionary Methods
print(student.keys())
print(student.values())
print(student.items())

# 7. Checking if Key Exists
print("name" in student)

# 8. Looping Through Dictionary
for key, value in student.items():
    print(f"{key}: {value}")

# 9. Dictionary Length
print(len(student))

# 10. Nested Dictionary
students = {
    "student1": {"name": "Abhiram", "age": 24},
    "student2": {"name": "Rahul", "age": 22}
}

print(students["student1"]["name"])

# 11. Dictionary Comprehension
numbers = [1, 2, 3, 4, 5]
squares = {n: n ** 2 for n in numbers}

print(squares)
