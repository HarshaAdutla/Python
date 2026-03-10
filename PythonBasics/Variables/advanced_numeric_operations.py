# Range:-

for i in range(1, 11):
    sentence = "Value is {}".format(i)
    print(sentence)

# It means it will start from 1 and go to 11, but range includes the starting value but excludes the ending value.
# So if we want to print until 10 then, we use 11 (11-1 = 10)
# And if we want to print the value with 0's.
for i in range(1, 11):
    sentence = "Value is {:02}".format(i)
    print(sentence)

# If we want three 0's just add :03.
for i in range(1, 11):
    sentence = "Value is {:03}".format(i)
    print(sentence)


pi = 3.14159265

# To print the value of pi.
print(pi)
# But if we wat to print only the first two decimal values then
sentence = "Value of pi is {:.02f}".format(pi)
print(sentence)
# If we want three then,
sentence = "Value of pi is {:.03f}".format(pi)
print(sentence)


# Let's say we want to print a large number and with a comma separator we need to mention it in the placeholder, like below
sentence = '1 MB is equal to {:,} bytes'.format(1000**2)
print(sentence)
# If we want two decimals after the number,
sentence = '1 MB is equal to {:,.02f} bytes'.format(1000**2)
print(sentence)