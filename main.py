#main

#import Filehanlder.py to use the file reader function
from FileHandler import loadCategories, writeTheData, ReadBuyList

#Create lists
categoryList = []
categoryObjectList = []

#Load the categories from the csv file
loadCategories(categoryList, categoryObjectList)

#Display categories
print("/nCategories")

#Now we loop the data we want from the list
for data in categoryObjectList:
    
    #printing the information we want
    print(data.getCode(), data.getTitle(), data.getDescription())
    
#Making a list
options = ["0 choose a ticket type: ", "1 List the types: "]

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


#testing the file writer code
testPurchases = [{"ticket": "Adult Day", "price": "5.00"},{"ticket": "Group Ticket", "price": "10.00"}]

#writing data to file
writeTheData(testPurchases)

purchaseHistory = []
ReadBuyList(purchaseHistory)
print(purchaseHistory)
