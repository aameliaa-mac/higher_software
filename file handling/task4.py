names = ["John","Joan","Mark","Michael"]
birthmonth = ["September","April","July","January"]
ages = [23,35,23,8]

with open("names.txt","w") as wfile:
    for counter in range(0,len(names)):
        wfile.write(names[counter] + ", "+ str(birthmonth[counter]) + ", " + str(ages[counter])+"\n")

