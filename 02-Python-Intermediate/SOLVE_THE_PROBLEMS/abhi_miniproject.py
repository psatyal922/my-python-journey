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
studentlist=[]

def addstudent(id,age,mark):

    newstudent={"id":id,
                "age":age,
                "mark":mark}
    
    studentlist.append(newstudent)
    print(id,age,mark)

def displayall():
    for student in studentlist:
        print("ID:", student["id"])
        print("Age:", student["age"])
        print("Mark:", student["mark"])
        print("-------------------")

def searchstudent(searchid,name):
    found=False
    for student in studentlist:
            if student["id"]==searchid or student["name"]==name :
                 print("ID:", student["id"])
                 print("Age:", student["age"])
                 print("Mark:", student["mark"])
                 print("-------------------")
                 found=True

    if not found:
         print("studnet not found ")


def calculateaverage():
     totalmark=0
     average=0
     if len(studentlist)!=0:
        for student in studentlist:
                  temp=student["mark"]
                  totalmark=totalmark+temp

        average=totalmark/len(studentlist)
        print("average mark : " ,average)

     else:print("there is studnet data ")
          
     
     

    
          
                  
    
                 
            






print(" ===== Student Management System =====")




# ```text
# ===== Student Management System =====

# 1. Add Student
# 2. Display Students
# 3. Search Student
# 4. Calculate Average Marks
# 5. Sort Students by Marks
# 6. Exit

# Enter your choice:
# ```

# ---
