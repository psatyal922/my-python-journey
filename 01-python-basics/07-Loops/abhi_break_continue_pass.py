# break
# break immediately terminates the nearest enclosing loop

for number in range(1, 10):
    if number == 5:
        break

    print(number)

# continue

# continue immediately terminates the current iteration of the nearest enclosing loop
# and continues with the next iteration.


for number in range(1, 10):
    if number == 5:
        continue

    print(number)
