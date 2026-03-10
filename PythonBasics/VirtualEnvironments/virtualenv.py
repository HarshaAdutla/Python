# When we install python it will create one python environment, and we can download packages and all.
# But if we use one environment for all projects we need to install a lot of packages and what if we are working on two projects using one package
# but need to two different versions. Thet's when the virtual environment comes in to the picture.

# How?
# Lets I am working on two projects doing the UI testing project 1 supports selenium version 1.22 but the project 2 supports selenium 2.1(Updated).
# Using Virtual environment we will create two different environments and will have independent packages with different versions.
# Consider like dev and stage, in dev we use python with docker, numpy and pandas like that. And in the stage we use python with selenium,
# playwright and numpy(updated).

# How to create virtual environments?
#   First we need to install the virtualenv package using pip (pip install virtualenv), and then we need to use this package to create a new
#   environment following the environment name(Like dev, stage).
#   virtualenv python_dev   -> This will create a new environment with no packages in it, so we can install required packages into it.

# We need to activate the environment after creating it then only we can install packages in the env.
# source <evn name>/bin/activate    -> This will activate the env, and we can see the env name at top/start of the command line.

# To come out of that env we need to deactivate the env. By entering this in the command 'source deactivate' we can deactivate the env.




