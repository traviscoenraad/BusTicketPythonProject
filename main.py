#Main

#import Filehanlder.py to use the file reader function
from FileHandler import loadCategories, writeTheData, ReadBuyList, loadTopUps

#import MenuFunctions.py to use the file reader function
from MenuFunctions import chooseCategory, showTopUpsForCategory, purchaseTopUp

#Create lists
categoryList = []
categoryObjectList = []
topUpList = []
topUpObjectList = []

#Load the categories from the csv file
loadCategories(categoryList, categoryObjectList)

#Load the topUps from the csv file
loadTopUps(topUpList, topUpObjectList)

#Instructions and welcome message
instructions = """
Welcome to the NCTX Bus Ticket Application
Pick one of the following options
Enter the Option Number
"""

print(instructions)

purchaseHistory = []
ReadBuyList(purchaseHistory)

#A while loop that will loop so the user can purchase multiple tickets at once
while True:
    selectedCategory = chooseCategory(categoryObjectList)

    if not selectedCategory:
        break

    topUps = showTopUpsForCategory(selectedCategory, topUpObjectList)
    purchase = purchaseTopUp(topUps)


    if purchase:
        purchaseHistory.append(purchase)
        writeTheData(purchaseHistory)

    #Asking an input to keep the loop going or possibly ending it
    response = input("\nDo you want to buy another ticket? 'y' or 'n': ").lower()

    if response != "y":
        print("\nThank you for using the NCTX Bus Ticket Application")
        break
