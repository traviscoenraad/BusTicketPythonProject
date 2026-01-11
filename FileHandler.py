#File Handler

#import Category Class
from CategoryClass import Category

#import TopUp Class
from TopUpClass import TopUp

#Importing csv file
import csv

#Create a function for the file reader code
def loadCategories(categoryList, categoryObjectList):
    """
    Loads ticket categories from the CSV file and creates Category objects
    """
    
    code = 0
    
    try:
        with open('mobile_products.csv', mode = 'r') as file:
            csvFile = csv.DictReader(file)
            #Loops the file
            for lines in csvFile:

                #Checks if category_title is in the list created
                if lines["category_title"] not in categoryList:

                    #If not in the list we add it to the list
                    categoryList.append(lines["category_title"])
            
                    #Creating a variable that uses the class to organize the way the information is displayed
                    thisCat = Category(code,lines["category_title"],lines["category_description"])
            
                    #Adding the variable to the list
                    categoryObjectList.append(thisCat)
                    code += 1
            
    except FileNotFoundError:
        print("File 'mobile_products.csv' not found.")


#Create a function to write to its own file
def writeTheData(listOfBuys):
    with open('buyList.csv', 'w', newline='') as file:
        fieldnames = ['ticket', 'price']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        
        #Writes headers
        writer.writeheader()

        #Writes all rows at once
        writer.writerows(listOfBuys)
        print("Purchased data saved to buyList.csv")
    

#Create function to read the file that we just created
def ReadBuyList(list1):
    try:
        count = 0
        with open('buyList.csv', newline ='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                
                #Print(row['ticket'],row['price'])
                list1.append({'ticket':row['ticket'],'price':row['price']})
        
    except FileNotFoundError:
        print("No file found")

    #Print (list1)
    return list1

#Creating a function to read the file
def loadTopUps(topUpList, topUpObjectList):
    """
    Loads top-up data from the CSV file and creates TopUp objects.
    """

    code = 0

    try:
        with open('mobile_products.csv', mode = 'r') as file:
            csvFile = csv.DictReader(file)

            #loops the file
            for lines in csvFile:

                #Checks if topup_title is in the list created
                if lines["topup_title"] not in topUpList:

                    #If not in the list we add it to the list
                    topUpList.append(lines["topup_title"])

                    #Creating a variable that uses the class to organise the way the information is displayed
                    thisTop = TopUp(code, lines["topup_title"], lines["topup_description"], float(lines["topup_price_in_pence"])/100, lines["category_title"], lines["topup_entitlement_type"], lines["topup_entitlement_unit"], lines["topup_entitlement_value"], lines["topup_passenger_class_name"])

                    #Adding the variable to the lsit
                    topUpObjectList.append(thisTop)
                    code+=1
        
    except FileNotFoundError:
        print("File 'mobile_products.csv' not found.")
