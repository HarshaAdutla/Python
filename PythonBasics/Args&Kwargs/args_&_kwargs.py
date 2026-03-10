def my_func(name, greeting='Hello'):
    return '{}, {}.'.format(greeting, name), 'I Don\'t Know'


print(my_func('Harsha', 'Namaste'))


def student_info(*args, **kwargs):
    print(args)
    print(kwargs)


student_info('Math', 'Physics', name='Harsha', Age=28)

# *args - Positional Arguments, **kwargs - Keyword Arguments.
# I have passed multiple data while calling the function. All the values passed directly are considered as positional arguments(*args). and all the
# values passed along the keywords will be considered as a keyword arguments(**kwargs).
# This will print the *args in a tuple and **kwargs in a dictionary.

# Basically when we pass arguments we will define the parameters but if we want to pass lot of data we better to use *args and **kwargs.

# And we can pass the *args and **kwargs in the list and dictionary form as well. Like Below

print("**** Args & Kwargs ****")


def my_student(*args, **kwargs):
    print(args)
    print(kwargs)


courses = ['Maths', 'Art']
details = {'name': 'Harsha', 'Age': 28, 'Country': 'India'}
# my_student(courses, details)    # If we pass like this list and dictionary both are considered as args, So we need to unpack them by keeping
# * and ** in front of them.
my_student(*courses, **details)

'''
In Above function i have written print inside the function, because if we use return it will pass both courses and details(List and Dictionary) as 
a list. Like this - (('Maths', 'Art'), {'name': 'Harsha', 'Age': 28, 'Country': 'India'})

That's why I have used print so we can print them separately.


'''

"***** Exercise ******"

print("******* Exercise ********")

month_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]  # indicates the days in a month. 0 at first is for indexing purpose.


def is_leap(year):
    """ Return True for leap year and False for non-leap years."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def days_in_month(year, month):
    """This function will return how many days were there in that month in that year."""
    if not 1 <= month <= 12:
        return "Invalid Month"

    if month == 2 and is_leap(year):
        return 29
    return month_days[month]


year = int(input("Enter Year: \n"))
month = int(input("Enter Month: \n"))

print(days_in_month(year, month))
