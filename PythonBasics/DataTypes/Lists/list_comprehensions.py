nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

my_list = []
for n in nums:
    my_list.append(n)
print(my_list)

# Comprehending the above entire for loop
my_list1 = [n for n in nums]
print(f'List 1: {my_list1}')

# Square of each number in the list. Comprehensive list will be,
my_list2 = [n * n for n in nums]
print(f'List 2: {my_list2}')

# Doing the same above operation using map and lambda functions.
my_list3 = list(map(lambda n: n * n, nums))
print(f'List 3: {my_list3}')

# I want 'n' for each 'n' in nums if 'n' is even.
my_list4 = []
for n in nums:
    if n % 2 == 0:
        my_list4.append(n)
print(f'List 4: {my_list4}')

# Comprehensive method for above problem.
my_list5 = [n for n in nums if n % 2 == 0]
print(f'List 5: {my_list5}')

# Like map, we have filter which works pretty much similarly to the map.
my_list6 = list(filter(lambda n: n % 2 == 0, nums))
print(f'List 6: {my_list6}')

# I want a (letter, num) pair for each letter in 'abcd' and each number in '0123'

my_list7 = []
letters = "abcd"
for letter in letters:
    for n in range(4):
        my_list7.append((letter, n))
print(f'List 7: {my_list7}')

# We can do the above expression in list comprehension also like below,
my_list8 = [(letter, number) for letter in letters for number in range(4)]
print(f'List 8: {my_list8}')


























