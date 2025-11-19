#Category Class

#Creating a class
class category:
    #Creatig a constructor
    def __init__(this,code,title,desc):
        this.title = title
        this.code = code
        this.description = desc
        
    #Defining getters for each variable
    def getCode(this):
        return this.code
    def getTitle(this):
        return this.title
    def getDescription(this):
        return this.description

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
            thisCat = category(code,lines["category_title"],lines["category_description"])
            #Adding the variable to the list
            categoryObjectList.append(thisCat)
            code += 1
            
#Now we loop the data we want from the list
for data in categoryObjectList:
    #printing the information we want
    print(data.getCode(), " ",data.getDescription())
