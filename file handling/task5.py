names = []
times = []

with open("runners.txt") as readfile:
    line = readfile.readline().strip()

    while line:
        items = line.split(",")
        names.append(items[0])
        times.append(float(items[1]))
        line = readfile.readline().strip()

fastestTime = times[0]
fastestRunner = names[0]

for index in range(1, len(times)):
    if times[index] < fastestTime:
        fastestTime = times[index]
        fastestRunner = names[index]

print("The fastest runner is", fastestRunner)
print("Their time was", fastestTime, "seconds")
