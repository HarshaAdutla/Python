"""Adding two strings is called concatenation."""
greet = "Hello"
message = "Good Morning"

sentence = greet + message
print(sentence)  # This will print HelloGood Morning
# Because we didn't give space at the end of the greet and at the beginning of the message so it added like that to add space we do these

# 1:-
greet = "Hello "
message = "Good Morning"
print(greet + message)  # This will print this "Hello Good Morning"

# 2:-
greet = "Hello"
message = " Good Morning"

print(greet + message)  # This will print this "Hello Good Morning"

# We can access characters using indexes.
print(sentence[3])  # This will print the 'l'

# If we enter index bigger than the length then it will through an index error.
print(sentence[9])  # greet has only 5 characters so maximum index is 4. This will through an index error.

# We can print characters from selected index's.
print(sentence[3:8])  # This will print "loGoo"
# This means we are printing from the third index and ending with the eight index but the catch is it will print from 3rd index to 7th index.
# Because it includes in the starting index and ending index-1

print(sentence[:9])  # This will print "HelloGood"
# This means print from starting to index 9 (index 9-1)

print(sentence[3:])  # This will print "loGood Morning"
# This means print from 3rd index to last index.


# We can perform multiplication on strings.

print(greet * 3)  # This will print HelloHelloHello

# We can perform addition and multiplication strings.


print("**** Join ****")
courses = ["Math", "Science", "Biology", "Art", "Physics"]
# If we want to add all the strings in a list as one long list with comma (,) separator, we can do that using join function.
courses_str = ', '.join(courses)
print(courses_str)  # This becomes one long string
# Output is: Math, Science, Biology, Art, Physics
print(type(courses_str)) # This will print the <str>

# We can pass anything not just the commas.
courses_str = '$ '.join(courses)
print(courses_str)
# Output is: Math$ Science$ Biology$ Art$ Physics

courses_str = '-'.join(courses)
print(courses_str)
# Output is: Math - Science - Biology - Art - Physics


# We can also reverse this string into a list using split function.
courses_list = courses_str.split("-")
print(courses_list)
# Output is: ['Math', 'Science', 'Biology', 'Art', 'Physics']

