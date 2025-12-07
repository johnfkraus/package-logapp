# idgenerator package build notes


wheel - a packaged, binary version of your code that is ready for publication.
- contains everything the python package manager needs to install the package; metadata, 

To build the wheel:

pip install wheel

bdist_wheel = binary distribution wheel

sdist - creates a source file

python setup.py bdist_wheel sdist

Creates build and dist directories

app folder and subfolders must contain __init__.py so that the setup tool recognizes this as a package.

Under app/idgenerator in the __init__.py file we import
the different functions so that when we use the package we 
don't have to write "from idgenerator.src.idgenerator import generate_password".

You can create a setup.cfg file instead of setup.py.

To install locally:

pip install .

