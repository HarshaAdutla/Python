person = {"name": "Harsha", "Age": 28}

sentence = "My name is {} and I am {} years old.".format(person["name"], person["Age"])
print(sentence)

# And we can number the placeholders. This is useful when we have repeated placeholders.
sentence = "My name is {0} and I am {1} years old.".format(person["name"], person["Age"])
print(sentence)

sentence = "My name is {0} and I am {1} years old and my cousin also {1} years old..".format(person["name"], person["Age"])
print(sentence)
# In above, I have defined age only once but gave the number, so next where I am using it. I will use the number.


tag = "h1"
text = "This is a Normal Text"

element = "<{0}><{1}></{0}>".format(tag, text)
print("Element is: " + element)

# We can directly access the values from the placeholder itself. Like below
sentence = 'My name is {0[name]} and I am {1[Age]} years old'.format(person, person)
print(sentence)

# If we see in above we have passed the dictionary twice inside the format method. We can pass only one time by making the both values are from the
# same dictionary. So we need to replace the age index from 1 to 0. Means it will take two values from the same dictionary
new_sentence = 'My name is {0[name]} and I am {0[Age]} years old'.format(person)
print("New Sentence is: " + new_sentence)
# It works same in the list also.

# We can also pass the keyword arguments too.
sentence = "My name is {name} and I am {age} years old.".format(name='harshaVardhan', age='28')
print(sentence)