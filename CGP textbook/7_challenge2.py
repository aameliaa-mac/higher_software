import random

films = ["Project Hail Mary", "Challengers", "To All The Boys I've Loved Before", "The Lion King", "Se7en"]

for index in range (5):
    chosenfilm = random.choice(films[index])
    rating = input("What is your star rating of the film", chosenfilm, "out of 4? ")
