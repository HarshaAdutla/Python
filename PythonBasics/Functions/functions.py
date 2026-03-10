# Functions are nothing but a set of instructions placed inside a block.
# We define function with 'def' keyword following the function name. Function name should be in the lower case and can contain the underscores and
# should end with parenthesis.
# To call any function we need to pass the function name with parenthesis then the code inside the function will be executed.

def my_function():
    pass


# Here i am not writing any code inside it. So we can not let that function empty, if we want to make it empty we should enter the pass keyword in it.
# It means that we are defining the function for now but we will add some code later. It won't through an error. Empty function will through an error.

def my_function2():
    print("My Function2")


my_function2()

# The best use of functions is that we don't have to repeat the code again and again. We can simply call the function.
# Let's say we have a code repeated in multiple places and now we need to do some changes in it, we need to make the changes in multiple places,
# but if we use the functions instead of repeated code, we will make the change in one place that's it.

# This is called keeping the code DRY(don't repeat yourself).


# RETURN Statement
print("**** Return Statement ****")


# when we run any function it will run the code inside it and will print any print statements, but if we want something from the function,
# like do some operation and execute the code and send back the result of thet operation so that we can use it somewhere in other places,
# in that cases we use return.
# Return  will send the output of the function, we need to capture it or we can print it.


def return_keyword():
    return "Hello Guys"


print(return_keyword())  # Printing the output
message = return_keyword()  # Catching the output
print(message)


# We can pass multiple values using the return statement.

def dummy_function():
    msg = "Hi"
    greet = "Good Morning"
    return msg, greet


message, greeting = dummy_function()
print(message)
print(greeting)
