#TopUpClass

#Creating a class
class TopUp:
    """
    Represents a ticket top-up that can be purchased
    """
    #Creating a constructor
    def __init__(self,code,title,description,price,categoryTitle,entitlementType,entitlementUnit,entitlementValue,passengerType):
        """
        Creates a TopUp object that contains ticket information
        """
        self.__code = code
        self.__title= title
        self.__description = description
        self.__price = float(price)
        self.__categoryTitle = categoryTitle
        self.__entitlementType = entitlementType
        self.__entitlementUnit = entitlementUnit
        self.__entitlementValue = entitlementValue
        self.__passengerType = passengerType

    #Defining getters 
    def getCode(self):
        return self.__code
    def getTitle(self):
        return self.__title
    def getDescription(self):
        return self.__description
    def getPrice(self):
        return self.__price
    def getCategoryTitle(self):
        return self.__categoryTitle
    def getEntitlementType(self):
        return self.__entitlementType
    def getEntitlementUnit(self):
        return self.__entitlementUnit
    def getEntitlementValue(self):
        return self.__entitlementValue
    def getPassengerType(self):
        return self.__passengerType

#Creating a function to display TopUp information
    def displayTopUp(self):
        """
        Returns a string that displays top-up information in the menu
        """
        return ("\nTitle: " + self.__title +
                "\nDescription: " + self.__description +
                "\nPrice: £" + str(self.__price) + "\nType: " +
                self.__entitlementType + "\nDuration: " +
                str(self.__entitlementValue) + self.__entitlementUnit + "\n")

