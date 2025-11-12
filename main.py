#main

#Making a list
options = ["0 choose a ticket type:", " 1 List the types:"]

#Instructions and welcome message
instructions = """
Welcome to the NCTX Bus Ticket Application
Pick one of the following options
Enter the Option Number
"""
print(instructions)

#Making a for loop to run the options
for option in options:
    print(option)

print()

#Making an Error Handling Improvement
try:
    #Creating an input variable
    choice = int(input("Enter your choice "))
    print("You chose ", options[choice])
except (ValueError, IndexError):
    print("Enter a valid option number")
