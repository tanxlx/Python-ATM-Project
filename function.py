#there are three type of function
# 1. built_in
# int(),float,eval,input,min,max,abs,type,len,round,range()
# 2.module - math,random, string


from math import *
print(cos(3.14))
print(sin(3.14))
print(pow(3,2))
print(pi)


#user defined function (greet  is a function)

def greet():
    print("ASSALAMUAKIKUM")
greet()
greet()
greet()
greet()
greet()

#if you want to pass parameter so in function call pass the type of parameter

def  greet( name,collage_name):
    print("My name is ",name)
    print( "I study in ",collage_name)
greet('Tanveer bano qureshi','takshshila institude of technology collage')

# returning from the function
#def(define)


def greeting(name):
    for name in name:
        print(" Hello ",name)
name = ["tanveer", "bano","qureshi"]
greeting(name)

def greet(name):
    for name in name:
        print(" Asslamualikum ",name)
name = ["tanveer", "bano","qureshi"]
greet(name)