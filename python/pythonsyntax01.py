import sys
print(sys.version)

#python indentation--Indentation refers to the spaces at the beginning of a code line.
#Python uses indentation to indicate a block of code.
if 6>7:
    print("6 is greater than 7")
else:
    print("7 is greater than 6")

#The number of spaces is up to you as a programmer, the most common use is four, but it has to be at least one.

if 6>7:
    print("6 is greater than 7")
else:
          print("7 is greater than 6")


#You have to use the same number of spaces in the same block of code, otherwise Python will give you an error:

# if 6>7:
#  print("6 is greater than 7")
#       print("7 is greater than 6")

#print without a new line
print("hello",end=", ")
print("we are in the same line.")#hi thi is a comment

""" this is a multiline string, we can write comment in this way also. """