# We have seen both if and else conditions, when if condition is not satisfied then the else block will execute but if I want to check for multiple
# conditions then what?
# So for those cases we use elif condition, it is nothing but using if condition in the else block.

language = "Python"

if language == "Java":
    print("Language is Java.")
elif language == "JavaScript":
    print("Language is JavaScript.")
elif language == "Python":
    print("Language is Python.")
else:
    print("Language is not Matched.")

# First it will check the first if condition, and it didn't satisfied so it went and  check with second if condition but not satisfied then checks
# with the third if condition, and it is satisfied so it will execute the third code block.

# Note:-
print("Note:-")
# We need to make sure that all the if and else blocks are properly indented. If not then we will get indent error.
