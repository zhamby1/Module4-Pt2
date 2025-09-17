#in this example..to get a discount you must meet the age requirements and rating of the movie must be "G"
ticket_price = 10.00
DISCOUNT = 0.10

age = int(input("What is your age? "))
rating = input("Please give me the rating in capital letters of your movie (ie G,PG,PG-13,R) ")

#the or operator means that only ONE must be true for the statement to be true
#some other languages us || for or but Python uses the word or

if rating == "G" and (age >= 65 or age <= 12):
    print("You get a discount!")
    ticket_price = ticket_price - (ticket_price * DISCOUNT)
else:
    print("You do not get a discount")


print("Your ticket cost is", ticket_price)