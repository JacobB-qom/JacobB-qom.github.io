# Jacob Brenner 700757758
class Stock:  # class name
    def __init__(self, symbol, name, previousClosingPrice, currentPrice):  # initializer method
        self.__symbol = symbol  # private data field for the stock symbol
        self.__name = name  # private data field for the stock name
        self.__previousClosingPrice = previousClosingPrice  # private data field for the previous price
        self.__currentPrice = currentPrice  # private data field for the current price

    def getName(self):  # getter method for the stocks name
        return self.__name

    def getSymbol(self):  # getter method for the stocks symbol
        return self.__symbol

    def getPrevious(self):  # getter method for the stocks previous price
        return self.__previousClosingPrice

    def setPrevious(self, previousClosingPrice):  # setter method for the stocks previous price, takes a float argument
        self.__previousClosingPrice = previousClosingPrice

    def getCurrent(self):  # getter method for the stocks current price
        return self.__currentPrice

    def setCurrent(self, currentPrice):  # setter method for the stocks current price, takes a float
        self.__currentPrice = currentPrice

    def getChangePercent(self):  # getter method for the stocks change in price by percent
        return self.__previousClosingPrice/100 - self.__currentPrice/100  # returns the previous price/100(converted to
    # percentage) minus the current price/100(converted to percentage). the result is the change between the two, which
    # is here, positive.
