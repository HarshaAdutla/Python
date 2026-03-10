# When we import modules all the print statements will be executed directly. Like below
import random

import my_module

courses = ["Math", "history", "Arts", "Physics"]
# Importing Methods:-
print("**** Method 1 ****")
# We can directly import the module like above it will give access to all the functions and variables and all that exist in that module.

print("**** Method 2 ****")
# We can import specifically some function or variable etc.,. Like Below
from my_module import find_index, test_str

print(test_str)
print(find_index(courses, "Physics"))

# And we can assign the alias names to the importing's and then use those alias names instead of those long names. Like below
from my_module import find_index as fi

print(fi(courses, "Chemistry"))

# If we want to import everything from the module we can use the astrict symbol. It will import everything from the module. Like below
from my_module import *

print(test_str)
# Importing using astrict symbol will make it complicate to track down the functions and all. So it's better to use the names.


# When we import a module how does python knows where to look for it?
#   It will check in some list of locations, to check what are all those locations we can import the sys module and check that.
import sys

print(sys.path)
# This will give us the list of locations where our python looks for the modules.
# This list will have directories in the following order.
# Current file directory, then parent directory and then in the project directory and then in the python standard directory and in some other python
# installed directories.

print("**** Appending a directory to sys path ****")
# If we want to import any module from any other directory we need to add that path to the sys.path so that the directory will be added to the
# sys.path list and python will look in that directory for the modules. Like I a module in the desktop, and I am importing it then I need to add it
# to the sys.path list like below.
import sys

sys.path.append("/Users/harsha/Desktop/My-Modules")
# Let's say My-Modules is a directory in the desktop and is now added to the list.
# But this not the best approach, we can do this by adding that path in the python environment variables. Adding path in the environment variables
# is a good and better approach.

# After looking at the directories sys.path will look at the standard libraries.
# Like we use randon method to get a random items from the list or etc., right. Random, range, math etc., are standard libraries.

course = random.choice(courses)
print(course)  # It will pick any one item from the list and print's it.

# To perform some mathematical operations we import math module.

# Modules:
# 1. Random
# 2. Range
# 3. Math
# 4. Datetime
# 5. Calendar
# Datetime and date time are two different modules with different purposes.

# Datetime
import datetime

today = datetime.date.today()
print(today)

# Calender
import calendar

print(calendar.isleap(2022))

print("**** OS Module ****")
import os

# This will give us the access to the underlying operating system.
# If we want to see what directory we are currently in we use os module.
print(os.getcwd())  # This will print the current script location.
