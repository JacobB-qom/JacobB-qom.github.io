# Jacob Brenner 700757758
class Account:  # class name

    def __init__(self, id, balance, annualInterestRate):  # init method
        # the arguments are used to construct the object
        self.__id = id
        self.__balance = balance
        self.__annualInterestRate = annualInterestRate
        self.__monthlyInterestRate = (balance/12)/100  # the monthly interest rate is calculated from the balance

    def getId(self):  # get id method
        return self.__id  # return id

    def setId(self, id):  # set id method
        self.__id = id  # changes the id to the id passed by the user

    def getBalance(self):  # get balance method
        return self.__balance  # return balance

    def setBalance(self, balance):  # set balance method
        self.__balance = balance  # changes the balance to the balance passed by the user

    def getAnnualInterestRate(self):  # get a.i.r method
        return self.__annualInterestRate  # returns the interest rate

    def setAnnualInterestRate(self, annualInterestRate):  # set a.i.r method
        self.__annualInterestRate = annualInterestRate  # changes the interest rate to the one passed by the user

    def getMonthlyInterestRate(self):  # get monthly interest rate method
        return self.__monthlyInterestRate  # returns monthly interest rate

    def getMonthlyInterest(self):  # get monthly interest method
        return self.__balance * self.__monthlyInterestRate  # calculates the monthly total interest from the
        # current balance and the annual interest rate

    def withdraw(self, amount):  # withdraw method
        self.__balance -= amount  # subtracts the amount passed by the user from the current balance
        return self.__balance  # returns the result

    def deposit(self, amount):  # deposit method
        self.__balance += amount  # adds the amount passed by the user to the current balance
        return self.__balance  # returns the result
