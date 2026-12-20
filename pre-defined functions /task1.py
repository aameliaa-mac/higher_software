#GET password FROM USER
#SET total TO 0

#FOR each character IN password THEN
#   SET total TO total + ASCII(character)

#SET digit TO total MOD 11

#SET updated_password TO password + digit
#SEND updated_password TO DISPLAY


password = str(input("Enter password: "))
total = 0
letter = 0
digit = 0

for index in range (0, len(password)):
    letter = ord(password[index])
    total = total + letter
    
digit = total % 11

updated_password = password + str(digit)
print(updated_password)
