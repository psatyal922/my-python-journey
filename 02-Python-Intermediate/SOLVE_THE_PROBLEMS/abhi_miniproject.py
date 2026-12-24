# **Q20.** Build a command-line Student Management System
#  using functions, modules, packages, and a virtual environment.

# Requirements:

# 1. Create a function to add a student.
# 2. Create a function to display all students.
# 3. Create a function to search for a student by name.
# 4. Create a function to calculate the average marks.
# 5. Use `*args` or `**kwargs` in at least one function.
# 6. Use lambda functions to sort students by marks.
# 7. Organize your code into separate modules.
# 8. Create a package for student-related operations.
# 9. Use a virtual environment for the project.
# 10. Store student information using dictionaries and lists.

# **Expected Output:**

# ==========================================
# STUDENT MANAGEMENT SYSTEM
# ==========================================

studentlist = []


# 1. ADD STUDENT
def addstudent(id, name, age, mark):

    newstudent = {
        "id": id,
        "name": name,
        "age": age,
        "mark": mark
    }

    studentlist.append(newstudent)

    print("\nStudent added successfully!")


# 2. DISPLAY ALL STUDENTS
def displayall():

    if len(studentlist) == 0:
        print("\nNo students available")
        return

    for student in studentlist:

        print("\nID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Mark:", student["mark"])
        print("------------------------")


# 3. SEARCH STUDENT BY NAME
def searchstudent(name):

    found = False

    for student in studentlist:

        if student["name"].lower() == name.lower():

            print("\nStudent Found!")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Mark:", student["mark"])

            found = True

    if not found:
        print("\nStudent not found")


# 4. CALCULATE AVERAGE MARKS
def calculateaverage():

    if len(studentlist) == 0:
        print("\nNo student data available")
        return

    totalmark = 0

    for student in studentlist:

        totalmark += student["mark"]

    average = totalmark / len(studentlist)

    print("\nAverage Mark:", average)


# 5. SORT STUDENTS USING LAMBDA
def sortstudents():

    if len(studentlist) == 0:
        print("\nNo students available")
        return

    sortedstudents = sorted(
        studentlist,
        key=lambda student: student["mark"],
        reverse=True
    )

    print("\nStudents sorted by marks (Highest to Lowest)")

    for student in sortedstudents:

        print(
            "Name:", student["name"],
            "| Mark:", student["mark"]
        )


# 6. USING *ARGS
def displaymarks(*marks):

    print("\nStudent Marks:")

    for mark in marks:
        print(mark)


# 7. USING **KWARGS
def displaydetails(**details):

    print("\nStudent Details:")

    for key, value in details.items():
        print(key, ":", value)


# ==========================================
# MAIN MENU
# ==========================================

while True:

    print("\n===== Student Management System =====")

    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Calculate Average Marks")
    print("5. Sort Students by Marks")
    print("6. Display Marks (*args)")
    print("7. Display Details (**kwargs)")
    print("8. Exit")

    choice = input("\nEnter your choice: ")


    if choice == "1":

        id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        age = int(input("Enter Student Age: "))
        mark = float(input("Enter Student Mark: "))

        addstudent(id, name, age, mark)


    elif choice == "2":

        displayall()


    elif choice == "3":

        name = input("Enter Student Name to Search: ")

        searchstudent(name)


    elif choice == "4":

        calculateaverage()


    elif choice == "5":

        sortstudents()


    elif choice == "6":

        displaymarks(80, 90, 75, 85)


    elif choice == "7":

        displaydetails(
            name="Abhi",
            age=22,
            course="Python",
            mark=90
        )


    elif choice == "8":

        print("\nThank you for using Student Management System!")
        break


    else:

        print("\nInvalid choice! Please try again.")
