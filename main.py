#Main

#import Filehanlder.py to use the file reader function
from FileHandler import loadCategories, writeTheData, ReadBuyList, loadTopUps

#import MenuFunctions.py to use the file reader function
from MenuFunctions import chooseCategory, showTopUpsForCategory, purchaseTopUp, showPurchaseHistory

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

#A while loop that will loop that will create a menu interface
while True:

    print("\nMain Menu")
    print("1 Buy a ticket")
    print("2 View purchase history")
    print("3 Exit")

    try:
        option = int(input("\nEnter your choice: "))
    except ValueError:
        print("\nInvalid input. Please enter a number 1 - 3.")
        continue

    if option == 1:
        selectedCategory = chooseCategory(categoryObjectList)

        if not selectedCategory:
            continue

        topUps = showTopUpsForCategory(selectedCategory, topUpObjectList)
        purchase = purchaseTopUp(topUps)

        if purchase:
            purchaseHistory.append(purchase)
            writeTheData(purchaseHistory)

    elif option == 2:
        
        showPurchaseHistory(purchaseHistory)

    elif option == 3:

        print("\nThank you for using the NCTX Bus Ticket Application")
        break

    else:
        print("\nInvalid menu option. Please enter option 1, 2 or 3.")

 
