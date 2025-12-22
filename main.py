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

#Instructions and welcome message
instructions = """
Welcome to the NCTX Bus Ticket Application
Pick one of the following options
Enter the Option Number
"""

print(instructions)

#Creating a function for when the category is chosen for the menu
def chooseCategory(categoryObjectList):
    print("\nChoose a ticket category:\n" )
    for cat in categoryObjectList:
        print(cat.getCode(), cat.getTitle())

    try:
        choice = int(input("\nEnter the category number: "))
        return categoryObjectList[choice]
    except ValueError:
        print("Invalid number")
        return None

#Creating a function to show the Top-ups in the menu for the chosen category
def showTopUpsForCategory(category, topUpObjectList):
    
    #Creating a list to hold all the information
    matching = []

    print("\nAvailable Top-Ups:\n")
    
    code = 0
    
    for top in topUpObjectList:

        #Creating an if statement that states if the cateogry title in the top varibale equals the category title in the category class then it should display the top-ups avaialable for that category
        if top.getCategoryTitle() == category.getTitle():
            print(code, top.getTitle(), "£", top.getPrice(), "\nType: ", top.getEntitlementType(), "Duration: ", top.getEntitlementValue(), top.getEntitlementUnit(), "\n")

            #Adding the top-ups to a list
            matching.append(top)
            code += 1
            
    return matching

#Creating a function to purhcase the top ups
def purchaseTopUp(topUps):
    try:
        choice = int(input("\nChoose a Top-Up number: "))
        selected = topUps[choice]
        print("\nYou selected: ", selected.getTitle(), "£", selected.getPrice())
        return {"ticket": selected.getTitle(), "price": f"{selected.getPrice():.2f}"}
    except ValueError:
        print("Invalid selection")
        return None

selectedCategory = chooseCategory(categoryObjectList)

if selectedCategory:
    topUps = showTopUpsForCategory(selectedCategory, topUpObjectList)
    purchase = purchaseTopUp(topUps)

    if purchase:
        purchaseHistory = []
        ReadBuyList(purchaseHistory)
        purchaseHistory.append(purchase)
        writeTheData(purchaseHistory)
