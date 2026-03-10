# String Concatenation
# We can concatenation two strings using + operations.

greet = "Hello"
name = "Harsha"

message = greet + name
print(message)
# HelloHarsha - this is the output. Now we need to add some text or anything in between them we use quotes like below.
message = greet + "," + name
print(message)
# Output:- Hello,Harsha
# And we can do the concatenation using placeholders. Like below

message = "{},{}".format(greet, name)
print(message)
# Output is: Hello,Harsha


# The above two methods are okay. But we prefer using another type of concatenation which is f strings.
# F-Strings:-

print(f'{greet}, {name}')
# Output is: Hello, Harsha
message = f'F Strings is:- {greet}, {name} how are you?'
print(message)
# print(f'F Strings is:- {greet}, {name} how are you?') # Both are same
# Output:- Hello, Harsha how are you?
# In f strings we can add all the strings and variables all in a single line.
# F strings are most used and preferred concatenation method.

# And we can run other methods directly, like below
print(f'F Strings is:- {greet}, {name.upper()} how are you?') # Name is in upper case now.


