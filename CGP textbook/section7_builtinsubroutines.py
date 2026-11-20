# CGP section 7 - built in sub routines 

# len, random, round
import random  # random is a module

def myFunction(whatever):
    for index in range (len(whatever)):
        if len(whatever[index]) > 5:
            return whatever[index] # return takes you out of the loop
    return "hello"

names = ["Amelia", "Aaminah", "Masha"]
# pupilselected = random.choice(names)
pupilselected = myFunction(names)
print(pupilselected)


