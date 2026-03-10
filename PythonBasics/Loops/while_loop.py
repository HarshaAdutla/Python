# While loops will execute until a condition is satisfied. If the condition is not satisfied then it goes to the infinite execution.
# We can use the break statement to break while loop and exit from the while loop.

x = 0
while x < 10:
    print(x)
    x += 1
# Now it will print the numbers until the while condition is satisfied. Once the condition is satisfied while loop will stop execution.

# We can put the break methods if we want to in the loop, like below
y = 0
while y < 10:
    if y == 5:
        break
    print(y)
    y += 1
# Now when the number reaches the 5 it goes to the if condition and it will break the while loop execution.
