# We have multiple modules on this date and time, which are date, time and date time.
# We can import any of them and use them.

import datetime

import pytz

# In some cases we might have to give the date details and will arrange them in to the proper date format. Like below
d2 = datetime.date(2026, 2, 17)
print(d2)  # This will add '-' to the formate.
# In above, I have given year, month and date but not in the formate. Datetime module made the format.


td = datetime.date.today()
print(td)  # Prints the current date.
print(td.year)  # Print just the year
print(td.month)  # Print just the month
print(td.day)  # Print jut the day.

# We can also get the day of the week. We can do this in two different ways.
print(td.weekday())  # Output is: 6
print(td.isoweekday())  # Output is: 7
# Guide for above output:
# weekday: Monday is 0 and Sunday is 6
# isoweekday: Monday is 1 and Sunday is 7


print("**** Time Delta ****")
# Time deltas are simpley the difference between two different dates or times.
# Now let's create a time delta one week away to current date(which will be 7 days).
tdelta = datetime.timedelta(days=7)  # day=7 is the duration
# Now I have the tdelta which has the difference of 7 days. So now I can check the date after or before the current data, like below.
print(td - tdelta)  # Print's the 7 days before date. (Checking the date one week ago)
print((td - tdelta).weekday())  # Checking that difference date is a weekday.

# Checking the date of after 7 days. (Checking what the date will be one week from now)
print(td + tdelta)  # Print's the future date.
print((td + tdelta).isoweekday())  # Using isoweekday, so week index starts from 1 to 7.

# We can get the timedelta by adding or subtracting two dates.
# date2 =  date1 - tdelta   -> As above
# tdelta =  date1 - date2   -> Gives us the tdelta

# Counting how many days were there for my birthday.
bday = datetime.date(2026, 7, 5)
till_bday = bday - td
print(till_bday)
print(till_bday.days)  # Just the days count
print(till_bday.total_seconds())  # Gives us the count of seconds.

print("**** Time ****")
# We can work around minutes, hours and seconds.
# We can also work on time zones also.
t = datetime.time(10, 19, 54, 2898)  # Formate is: HH:MM:SS:MS (microseconds)
print(t.hour)

# With date, we can do operations on dates, months and years.
# And with time we can do operations on hours, minutes, seconds and microseconds.
# But using datetime we can do both operations.

dt = datetime.datetime(2026, 7, 5, 5, 5, 00, 100)
print(dt)
# We can grab date without the time and time without date.
print(f'Date is: {dt.date()}')
print(f'Time is: {dt.time()}')
print(f'Day is: {dt.day}')
print(f'Day count is: {dt.weekday()}')
print(f'Hours is: {dt.hour}')

# As we did above for the time delta we can do that to the date also, like below.

dt = datetime.datetime(2026, 7, 5, 5, 5, 00, 100)
tdelta = datetime.timedelta(days=7)
print(dt + tdelta)

# As above, we can change the hours also, like below
tdelta = datetime.timedelta(hours=12)
print(dt + tdelta)


dt_today = datetime.datetime.today()    # Prints the current date as per our timezone
dt_utc = datetime.datetime.now()    # Prints the current date but gives us the option to pass the timezone.
dt_utcnow = datetime.datetime.now(datetime.UTC)

print("** ** **")
print(dt_today)
print(dt_utc)
print(dt_utcnow)

# We can do this timezone operations using pytz package(we need to install it using pip)
print("** ** **")
dt_utc = datetime.datetime.now(tz=pytz.UTC)
dt_ind_now = dt_utc.astimezone(pytz.timezone('Asia/Kolkata'))
print(dt_ind_now)


# pytz holds all the timezones in it, so check all the timezones we can apply for loop on pytz, like below
print("** ** **")
# for tz in pytz.all_timezones:
#     print(tz)
# Commented above code just to clear the console output


# When we use datetime to print the date and time like we did at the first steps it will print the naive date and time. We can not use that in the
# aware timezones. So we have to convert that into aware time, like below.

d3 = datetime.datetime.now(tz=pytz.timezone('Asia/Kolkata'))

print(d3.strftime("%B %d, %Y")) # We can get the format codes from web(no need to memorize)
# Output is: February 19, 2026  -> This is a naive date and time.

# Now I want to convert this naive datetime to aware datetime, like below

dt_str = 'February 19, 2026'     # Converted into string format, I can do string operations if I want.

dt4 = datetime.datetime.strptime(dt_str, '%B %d, %Y')

print(dt4)

# strftime - Datetime to string
# strptime - String to datetime