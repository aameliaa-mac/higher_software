from dataclasses import dataclass

@dataclass
class person():
  height : float = 0.0
  weight : float = 0.0
  bmi : float = 0.0

BMIdetails = [person() for index in range(5)] 

BMIdetails[0].height = float(input("Height: "))
BMIdetails[0].weight = float(input("Weight: "))
BMIdetails[0].bmi = BMIdetails[0].weight / (BMIdetails[0].height ** 2)
print(BMIdetails[0])

BMIdetails[1].height = float(input("Height: "))
BMIdetails[1].weight = float(input("Weight: "))
BMIdetails[1].bmi = BMIdetails[1].weight / (BMIdetails[1].height ** 2)
print(BMIdetails[1])

BMIdetails[2].height = float(input("Height: "))
BMIdetails[2].weight = float(input("Weight: "))
BMIdetails[2].bmi = BMIdetails[2].weight / (BMIdetails[2].height ** 2)
print(BMIdetails[2])

BMIdetails[3].height = float(input("Height: "))
BMIdetails[3].weight = float(input("Weight: "))
BMIdetails[3].bmi = BMIdetails[3].weight / (BMIdetails[3].height ** 2)
print(BMIdetails[3])

BMIdetails[4].height = float(input("Height: "))
BMIdetails[4].weight = float(input("Weight: "))
BMIdetails[4].bmi = BMIdetails[4].weight / (BMIdetails[4].height ** 2)
print(BMIdetails[4])
