# Break, Continue, and Pass statements in Python

# break - exits the loop completely
for i in range(10):
    if i == 5:
        break
    print(i)

# continue - skips the rest of the code inside the loop for the current iteration and moves to the next iteration
for i in range(10):
    if i == 5:
        continue
    print(i)

# pass - does nothing, acts as a placeholder
for i in range(10):
    if i == 5:
        pass
    print(i)


#basically:
# break - exits the loop completely
# continue - skips the rest of the code inside the loop for the current iteration and moves to the next iteration
# pass - does nothing, acts as a placeholder