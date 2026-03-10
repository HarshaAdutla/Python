# To do any time and date operations we need to import the datetime package.
# When we add ' : ' inside the brackets means we are doing some operation.( '{:}')
import datetime

my_date = datetime.datetime(1997, 7, 5, 5, 10, 45)
print(my_date)
# Output is: 1997-07-05 05:10:45

# If we want to print the date like this July 5, 1997.
# We need to apply some formula.
sentence = '{:%B, %d, %Y}'.format(my_date)
print(sentence)
# Output is: July, 05, 1997

# Here %B will print the Full name of the month.
# And %d prints the data
# And %Y prints the full year.

# For the above, mentioned date I am framing one sentence to replicate the both date time and string operations.
# Example Sentence:- July 05, 1997, fell on a Saturday and was the 186 day of the year.
# sentence1 = '{:%B %d, %Y} fell on a {:%A} and was the {:%j} day of the year.'.format(my_date) # Need to add the tuple index.
sentence1 = '{0:%B %d, %Y} fell on a {0:%A} and was the {0:%j} day of the year.'.format(my_date)
print(sentence1)

# Above when we pass my_date to the formate method it means we are passing only one argument but, we defined 3 values %B, %d and %Y so it will
# through an error. So we need to pass the 0 as the index which means it will take arguments from the 0th index(from the single tuple) item.
# That's why I have commented that statement.
