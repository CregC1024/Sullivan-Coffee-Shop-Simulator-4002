# Sullivan Coffee Shop Simulator 4002
# Copyright 2025 (c) Universsal Source Code LLC

# Import items from the random module to generate weather from import seed from random import randint

# Current day number
day = 1

# starting cash on hand
cash = 100.00

# Coffee on hand (cups)
coffee = 100

# sales list of Dictionaries
# sales =[
#{
#"Day": 1,
#"coffee_inv": 100,
#"advertising":"10",
#"temp"68,
#"cups_sold": 16
#},
#{
#"Day": 2,
#"coffee_inv": 84,
#"advertising":"15",
#"temp"72,
#"cups_sold": 20
#},
#{
#"Day": 3,
#"coffee_inv": 64,
#"advertising":"5",
#"temp"78,
#"cups_sold": 10
#},
#]
# Create an empty sales list
sales = []

#Print welcome message
print("Welcome to the Sullivan Coffee Shop Simulator 4002!")
print("Copyright (c) 2025 Universal Source Code LLC, All Rights Reserved. \n")
print("Lets collect some information before we start the game.\n")

#Get name and shop name using the following approach:
# 1. Set name and shop_name to false
# 2. Use while not name and shop_name to continue to prompt for a nonempty string

name = False
while not name:
    name = input("What is your name? ") 

shop_name = False

class randint:
    def __init__(self, a, b):
        pass

while not shop_name:
    shop_name = input("What is the name of your coffee shop? ")

    # We what we need, so lets get started!

    print("\nOk, let's get started. Have fun!")

    # The Main game loop

    running = True
    while running:

        #Display the day and add a "fancy" text effect
        print("\n-------| Day " + str(day) + "@" + shop_name + " |-------\n")

        #Generate a random temperature between 20 and 90 degrees
        # We'll consider seasons later on, but this is good enough for now
        temperature = randint(20, 90) 

        # Display the cash and weather
        print("You have $" + str(cash) + " cash on hand and the temperature is " + str(temperature) + ".")
        print("You have enough coffee on hand to make " + str(coffee) + " cups of coffee.\n")

        # Get price of a cup of coffee
        print("\nYou can buy adveretisinfg to promote sales. ")
        advertising  = input("How much do you want to spend on advertising (0 for none)?")

        #Convert advertising into a float
        # If it fails, assign it to 0
        try:
            advertising = float(advertising)
        except ValueError:
            advertising = 0

            # Deduct advertising from cash on hand
        cash -= advertising 

        #TODO: Calculate today's performance 
        #TODO: Display today's performance

        #Before we loop around, add a day
        


        