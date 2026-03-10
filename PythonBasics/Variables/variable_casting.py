# We can perform the addition operation using + symbol. If we define any number in quotes that will be treated as a string so when we define
# numbers inside quotes and did the mathematical operations then they won't work as expected.

num1 = '100'
num2 = '200'

print(num1 + num2)
# Now these two are strings, and if apply addition on these will get 100200 as output because we are concatenating two strings not adding two integers
# So we need to cast these two variables into integers then it will work.

num_1 = int(num1)
num_2 = int(num2)

print(num_1 + num_2)

# Converting the type of the variables is called casting.
