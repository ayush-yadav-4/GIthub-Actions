
import os
import sys

def hello(name):
    x = 10
    unused_variable = 100
    print("Hello "+name)
    if x==10:
        print("Welcome")

def calculate(a,b):
    result=a+b
    return result

hello("World")
calculate(5, 10)
