

names = ['Bruce', 'Tony', 'Clark', 'Logan', 'Peter', 'Wade']
heros = ['Batman', 'Iron Man', 'Super Man', 'Wolverine', 'Spider Man', 'Deadpool']

# What is zip? what does this zip function do?
#   The zip function will add one to one and create a list of tuples(Like index 1 in list1 to index1 in list2).
my_dict1 = {}
for name, hero in zip(names, heros):
        my_dict1[name] = hero

print(f'Dict 1: {my_dict1}')

# We can apply the comprehension on the above logic like below,

my_dict2 = {name: hero for name, hero in zip(names, heros)}
print(f'Dict 2: {my_dict2}')

# We can add restrictions in the logic like below,
# If name is equal to peter then we don't want it.
my_dict3 = {name: hero for name, hero in zip(names, heros) if name!= 'Peter'}
print(f'Dict 3: {my_dict3}')
# Now the output don't have peter and spider-man key values.
