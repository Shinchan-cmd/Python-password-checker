import pwinput #Module for hiding the characters of password entered by the user
a = pwinput.pwinput ("Create your strong password:", mask = "*")

b = input ("Enter password: ")

if a == b:

    print ("Welcome to my system")

else:
    print ("password is incorrect Try again")

