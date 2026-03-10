
# Exception Handling:

# We know when we got any errors, those will be printed in the console in red color. We can change that by raising an
# exception saying if the condition/code is failed, we tell it to raise an exception, like below.

"""
numberOfItems = 0

if numberOfItems != 2:
    raise Exception("Items Count Not Matched.")       # We can write what ever the message should be

"""
#  Output: Items Count Not Matched. as error message.
# We can use the assertion or raise to raise an exception.


""" ************************"""
# Try Catch Mechanism:

# When we got any errors test execution will be failed, but if we know something is going to break in the code then we
# can keep that code in the try block, and when error occurs,
# Let's say we have some doubt in the code whether there might be an error, then that time this try catch will come in
# picture bcz if something goes wrong, and it got caught in the try block it won't fail the execution it will pass the
# interpreter to the catch block where we can write the error documentation and details.


# We have another method which is 'Finally' we can use this only if we used try - catch methods.
# The 'Finally' method executes at the ending of the execution.

try:
    with open('fileName.txt', 'r') as file:
        content = file.readlines()
        print(f'Content is {content}')
except Exception as e:
    print(e)
finally:
    print("Finally method executed irrespective of the try and except block output.")

# In above example I have written a try block, in that i have mentioned a file which doesn't present in the system, so
# it will through an error, but we have written the except method so it will move to the except block and in the except
# block i am capturing the error message and printing it in the console.
# If anything failed in the try block then only except block will be executed.



# And at the last i have written the Finally method this will execute irrespective of the output of above code.
# This will execute at the end of the code.

