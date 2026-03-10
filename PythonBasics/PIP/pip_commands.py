# pip is a package installer for python. We use pip to install, uninstall and update the packages.


print("**** PIP List ****")
# pip list -> This will show all the existing packages in environment along with their versions.

print("**** PIP Install ****")
# pip install <package name>    -> This will install the package. If the package is already installed then it will print the info message.

print("**** PIP Uninstall ****")
# pip uninstall <package name>  -> This will uninstall the package from the environment.

print("**** PIP Update ****")
# pip update <package name> -> This will update the package to the latest version available.

print("**** PIP Freeze ****")
# pip freeze > requirements.txt    -> A new file with name requirements with '.txt' extension will be created in that directory.
# We can share that .txt file with team members so that they can also install all the required packages to run the code.

print("**** Install From File ****")
# To install the shared requirements.txt file packages we need to run the following command,
# pip install -r requirements.txt   -> This will install all the packages mentioned in the file with their versions.

print("**** PIP list --outdated")
# pip list --outdated   -> Give us all the outdated packages.

print("**** Bulk Update ****")
# pip freeze --local | grep -v '^\-e' | cut -d = -f 1 | xargs -n1 pip install -U
# The above command will update all the packages.