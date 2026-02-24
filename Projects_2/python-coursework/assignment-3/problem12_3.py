# Jacob Brenner 700757758
from Account import Account  # import the account class


def main():  # main function
    # below is the list of accounts as described by the book
    ids = [Account(0, 100, 0), Account(1, 100, 0),
           Account(2, 100, 0), Account(3, 100, 0),
           Account(4, 100, 0), Account(5, 100, 0),
           Account(6, 100, 0), Account(7, 100, 0),
           Account(8, 100, 0), Account(9, 100, 0)]
    choice = 0  # the menu choice is initialized to 0
    idChoice = int(input("Enter an account id: "))  # chooses the account
    if idChoice < 0 or idChoice > 9:  # checks to see if the entry is within the acceptable range of answers
        print("The range is from 0 to 9. choose within that.")  # if it isn't, then it tells the correct range
        idChoice = int(input("Enter a valid account id: "))  # and asks again
    a = ids[idChoice]
    while choice != 4:  # loops around as long as the user has not entered 4
        # menu
        print("Main Menu")
        print("1: Check Balance")
        print("2: Withdraw")
        print("3: Deposit")
        print("4: Exit")
        choice = int(input("Selection: "))  # menu choice is selected
        if choice == 1:
            # print the current balance of the chosen account from the list
            print(f"current balance *** $ {a.getBalance()}")
        elif choice == 2:
            # first print the current account balance
            w = float(input("How much would you like to withdraw from you account?: "))  # prompt the user to withdraw
            print(f"withdrew *********** ${w}")
            print(f"previous balance *** ${a.getBalance()}")  # show the previous balance
            print(f"new balance ******** ${a.withdraw(w)}")  # print the result while invoking the withdraw method

        elif choice == 3:
            # first print the current account balance
            d = float(input("How much would you like to deposit into your account?: "))  # prompts the user to deposit
            print(f"deposited ********** ${d}")  # reiterates how much was deposited into the account
            print(f"previous balance *** ${a.getBalance()}")  # shows the previous balance
            print(f"new balance ******** ${a.deposit(d)}")  # print the result while invoking the deposit method
        elif choice == 4:
            print("Thank you, come again.")  # goodbye message
            print("Here is your balance.")  # shows the user their balance before they leave
            print(f"Balance *** ${a.getBalance()}")  # prints the balance
            break  # terminate the program


main()  # calls the main function
