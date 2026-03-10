# We can send arguments to the functions. Like below

# Parameters: The names which we define in the function parenthesis are called parameters.
# Arguments: The values which we pass while calling the function to those parameters are called arguments.

def my_function(greet):
    return f'{greet}, Good Morning.'


print(my_function("Hi"))


# If we miss passing the argument while calling the function it will through positional argument error.
# We can pass multiple arguments like this, we just have to create parameters for them and use them in the code while calling we will pass the
# arguments to those parameters.

def my_function2(greet, name):
    return f'{greet}, {name} Good Morning.'


print(my_function2("Hi", "Harsha"))


# Output is: Hi, Harsha Good Morning.

# We can also define the default values to the parameters, so if we miss passing any arguments it will use that default values.

def my_function2(greet, name="Viswa"):
    return f'{greet}, {name} Good Morning.'


print(my_function2("Hi"))  # Here I am not passing the name argument. It will use the default value.
# Here there is one catch we need to pass the required positional arguments before the keyword arguments.
# In above name is a keyword argument and greet is required positional argument, so we need to define the keyword arguments after defining the
# positional arguments(like I did).
