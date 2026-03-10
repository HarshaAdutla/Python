"""If something is enclosed in a single or double quote then that text will be considered as a string.
    Even if we enclose any number in quotes then that will be treated a string not an integer."""

message = "Hello"
print(message)

# We should not use multiple single or double quotes in one string.
# message1 = 'Harsha's World'   # Invalid, won't be recognized as string.
# We can use double and single quotes in one string to make it valid.
# If any string contains a single quote inside we should enclose it with double quotes. Like below
message0 = "Harsha's World"

# If we want to use only one type of quote we can escape that using backslash, like below.
message1 = 'Harsha\'s World'  # Now this is valid
print(message1)

# If we want to write a multiline string then we will use three double quotes.
morning_message = """Hello
World.
Good,
Morning"""
print(morning_message)

# To know anything about anything we can use the help method.
print(help(str))
# This will print all the operations which we can perform on strings.

# If we want to know particularly about something we can pass that method directly to the help method.
print(help(str.upper))