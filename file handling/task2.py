#-------------Main Program-----------------
import time
#open file
with open("1101. File Handling/1101 Task 2/newfile.txt","w") as writefile:
    writefile.write("Python is great fun")
    time.sleep(1)

with open("newfile.txt","w") as writefile:
    writefile.write("Amelia Macaulay")
    writefile.write("Blue")
    writefile.write("July")

