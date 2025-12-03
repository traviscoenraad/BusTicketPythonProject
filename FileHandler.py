#File Handler

#import Category Class
from CategoryClass import Category

#Importing csv file
import csv

#Create a function for the file reader code
def loadCategories(categoryList, categoryObjectList):
    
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

