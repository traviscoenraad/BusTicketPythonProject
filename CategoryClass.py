#Category Class

#Creating a class
class Category:
    """
    Represents a ticket category
    """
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
