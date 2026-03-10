courses_set = {"Science", "Math", "Physics", "Telugu"}
print(courses_set)

# When we run the script it will print the all values but might not be in the order, unlike tuples and list set doesn't follow order
# Sets by default removes the duplicate values.

courses_set2 = {"Science", "Math", "Physics", "Telugu", "Math"}
# I have added "Math" again which is a duplicate item, when I run the script it will remove the one "Math"
print(courses_set2)

# If we want to check for common items in the sets we can use the intersection method.
school_courses = {"Science", "Math", "Physics", "Telugu"}
college_courses = {"Math", "English", "Science"}

print(school_courses.intersection(college_courses))

# Difference:-
print("**** Difference ****")
# Difference method is opposite to the intersection method. This will give the difference values.
print(f"Difference values are: {school_courses.difference(college_courses)}")

# Two lists:-
school_courses_list = ["Science", "Math", "Physics", "Telugu"]
college_courses_list = ["Math", "English", "Science"]

common_values = set(school_courses_list).intersection(set(college_courses_list))
print(f"Common Values are: {common_values}")


# Union:-
print("**** Union ****")
# Union method combine all the values in the two sets.
print(f"Union of sets is: {school_courses.union(college_courses)}")
# Union method add all the values to one set and remove the duplicate values.

# Notes:-
print("**** Note ****")
# We can perform this intersection method in only sets, this method won't work applied on list.
# So to check common values in lists, firstly we need to convert them into sets and, then we can apply the intersection method.
# Why this intersection doesn't work on lists?
# Because list contains duplicate values and they are orders collection whereas sets not ordered collection and removes duplicates automatically.
