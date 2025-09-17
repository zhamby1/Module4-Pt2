#check to see if employee does not belong to department 1 or 2
department = int(input("Please enter what department number you belong to "))

#not - can only be used once in a statement
#reverses the evalation of something (i.e. true becomes false..false becomes true)
#we use the keyword not in python

if not(department == 1 or department == 2):
    print("Employee does not belong to department 1 or 2")
else:
    print("Employee DOES belong to department 1 or 2")