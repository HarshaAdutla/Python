# OS Module allows us to interact with the underlying operating system.
# First we need to import the OS module.

# In this script I have commented some of the code because I have used the names and files in different methods so it is creating the errors. To
# eliminate the confusion I have commented some of the working code.
# We can uncomment those again to check those methods.

import os

print(dir(os))  # Prints all the attributes and methods which we can access to using this module.

# Print current location.
print(os.getcwd())

# Navigating to Desktop
os.chdir("/Users/harsha/Desktop")
print(os.getcwd())  # Changed to this location "/Users/harsha/Desktop"

# Get the list of directories and files on desktop.
print(os.listdir())

# Create a new directory.
# 1. Create a new directory.
# os.mkdir("My_Folder_1")   # New folder created
print(os.listdir())

# 2. Create a new directory with subdirectories in it. We use makedirs() method.
# os.makedirs('My_New_Folder/Sub_Folder')
print(os.listdir())
# If a folder with the name is already exist then it will through an error.

# Deleting those created folders.
# os.rmdir('My_Folder_1') # Deletes only the main folders. Not the sub folders.
# The rmdir will remove the direct folders but not the sub folders. To delete main and sub folder swe should use the removedirs, like below
# os.removedirs('My_New_Folder/Sub_Folder')
# os.removedirs('My_Folder_1')
print(os.listdir())


# Rename:
# We can rename the files using os module, like below,
os.chdir('/Users/harsha/Desktop')
# os.rename('myfile.txt', 'New_File.txt') # File name changed.

# We can get the file details like last edit time and file data(but the data is not the readable format).
print(f'File data is: {os.stat("/Users/harsha/Desktop/PythonPractice/New_File.txt")}')

# We can print the modification time using the os module. But this will print the time stamp, and we need to convert this to understandable time Like
# below.
print(f'Last modified time is: {os.stat("/Users/harsha/Desktop/PythonPractice/New_File.txt").st_mtime}')
# The time is not readable for us so we need to import the date time and apply it like below.
from datetime import datetime
mod_time = os.stat("/Users/harsha/Desktop/PythonPractice/New_File.txt").st_mtime
print(datetime.fromtimestamp(mod_time))
# Output is: 2026-01-13 10:46:54.244597





# If we want to see the directory tree we can use the walk method, like below
# os.walk is a generator that yields a couple of three values as it's walking the directory tree. So for each directory it sees it yields the
# directory path and the directories with in that path and the files withing that path. Like below
# I am working on the desktop. And this will return the three values so
for dirpath, dirnames, filenames in os.walk("/Users/harsha/Desktop"):
    print('Current Path:', dirpath)
    print('Directories:', dirnames)
    print('Files:', filenames)
    print()



# We might have defined multiple environment variables if we want to get the any env variable we can do that with the os module by using the env
# variable name, like below.

print(f'ENV Name: {os.environ.get("HOME")}')

# Now i want to create a new file in the above home path using os module.
print(os.environ.get("HOME") + 'test.txt') # This won't add a slash after the directory name(Like in output)
# output is: /Users/harshatest.txt

# To avoid this issues we use os module, like below
# This os.join method will take two arguments path and the new file.
file_path = os.path.join(os.environ.get("HOME"), 'test.txt')
print(file_path)
# Output is: /Users/harsha/test.txt




# + os.getcwd()                                            => get current working directory
# + os.chdir(<path>)                                    => change directory
# + os.listdir()	                                            => list directory
# + os.mkdir(<dirname>)                           => create a directory
# + os.makedirs(<dirname>)                    => make directories recursively
# + os.rmdir(<dirname>)	                   => remove directory
# + os.removedirs(<dirname>)                => remove directory recursively
# + os.rename(<from>, <to>)                   => rename file
# + os.stat(<filename>)                            => print all info of a file
# + os.walk(<path>)	                          => traverse directory recursively
# + os.environ		                                 => get environment variables
# + os.path.join(<path>, <file>)              => join path without worrying about /
# + os.path.basename(<filename>)     => get basename
# + os.path.dirname(<filename>)         => get dirname
# + os.path.exists(<path-to-file>)         => check if the path exists or not
# + os.path.splitext(<path-to-file>)      => split path and file extension
# + dir(os)			                               => check what methods exists







