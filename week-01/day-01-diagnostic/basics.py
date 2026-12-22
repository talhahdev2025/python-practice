# imports in python

# import math specific function
from math import sqrt, pi

# wild card import , it import all everything (not recommended)
from random import *

# by path resolution import
# from my_project.services.auth import login_user

# Relative import
# Uses leading dots to locate modules relative to the current file's directory (. for current folder, .. for parent folder). Useful for internal package refactoring, though it requires running the file as a module (python -m).python
# from .utils import format_date
# from ..models import User

# importing with an alias
import random as rand
from datetime import datetime as dt

import lms.teacher
import lms.student
from lms.student import zoo

print("hello World")
x = 49
print(sqrt(x))
# print(np.array([1, 2, 3, 4]))
print(randint(0, 100))

if __name__ == "__main__":
    print("this is main basics.py module running as main")


# dynamic import
# Dynamic imports load a module at runtime using a string variable instead of hardcoding a standard import statement at the top of your file.
import importlib

# __import__("slkdjf")

math_mod = importlib.import_module("math")
os = importlib.__import__("os")

print(os.__name__)
print(math_mod.__name__)
