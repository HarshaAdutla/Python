"""
In python there are some conditions we need to follow to define variables.
    1. Variable names must follow snake_case (recommended)
    2. Variable names CANNOT start with a number
    3. Variable names must NOT contain spaces
    4. Only letters, numbers, and underscores are allowed
    5. Variable names are case-sensitive
    6. Variables should NOT use capital letters
    7. Variables cannot use Python keywords

"""

# 1. Variable names must follow snake_case (recommended):-
user_name = "Harsha"
email_id = "harsha@gmail.com"
mobile_number = 99009909909

# 2. Variable names CANNOT start with a number:-
# 1value = 10 #Not like this
value1 = 12

# 3. Variable names must NOT contain spaces:-
# user name = "Harsha"    # Not like this
user_name = "Harsha"

#  4. Only letters, numbers, and underscores are allowed:-
# Symbols like: @, -, %, . are not allowed.
# user-name = "Harsha"    # Not allowed
user_name = "Harsha"

# 5. Variable names are case-sensitive:-
name = "Harsha"
Name = "Reddy"
# These are two different variables.

# 6. Variables should NOT use capital letters:-
UserName = "Harsha"  # Works but Not Recommended
TotalAmount = 100  # Works but Not Recommended
# Valid and Recommended
user_name = "Harsha"
total_amount = 100

# 7. Variables cannot use Python keywords:-
"""
    class
    def
    return
    for
    while
    import
    try
    except
    from
"""
# These are some of the reversed keywords which we should not use as variables.

my_boolean = True
# _my_value = 10  # Not Recommended

_variable = "Hello"

""" *********** Variable Types *********** """
# In oops concepts the variables will have two types 1. Class variables and 2. Instance variables.
# These variable concepts were explained in the oops concepts.
