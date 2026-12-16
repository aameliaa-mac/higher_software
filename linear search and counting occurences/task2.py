teams = ["Man Utd", "Man City", "Spurs", "Liverpool", "Chelsea", "Arsenal", "Newcastle"]
goalsScored = [63, 89, 65, 79, 59, 69, 35 ]

occurrences = 0
#Loop through every team
for i in range(len(teams)):
  if goalsScored[i] < 60 and goalsScored[i] > 40:
    occurrences = occurrences + 1
    print (teams[i] +  " scored between 40 and 60 goals")

#once the loop has finished, print the total number of teams that has scored between 40 and 60 goals
print (str(occurrences) + " teams have scored between 40 and 60 goals")
