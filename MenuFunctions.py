#MenuFunctions

#Creating a function for when the category is chosen for the menu
def chooseCategory(categoryObjectList):
    """
    Displays ticket categories and allows the user to select one.
    """
    print("\nChoose a ticket category:\n" )
    for cat in categoryObjectList:
        print(cat.getCode(), cat.getTitle())

    try:
        choice = int(input("\nEnter the category number: "))
        return categoryObjectList[choice]
    except (ValueError, IndexError):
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
            print("Top-up number:", code)
            print(top.displayTopUp())

            #Adding the top-ups to a list
            matching.append(top)
            code += 1
            
    return matching

#Creating a function to purhcase the top ups
def purchaseTopUp(topUps):
    """
    Allows the user to select and purchase a top-up.
    """
    try:
        choice = int(input("\nChoose a Top-Up number: "))
        selected = topUps[choice]
        print("\nYou selected: ", selected.getTitle(), "£", selected.getPrice())
        return {"ticket": selected.getTitle(), "price": f"{selected.getPrice():.2f}"}
    except (ValueError, IndexError):
        print("Invalid selection")
        return None

#Creatinf a function to show purchase history
def showPurchaseHistory(purchaseHistory):
    print("\nPurchase History:\n")

    #if the no purchases was made
    if not purchaseHistory:
        print("No purchases were made yet.\n")
        return

    #Adding a varibale to calculate the total amount spent by the customer
    total = 0.0

    for purchase in purchaseHistory:
        price = float(purchase["price"])
        total += price
        print(purchase["ticket"], "£", purchase["price"])
    print("\nTotal amount spent: £", total)
        

