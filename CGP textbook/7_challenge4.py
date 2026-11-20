import string
import random

firstname = str(input("Please enter your first name: "))
lastname = str(input("Please enter your last name: "))


def myFunction(whatever):
    firstletter = (firstname[0])
    lastletters = lastname[-3:]
    username = firstletter + lastletters
    print("Your username is:", username)
    return username 

username = myFunction(firstname)


letters = random.choice