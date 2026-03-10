my_list = [9, 1, 3, 2, 6, 4, 8, 5, 7]

# To sort the above list we can use methods. 1. sorted, 2. sort

# 1. sorted:-
print("**** Sorted ****")
# This sort() method only works on lists not in other data types.
# Sorted function will sort the list and returns a new sorted list. So we need to define a new variable to catch.
sorted_list = sorted(my_list)
print(sorted_list)

# 2. sort:-
print("**** Sort ****")
# sort method will sort the existing list and returns None so we don't have to catch this in new variable.
# If we define a new variable for the sort method it will give the None as output.
my_list.sort()
print(my_list)
sort_list = my_list.sort()
print(sort_list)  # None

# This sort and sorted both methods will sort the items in the ascending order if we want them in the descending order then we can apply reverse
# method so it will give us the descending order values.
my_list = [9, 1, 3, 2, 6, 4, 8, 5, 7]
sorted_list_2 = sorted(my_list, reverse=True)
print(sorted_list_2)
# Output is: [9, 8, 7, 6, 5, 4, 3, 2, 1]


# We can perform sort and sorted methods on list so far, what if we want to perform a sort on an absolute values in a list.
li = [-6, -5, -4, 1, 2, 3]
sorted_li = sorted(li)
print('Sorted List is\t', sorted_li)

# We can not put abs function on list, so we will pass a 'key' to the sorted function like below
sorted_li = sorted(li, key=abs)
print('Absolute Sorted List is\t', sorted_li)

print("**** Sorting In Class ****")


# Now I am trying to execute a method which is inside a class, but I want to execute it in employees name in sorted order.
class Employee:

    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def __repr__(self):
        return "({}, {}, ${})".format(self.name, self.age, self.salary)


e1 = Employee('Harsha', 38, 30000)
e2 = Employee('Aj', 28, 83000)
e3 = Employee('Bhai', 52, 23000)

# Before executing we need to pass the sorted name of employees.
employees = [e1, e2, e3]


def e_sort(emp):
    return emp.name


s_employee = sorted(employees, key=e_sort)
r_s_employee = sorted(employees, key=e_sort, reverse=True)
print(s_employee)
print(r_s_employee)

# Execution flow. Hence, python is a follows synchronous execution all the employees will be added to the list.
# Then function created but not called directly. Then goes to the s_employee line there we are sorting the name of the employee and passing the
# sorting function as key to the sorted function.

# It means it will apply sort on employee name and then executed the main function.
# So After sorting the names Aj is the first one which is e2, so e2 will be executed first then e3(Bhai), then e1 will be executed.

# If we want to sort on the age instead of age or salary then we need to change the e_sort function. Like below
"""
# For Age:-
def e_sort(emp):
    return emp.age

# For Salary:-
def e_sort(emp):
    return emp.salary
"""

# We can also pass other parameters like reverse to the sorted function like below,
""" s_employee = sorted(employees, key=e_sort, reverse=True) """

# Instead of creating a new function to do the sorting we can use the lambda function. Because lambda function will create an anonymous function.
# Like below
lambda_sorted = sorted(employees, key=lambda e: e.name)
print(f'Lambda sorted function is: {lambda_sorted}')

# We can do this using attribute as well but we need to import this attribute getter from operator package. Like below
from operator import attrgetter

sorted_using_attributes = sorted(employees, key=attrgetter('age'))  # This will sort the age.
print(f'Sorted Using Attributes: {sorted_using_attributes}')
