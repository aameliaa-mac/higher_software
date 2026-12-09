names = []
marks = []

for index in range (0,5):
  name = str(input("What is your name? "))
  names.append(name)
  mark = int(input("What is your test mark (0-100)? "))
  marks.append(mark)

for index in range (0,5):
  print(names[index], "got", marks[index], "on the test.")
