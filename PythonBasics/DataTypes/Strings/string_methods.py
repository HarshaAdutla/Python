# There are some string functionalities which are given by the python which we can use to modify and play around with the strings.


# To turn any string in to lower case.
message = "Hello World"
# Lower:-
# This lower() function will turn all the capital letters into small letters.
lower_string = message.lower()
print(lower_string)

# Upper:-
# This upper() function will turn all the characters into upper case letters.
upper_string = message.upper()
print(upper_string)

# Capitalize:-
# This will turn the first character in the string to upper case.
capitalize_string = message.capitalize()
print(capitalize_string)

# Title:-
# This will turn first character of each word to upper case.
title_string = lower_string.title()
print("Title String is:" + title_string)

# Swap case:-
# This function will turn lower case into upper case and upper case into lower case.
print("Swap case is: " + message.swapcase())

# Count:-
# To count any word or characters on the string we will use the count method.
print(message.count('Hello'))  # Only one hello was there in the string
print(message.count('l'))  # # l's were there in the string

# Case fold:-
# This method will turn text into aggressive lower case.
new_message = "Straße"
print(new_message.lower())
print(new_message.casefold())

# Find:-
# To find any word or character we can use find method this will print the index of that word or character.
print(message.find('W'))
print(message.find('llo'))
# If we enter something which is not there in the string it will return the negative 1 (-1)
print(message.find('Good'))

# Replace:-
# We can replace text using replace method.
replaced_message = message.replace("World", "Universe")
print("Replaced Message is:" + replaced_message)
# If we use replace without defining a new variable it won't work.
message = message.replace("World", "Universe")
print(message)
# This prints the old message only. Like above, we need to define a new variable or define with the same variable name for this replaced method



# If we want to know what are all methods which we can perform on anything we can use the dir method.
print(dir(message))
# This will print the list of methods which we can apply on the message variable.


# Removing https from the string
sample_url = "https://google.com"
print(sample_url.lstrip("https://"))
# Output is: google.com

# We can do this very same thing using index as well. Which is mentioned in the indexing_strings script.

# Removing the .com from the URL
print(sample_url.rstrip(".com"))
# Output is: https://google