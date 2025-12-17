#main

#import Filehanlder.py to use the file reader function
from FileHandler import loadCategories, writeTheData, ReadBuyList, loadTopUps

#Create lists
categoryList = []
categoryObjectList = []
topUpList = []
topUpObjectList = []

#Load the categories from the csv file
loadCategories(categoryList, categoryObjectList)

#Load the topUps from the csv file
loadTopUps(topUpList, topUpObjectList)

#Display categories
print("/nCategories")

#Now we loop the data we want from the list
for data in categoryObjectList:
    
    #printing the information we want
    print(data.getCode(), data.getTitle(), data.getDescription())

#Now loop the data for the topUp list
for data in topUpObjectList:

    #printing the information
    print(data.getCode(), data.getTitle(), data.getDescription(), data.getPrice(), data.getCategoryTitle(), data.getEntitlementType(), data.getEntitlementUnit(), data.getEntitlementValue(), data.getPassengerType())
    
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
