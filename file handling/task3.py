items = []
names = []
marks = []
with open("1101. File Handling/1101 Task 3/pupils.txt") as readfile:
    line = readfile.readline().rstrip('\n')
    while line:
        items = line.split(",")
        names.append(items[0])
        marks.append(items[1])
        line = readfile.readline().rstrip('\n')

for index in range(len(names)):
    print(names[index], "-", marks[index])
