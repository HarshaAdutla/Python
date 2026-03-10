from Classes.classes import Calc


class Child(Calc):
    print("Child Class")

    def __init__(self, a, b):
        Calc.__init__(self, a, b)
        self.number1 = 11
        self.number2 = 13

    def my_fun(self):
        return self.summation()

obj = Child
print(obj.my_fun())


