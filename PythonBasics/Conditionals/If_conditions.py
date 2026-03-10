# We use these if conditions to verify and proceed if certain is satisfied.
from traceback import print_tb

language = "Telugu"

if language == "Telugu":
    print("Language is Telugu")

# So when the condition is satisfied then the code inside will be executed if it is not satisfied then execution won't go inside that if block.

if language == "English":
    print("Language is Telugu")
print("Condition not satisfied")
# Above the language is English so it is not satisfied so it didn't execute the inside code.


# We can use the mathematical operations in the conditions.
# Mathematical Operations:-
# Equal                     ==      # Above Example
# Not equal                 !=
# Less than                 <
# Greater than              >
# Less than or equal        <=
# Greater than or equal     >=

# Not Equal:-
if 3 != 4:  # The condition is True, so it will go inside.
    print("Yes 3 is not Equal to 4.")

# Less than:-
if 6 < 10:
    print("Less than condition is satisfied.")

# Greater than:-
if 6 > 10:
    print("Greater than condition is satisfied.")

# Less than or equal:-
if 4 <= 10:
    print("Less then or equal condition is satisfied.")

# Greater than or equal:-
if 4 >= 4:
    print("Greater than or equal condition is satisfied")

# All these were already explained in the numeric section.


# Apart from these operations, we can also have some other conditions which we can use.
# Which are and, or & not

# And 'and' condition:-
# If we want to check any two conditions in one if statement we use and operator.
# Which means, we can write multiple conditions in one if statement and the code will be executed after all the conditions are true,
# even if one condition is failed then it won't execute that if block.

x = 10

if x <= 20 and x >= 9:  # We can write this condition is simplified way also like this (if 20 >= x >= 9:)
    print("Both conditions satisfied.")

if x == 12 and x == 10:
    print("Both conditions satisfied.")
# This won't be executed because only one condition is satisfied.
# Example 2:
user = 'Admin'
logged_in = True
if user == 'Admin' and logged_in:
    print("Welcome Admin.")
else:
    print("User Need to Login.")


# Or 'or' condition:-
# This is also same as 'and' condition, we can write multiple conditions in one statement.
# Even if one condition is satisfied then the if block will be executed.
y = 14

if y == 10 or y >= 12:
    print("At least one condition is satisfied. Second condition is Satisfied.")

if y == 14 or y == 11:
    print("Here first condition is satisfied.")

# Not 'not' condition:
# Like and & or conditions not is also same, we use the not condition along with the and & or conditions.
user = 'Admin'
logged_in = False
if not logged_in:
    print("Admin Logged In")


# Object Identity: 'is'

# Keyword 'is' and '===' looks to do a similar operation but they are different.

a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)   # True
# This is true because both lists are same.
print(a is b)   # False
# Because 'is' keyword checks the memory location. These two list may be same, but they are different in the memory location.

# We can print the id's also if we want to verify.
print(id(a))
print(id(b))
# Two id's will be printed those are not same that's why it gave us False as the output. For each run id's will change.

# Instead of creating a new list with same values if we create a list like this  a = b then the memory is also same then it will give True.


# False Values:
    # False
    # None
    # Zero of any value
    # Any empty sequence. Ex:- '', (), []
    # ANy empty mapping(dictionary). Ex:- {}

condition  = 0
if condition:
    print("Return True")
else:
    print("Returns False")

