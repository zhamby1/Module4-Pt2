#lets create a program were we take numerical grades and transform them into letter grades
#here are the ranges
#A = > 90
#B = 80-89
#C = 70-79
#D = 60-69
#F = < 60

#lets create an empty string called letter grade.  To create an empty string we just say variable = ""
letter_grade = ""
number_grade = int(input("Please give me your overall score "))

if number_grade >= 90:
    letter_grade = "A"

#the cool thing about elif statements is that we can often eliminate ranges
#short circuit evaluation....once one thing is true..it skips anything after that statement

elif number_grade >= 80:
    letter_grade = "B"

elif number_grade >= 70:
    letter_grade = "C"

elif number_grade >= 60:
    letter_grade = "D"

else:
    letter_grade = "F"

print("Your letter grade is", letter_grade)