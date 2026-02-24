# Jacob Brenner 700757758
from Account import Account  # import the account class


def main():  # main function
    a = Account(1122, 20000, 4.5)  # account object is created with the book given values
    print(f"Current balance: ${a.getBalance()}")  # shows the initial balance
    print(f"Withdrawing $2500: new balance: ${a.withdraw(2500)}")  # withdraw method is called, and the result is shown
    print(f"Depositing $3000: new balance: ${a.deposit(3000)}")  # deposit method is called, the result is displayed


main()  # calls the main function
