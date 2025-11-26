#Category Class

#Creating a class
class Category:
    #Creatig a constructor
    def __init__(self,code,title,description):
        self.__code = code
        self.__title = title
        self.__description = description
        
    #Defining getters for each variable
    def getCode(self):
        return self.__code
    def getTitle(self):
        return self.__title
    def getDescription(self):
        return self.__description

"""
I have a number of things I have already done so in progress in my project
First I use CSV DictReader to read the file
You could use Pandas
"""

#Create lists
categoryList = []
categoryObjectList = []

#Importing csv file
import csv

code = 0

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
            
#Now we loop the data we want from the list
for data in categoryObjectList:
    
    #printing the information we want
    print(data.getCode(), " ", data.getTitle(), " ", data.getDescription())
