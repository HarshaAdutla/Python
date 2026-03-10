# Variables have different scopes. We can say it as 'LEGB'.
# This means Local, Enclosing, Global and Built-in.

# And this is the order of the variables checking, Python check a variable in the local scope firest and then in the enclosing scope then in the
# global scope and at the last it will check in the bult in scope.
print("**** Local & Global Scope ****")
x = 'global x'


def my_test():
    y = 'Local Y'
    print(y)
    print(x)  # x has a global scope.


my_test()
# This will print the string Local Y because the Y is inside the function. It has a local scope. If i try to print the y outside the function it
# will through a name error.

# print(y)    # NameError: name 'y' is not defined
print(x)  # This will work because the x is in the global scope.


# If we want to work with the global scope variable we just have to mention it in the function. Like below.
def my_test2():
    global x
    x = "Local X"
    print(x)


my_test2()
print(x)  # This will also print the string "Local X" because we changed it in the function.


# We really don't need to have a global variable with the same name to work with global method. When we use the global x it will work with that
# variable if variable is not there in the global scope it will make that variable scope to global scope.

# We should not use the global statement (global x) often. Local scope is preferred in the coding.

# When we assign variables through the parameters those parameters scope is local to that function only.

def my_func(z):
    print(z)


my_func("Local Z")
# This z scope is local to that function only.


print("**** Built-in ****")
# If we want to see the built-ins we need to import the builtins package.

import builtins

print(dir(builtins))  # It will print all the builtin methods.

print("**** Enclosing Scope ****")


# We use Enclosing scope in the nested functions. Like we have function inside another function.

def outer():
    x = "Outer X"

    def inner():
        x = "Inner X"
        print(x)

    inner()
    print(x)


outer()

# If I comment the inner x variable then it will print the Outer x twice, that's how enclosing works.
print("** Inner X Commented ****")


def outer():
    x = "Outer X"

    def inner():
        # x = "Inner X"
        print(x)

    inner()
    print(x)


outer()


def outer():
    # x = "Outer X"

    def inner():
        x = "Inner X"
        print(x)

    inner()
    print(x)


outer()
# This will through a Name Error. Because x don't have the outer scope.

# Explanation:-

# The outer function(Parent) can have the access to the inner function(Child) variables. But inner function(Child) don't have the access to the
# outer function(Parent).

# When I commented the inner x it looked for the local scope variable, and then it looked for the x variable in the enclosed function.

# In above, we saw how to affect the local variable with global statement, can we do that in the enclosed scope?
#   Yes, we can, but we don't use the global statement here because it will make the variable global so we use 'nonlocal' statement so it will make that
#   the outer scope variable accessible to the inner functions.

print("**** Nonlocal ****")
def outer():
    x = "Outer X"

    def inner():
        nonlocal x
        # x = "Inner X"
        print(x)

    inner()
    print(x)


outer()











