"""
example_venv_pep_668.py
linux ubuntu

sudo apt update
python3 -m venv venv
source venv/bin/activate
pip3 install numpy
"""

import sys,os

if (os.name == 'posix'):
    try:
        sys.path.insert(0, "./venv/lib/python3.14/site-packages")
    except:
        os.system("python3 -m venv venv")
        os.system("source venv/bin/activate")
        os.system("pip3 install numpy")
        sys.path.insert(0, "./venv/lib/python3.14/site-packages")

import numpy

print("numpy version:", numpy.__version__)
print("load from:", numpy.__file__)

a = b = numpy.array([1, 2])
print("a + b =", a + b)
