# Python Lists

#1. Creating a list
list1 = [1, 2, 3, 4, 5]
print(list1)

#2. Accessing elements in a list
print(list1[0])  # Accessing the first element
print(list1[2])  # Accessing the third element
print(list1[-1])  # Accessing the last element

#3. Slicing a list
print(list1[0:3])  # Slicing the list
print(list1[2:5])  # Slicing the list

#4. List methods
list2 = [6, 7, 8, 9, 10]
print(len(list2))  # Length of the list
print(max(list2))  # Maximum value in the list
print(min(list2))  # Minimum value in the list

#5. List operations
list3 = [1, 2, 3]
list4 = [4, 5, 6]
print(list3 + list4)  # Concatenation
print(list3 * 3)  # Repetition

#6. modifying a list
list1.append(6)  # Adding an element to the end of the list
print(list1)

list1.insert(2, 10)  # Inserting an element at a specific index
print(list1)

list1.remove(10)  # Removing an element from the list
print(list1)        


#7. Iterating through a list
for item in list1:
    print(item)

#8. List comprehension
squared_list = [x**2 for x in list1]
print(squared_list)  # Output: [1, 4, 9, 16, 25, 36]

#9. length of a list
print(len(list1))  # Output: 6


#10. looping through a list with index
for index, value in enumerate(list1):
    print(f"Index: {index}, Value: {value}")


#11. nesting lists
nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(nested_list[0])  # Output: [1, 2, 3]

# List methods:
list1.sort()#sorts in ascending order
list1.sort(reverse=True)#sorts in descending order
list1.reverse()#reverses the list
print(list1.index(3))#returns the index of the first occurrence of the specified value
print(list1.count(3))#returns the number of occurrences of the specified value
list1.extend(list2)#adds the elements of list2 to the end of list1
list1.clear()#removes all elements from the list
