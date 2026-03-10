class Calc:
    number = 100

    def __init__(self, a, b):
        # This is a constructor which is created automatically.
        print("Now I am executed automatically.")
        self.firstNumber = a
        self.secondNumber = b

    def summation(self):
        # It will so the addition operation on the given two numbers.
        return self.firstNumber + self.secondNumber + self.number


obj = Calc(3, 4)
print(obj.summation())

obj1 = Calc(10, 23)
print(obj1.summation())

# What are difference between class method and instance method?
