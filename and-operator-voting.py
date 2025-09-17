age = int(input("Please give me your age "))
us_citizen = input("Are you a US Citizen..if so press y and enter for yes or n and enter for no ")

#the and operator...both conditions must be true to evaluate to true
#in some langauges the and operator is && but in Python we use the word and

if age >= 18 and us_citizen == "y":
    print("You can vote!")

else:
    print("You cannot vote")