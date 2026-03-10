# Dictionaries holds data in key value pairs.
# Dictionaries are enclosed with the flower brackets {}.

student = {"name": "Harsha", "Age": 28, "courses": ['Math', 'Physics']}
print(student["name"])  # Prints value of name
print(student["courses"])

# Key can be an integer also.
student_1 = {1: "Harsha", "Age": 28, 2: ["Math", "Physics"]}
print(student_1[1])


# If we try to access the key that doesn't exist in the dictionary we will get the key error.
# print(student["phone"]) # This key is not exist in the student dictionary. So this will through a key error.

# We can use the get method to extract the data from the dictionary.
print(student.get("courses"))
# If we use get method on a key which doesn't exist it won't through an error it will print the None in the output.
print(student.get("phone"))
# Output is: None

# We can send a default value to get method, if it is not found instead of None this will print the default value.
print(student.get("phone", "Not Found"))
# Output is: Not Found



# Adding Values to Dictionary:-
print("**** Add Values To Dictionary ****")
person = {} # Created an empty dictionary.
person["name"] = "James Bond"
person["Age"] = "Immortal"
person["Phone"] = "007"

# Now printing the dictionary
print(person)
person["name"] = "Bat Man"
print(person)


# Updating Value:-
print("**** Updating Values Using UPDATE Method ****")
person.update({"name": "Iron Man", "Age": "Dead", "Phone": 87})
print(person)


# Delete value from the dictionary
del person["Phone"]
print(person)
# Output is: {'name': 'Iron Man', 'Age': 'Dead'}

# We can delete value using pop method also.
popped_name = person.pop("name")
print(person)
# Output is: {'Age': 'Dead'}
# pop method will also return the deleted value so we can capture it in a variable.
print(popped_name)
# Output is: Iron Man


# We can loop through the dictionary.
# If we want to know how many keys were there in the dictionary we can use the length function.
# length function will calculate the keys not the values.
person = {'name': 'Iron Man', 'Age': 'Dead', 'Phone': 87}
print(len(person))

# If we want to see all the keys then we can use the keys method.
print(person.keys())
# Output is: dict_keys(['name', 'Age', 'Phone'])

# For values:-
print(person.values())
# Output is: dict_values(['Iron Man', 'Dead', 87])

# And if we want both keys and values we use items method.
print(person.items())
# Output is: dict_items([('name', 'Iron Man'), ('Age', 'Dead'), ('Phone', 87)])


# If we loop through the dictionary we will get only keys, we need to use the items method to get all the keys and values. Like below
for key, value in person.items():
    print(key, value)
# Output is:
"""
name Iron Man
Age Dead
Phone 87
"""











