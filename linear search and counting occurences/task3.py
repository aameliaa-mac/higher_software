# 805Task3.py
# Standard Algorithms - Linear Search & Counting Occurrences

# Investigate and modify

def getTargetCharacter():
  target = input("Enter the character you are looking for: ")

  return target

def getCharacters():
  characters = ["Desperate Dan", "Numbskulls", "Dennis the Menace", "Minnie the Minx", "Walter", "Gnasher", "Billy Whizz", "Aaminah"]

  return characters

def findCharacterPosition(oneToFind):
  found = False
  foundPosition = -1
  for i in range(len(characters)):
    if target == characters[i]:
      found = True 
      foundPosition = i 
  return foundPosition 


#. *************MAIN*************

target = getTargetCharacter()
characters = getCharacters()
foundPosition = findCharacterPosition(target)

if foundPosition != -1:
  print("The character", target, "was found at position: ", foundPosition)
else:
    print("The character was not found in the array.")