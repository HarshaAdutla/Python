# Decorator - Is a function which extends or modifies another function's behaviour without changing its code.
# Decorator is nothing but sending one function as an input to another function.
# Decorator is always a receiver and the original function is the sender.


# Decorator Function
def my_dec(my_func):
    def wrapper():
        print("Inside the Decorator")
        my_func()

    return wrapper


# Original Function
@my_dec
def my_function():
    print("Original Function")


my_function()


# Decorators act like fixtures in pytest.
# We define a function with a decorator(@<decorator function name>).
# Inside the decorator we need to define one more function to write the code(wrapper function). And then we will return the original function
# inside the wrapper then we need to call the wrapper function inside the decorator(check above example).







