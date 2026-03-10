# Arithmetic Operations
# Addition:               +
# Substraction:           -
# Multiplication:         *
# Division:               /
# Floor division:         //
# Exponent:               **
# Modulus:                %


# Addition:-
print(3 + 2)

# Substraction:-
print(3 - 1)

# Multiplication:-
print(3 * 2)

# Division:-
print(3 / 2)

# Floor Division:-
print(3 // 2)
# Floor division will remove all the decimal values and floors it to the integer number. But for negative numbers it will floors it to the nearest
# number.

print(5 / 3)  # Division value: 1.66666
print(5 // 3)  # Floor value: 1
print(-5 // 3)  # Negative floor value: -2

# As mentioned if the number is negative it will floor to the rearest number.


# Exponent:-
# It will be used to do the square and qubes and all.
print(3 ** 2)
print(4 ** 2)
print(5 ** 3)

# modules:-
# Modules give us the reminder after the division.
print(5 / 2)  # Normal Division
# Output is: 2.5
print(5 % 2)  # Modules
# Output is: 1 (reminder)

# We can use this modulo operator to check a number whether it is even or odd.
# If the reminder is 0 then it is an even number and if it is 1 then it is a odd number.
# Because the output of any number with modulo 2 is either 0 or 1.
print("*****")
print(2 % 2)  # Even
print(3 % 2)  # Odd
print(4 % 2)  # Even
print(5 % 2)  # Odd
print(6 % 2)  # Even

# In arithmetic operations we have an order of execution. Which we can call it as PEMDAS
# Order of execution is:
# Parenthesis
# Exponent
# Multiplication & Division
# Addition & Substraction

print(3 + 2 * (6 * 2) / 2)
# This means first (6 * 2) will be executed, then it will be (3 + 2 * 12 / 2)
# Then 2 * 12 will be executed, then it will be (3 + 24 / 2)
# Now 24/2 Division will be executed, then it will be (3 + 12)
# And the output is: 15.0

# Incrementing Values:
num = 1
num = num + 1
print(num)  # Num become 2
# Value is incremented by 1. We can do this in another way also.
num += 1
print(num)  # Num become 3

# Same way we can also decrement the value.
num -= 1
print(num)  # Num become 2 again


# We have some inbuilt functions were there for the numbers

# ABS:- Absolute values
# This means this will turn any number into positive number by removing the negative sign ( - )
print(abs(-12))
# Output is: 12

# Round:-
# This will round off the value to the nearest value.
print(round(3.786))
# output is: 4
print(round(3.4))
# Output is: 3

# We can also pass how may digits which we need to do the rounding.
print(round(3.51207, 2))
# Output is: 3.51
print(round(3.51987, 2))
# Output is: 3.52



print("*** Comparisons ***")

# Equal                     ==
# Not equal                 !=
# Less than                 <
# Greater than              >
# Less than or equal        <=
# Greater than or equal     >=

# Equal:-
print(3 == 3)
# Output is: True

# Not Equal:-
print(3 != 5)
# Output is: True.  Because I am telling explicitly that they are not equal so It's True.

# Less than:-
# This will print the True or False
print(3 < 6)    # True
print(6 < 3)    # False

# Greater than:-
# This will print the True or False
print(4 > 2)    # True
print(3 > 4)    # False

# Less than or Equal:-
# This will print the True or False
print(4 <= 8)    # True
print(4 <= 4)    # True
print(8 <= 4)    # False

# Greater than or Equal:-
# This will print the True or False
print(8 >= 3)   # True
print(8 >= 8)   # True
print(3 >= 8)   # False







