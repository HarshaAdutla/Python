# There are three different methods in the python.
# 1. Instance method.
# 2. Static Method.
# 3. Class Method.

""" 1. Instance Method:-"""
"""
A normal method inside a class which takes self as first parameter. Can be called on an object(not the class).
We can create multiple objects to one class and call that method multiple times with object.
Ex:-
"""


class Car:
    def __init__(self, color):
        self.color = color

    def drive(self):
        print(f'My {self.color} car is driving.')


# Creating two instances for one class
car1 = Car("Red")
car2 = Car("Blue")

car1.drive()
car2.drive()

""" 2. Static Method:- """
"""
A Normal method inside a class which acts as regular function, no self required. We can call these static methods without creating an object to the
class.
Ex:-
"""


class MathTest:
    def add(a, b):
        return a + b


# Calls without creating an object to the class.
print(MathTest.add(5, 3))

# or we can call without an object also
math = MathTest
print(math.add(4, 2))

""""""




