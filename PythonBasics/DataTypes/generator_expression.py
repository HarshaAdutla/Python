# Generators are lot difference than list, dictionary and sets. but the generator expression is a lot similar to list comprehension.

# I want to yield 'n*n' for each 'n' in nums

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def gen_func(numbers):
    for num in numbers:
        yield num*num

my_gen = gen_func(nums)
# print(list(my_gen))

for i in my_gen:
    print(i)

print("**** Generator Expression ****")
# Now if I have to do this with a generator expression,
my_gen2 = (n*n for n in nums)

for i in my_gen2:
    print(i)





















