"""Using index we can retrieve data from the strings."""

message = "Hello World"

# len() :- length is the python predefined function it will give the length of strings which means how many characters were there in the string
# including the white spaces.

print(message)  # This will print the message
print(len(message))  # This will print the length of the string(How many characters were there in the string)

# Index always starts with zero.
# Printing the first character in the string using index.
print(message[0])  # This will print the character 'H'

# Printing the last character in the string. To do this we don't need count and enter the last character index we can simply enter the negative index.
print(message[-1])  # This will print the character 'd'
print(message[-2])  # This will print the character 'l'

# We can reverse the string using index.
sample_url = "https://google.com"
print(sample_url[::-1])

# Printing the characters based on negative index.
print(sample_url[-4:])

# Removing the https:// from the URL
print(sample_url[8:])
# Output is : google.com

# Removing the .com from the URL
print(sample_url[:-4])
# Output is : https://google


# If we want to remove the both https:// and .com then
print(sample_url[8:-4])
# Output is : google