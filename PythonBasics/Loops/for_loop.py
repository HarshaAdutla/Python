courses = ["Math", "Science", "Biology", "Art", "Physics"]
for course in courses:
    print(course)

# If we want the index also we need to use the enumerate method. Like below
for index, course in enumerate(courses):
    print(index, course)

print("**** Start With 1 Index ****")
# This will print the index from 0 but if I want the index to start from 1 then we can do that in the loop condition.
for index, course in enumerate(courses, start=1):
    print(index, course)

# There are two keywords in the loops which we can use which are 1. Break and 2. Continue
# We use break to stop the execution at a certain point when required condition is satisfied.
# We use continue when certain condition is satisfied.

# Let's say I have a very big list of numbers and i want to break the looping once the expected number is matched that time we can use the break
# keyword.

number_list = [1, 2, 3, 4, 5, 6]
print("**** Continue ****")
for number in number_list:
    if number == 3:
        print("Number reached 6.")
        break
    print(number)
# Once the condition is satisfied then the break method will execute and breaks the for loop.
# Break statement will break the for loop completely.

# Same way we can use the continue keyword also.But the continue method continue the execution.
print("**** Continue ****")
for number in number_list:
    if number == 4:
        print("Found it.!")
        continue
    print(number)


# Nested Loops (loop inside a loop):-

for number in number_list:
    for letter in "abc":
        print(number, letter)

# Here first it will take one number and executes the inner loop with all the letters and then it will take the second number and executes the
# inner loop with second number like that the execution will happen.

""" Range Function """
# We can use the range function it will give the number from the specific range. It will go up to but not including end value.
print("**** Range Function ****")
for number in range(8):
    print(number)

# Now the above loop will execute from 0 to 7(it excludes the last value) so it will print 0 to 7.
# If we want to start at any specific value we can do that by mentioning the starting value.
for number in range(1, 10): # Stating value is 1.
    print(number)

# We can mention the step also. We will define the step after the range value, like below
for number in range(2, 10, 3):
    print(number)

# Here starting value is 2 and end value is 10 and the step value is 3. so irt will print 2, 5, 8
