"""
Q1:- Find the second-largest number in the list?
"""
print("Answer:-")
arr = [10, 23, 3, 85, 45, 99]
largest_num = float('-inf')
second_largest_num = float('-inf')
for num in arr:
    if num > largest_num:
        second_largest_num = largest_num
        largest_num = num
    elif num > second_largest_num and num != largest_num:
        second_largest_num = num
print(f'Largest Number is: {largest_num}')
print(f'Largest Number is: {second_largest_num}')

"""
Q2:- Write a code to verify a palindrome?
"""
my_str = 'madam'  # 12321
reversed_str = ''.join(reversed(my_str))
# print(my_str)
# print(reversed_str)
if my_str == reversed_str:
    print('Given string is a Palindrome')
else:
    print("Given string is not a Palindrome")

"""
Q3:- my_list = [2, 3, 5, 4] and target = 6, sum of any two numbers should give the target number then print those numbers index's.
"""
my_list = [2, 3, 5, 4]
target = 6
for i in range(len(my_list)):
    for j in range(i + 1, len(my_list)):
        if my_list[i] + my_list[j] == target:
            print(f"Index's are: {i, j}")
            break
        else:
            continue

"""
Q4:- Write a lambda function?
"""

x = 4
square = lambda x: x ** 2
print(f'Square of x is: {square(x)}')

"""
Q5:- Can we pass duplicate keys to the dictionaries? If we pass then what will happen?
"""

# We can pass the duplicate keys but the older one will be overridden, so last value with that key will only exist.
my_dict = {"a": 3, "b": 9, "c": 90, "a": 22}
print(f'My dictionary is: {my_dict}')
# Output is: My dictionary is: {'a': 22, 'b': 9, 'c': 90}

"""
Q6:- Write a code to print the same given text but with the numbers in reverse?
"""

import re

text = "Our GDP in 2026 has decrease from 6.4% to 5.6%"


def reverse_numbers(match):
    number = match.group()

    # Separate numeric part and non-numeric part (like %)
    numeric_part = re.match(r"[0-9.]+", number).group()
    non_numeric_part = number[len(numeric_part):]

    reversed_number = numeric_part[::-1]

    return reversed_number + non_numeric_part


result = re.sub(r"\d+\.?\d*%?", reverse_numbers, text)

print(result)




