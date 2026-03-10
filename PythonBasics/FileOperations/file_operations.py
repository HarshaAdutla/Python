# File operations.


# Read and Write Methods.
# Here I am opening a file data.txt and reading all line using readlines method. This will store all lines in a list.
# In the defining I have mentioned a flag 'r' which means I am opening the file in read mode.
# After that I am writing the file so, I have kept the flag as 'w' which indicates the write mode.
# In write mode if the file is existing in the system then it will write in that file, if file with the mentioned name
# is not there then it will create new with the given name.
# Each line will be considered as an element in the list.
# At the time of my code execution data2.txt was not there in my machine, it created it while executing.


# After reading the lines I am reversing the list to write those to another file data2.txt
# If we observe I have open file in write mode inside the first method(read mode).
# When we open a like 'open as <f>:' then after the purpose we need to close that opened file like f.close().
file = open('../Data/data.txt')
content = file.readline()
print(f"The Content is: {content}")
file.close()

# Better way to open a file. Once we go out of the that indented space the file will automatically close no need to close it manually.
# Using 'with open(<file/filepath>, <'mode'>) as <alias name>:' this is the better approach to do the file operations.
with open('data.txt', 'r') as reader:
    content = reader.readlines()
    with open('data2.txt', 'w') as writer:
        for line in reversed(content):
            writer.write(line)

#  We can achieve the file operations in another way also but the above one is more optimized way and better practice.

file = open('data.txt')
content1 = file.readlines()
print(f"Content is: {content1}")
file.close()

# In this method after opening the file and performing required operations we need to close the file as shown above.
# This is not a good approach but better to know another way.

# We can do the same with images as well. Like if we have images instead of .txt files, we can read and write them too.
# But for images we use 'rb' and 'wb' to read and write hence it is images we are reading  and writing in binaries.


# If we want to perform read and write in that we can use flag as 'r+'(File must contain the system).
# If we want to write and read file then we can use the 'w+' flag.(Creates a new file or truncates/overwrite the old-
# - one).
# Print statement always print the new line at the end so to remove this we need to add 'end' to the print statement like below.
print("** ** **")
with open("data.txt", 'r') as f:
    for line in f:
        print(line, end='')

with open("data.txt", 'r') as f:
    f_content = f.read(8)  # This will print only the 8 characters.
    print(f_content, end='')

print("** ** **")
# We can read data by specific characters, like below
with open("data.txt", 'r') as f:
    size_to_read = 3
    print(f.read(size_to_read), end='*')  # Only prints the 3 characters and ends with a *
    # If I put another print it will print from that index, not from the beginning.
    print(f.read(size_to_read))  # Output is: Har*sha*

    # Now I want to print from the first character after doing some operations so will use seek() method.
    f.seek(0)  # This will take the pointer to the first character(0th index).
    # Now printing first 5 characters.

    print("** seek method **")
    print(f.read(5))  # Now the output is : Harsh (5-1 indexes)

# By using seek() method we can tweak into any position we want to.

""" ** Writing to File """
print("** ** Writing ** **")

# To do that we need to open the file in write mode. If we open a file in read mode and try to write will get an error.
# Error: io.UnsupportedOperation: not writable

# with open("data.txt", 'r') as file1:
#     file1.write("Nothing")  # Error
# Commenting for the below code to run.


