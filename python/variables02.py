#VARIABLES ARE CONTAINERS FOR STORING DATA VALUES

#Variable naming rules
#variable must start with(A-Z OR a-z)OR _(UNDERSCORE)
#Variables contain alphabets, numbers, undescore
#variables are case sensitive
#Cannot start with a number
#cannot use reserved keywords(if,for,while etc..)

#A variable is created the moment you first assign a value to it.
a=2
b= "Anitha"
print(a)
print(b)



a=2
a="Anitha"
a="Sunitha"
print(a)



#CASTING: CHANGING FROM ONE DATATYPE TO ANOTHER DATATYPE
a=str(2)
b=int(2)
c=float(2)
#You can get the data type of a variable with the type() function.
print(type(a))
print(type(b))
print(type(c))



#CASE-SENSITIVE
a=2
A="Anitha"
print(a)


#Variables do not need to be declared with any particular type, and can even change type after they have been set.
a = 5
a = "Anitha"
print(a)

#String variables can be declared either by using single or double quotes:
a='anitha'
a="anitha"


#GLOBAL VARIABLES
#Variables that are created outside of a function are known as global variables.
#Global variables can be used by everyone, both inside of functions and outside.
x= "anitha"
def myfunc():
    x="sunaina"
    print("my name is "+x)

myfunc()
print(x)
#GLOBAL KEYWORD
#Normally, when you create a variable inside a function, that variable is local, and can only be used inside that function.
#To create a global variable inside a function, you can use the global keyword.
# x="sunitha"
def myfunc():
    global x
    x="anitha"
print(x)
myfunc()
print(x)


# Write a program that asks for your name and 3 subject marks, then prints the total, the average and pass or fail (pass if the average is 35 or more).
name = "Anitha"
telugu = 40
hindi = 45
english = 50

total = telugu+hindi+english
avg = total/3
if avg>=35:
    print("pass")
else:
    print("fail")


#  now tale the marks and name from input   
name = str(input("name: ")) 
telugu = int(input("telugu: "))
hindi = int(input("hindi: "))
english = int(input("english: "))
total = telugu+hindi+english
avg = total/3
if avg>=35:
    print("pass")
else:
    print("fail")