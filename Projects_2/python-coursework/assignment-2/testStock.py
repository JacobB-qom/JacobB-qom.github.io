# Jacob Brenner 700757758
from Stock import Stock


def main():  # main method
    s = Stock("INTC", "Intel Corporation", 20.5, 20.35)  # stock object created
    print(s.getName())  # display stock name
    print(s.getSymbol())  # display stock symbol
    print("$", s.getPrevious())  # display stocks previous price
    print("$", s.getCurrent())  # display stocks current price
    print("%", format(s.getChangePercent(), ".4f"))  # display percent change between the previous and current prices


main()  # main method invoked
