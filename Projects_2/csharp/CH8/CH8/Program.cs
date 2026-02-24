using System;

class Account
{
    private int accountId;
    private decimal balance;

    public Account(int id, decimal initBalance)
    {
        accountId = id;
        balance = initBalance;
    }

    public int GetAccountId()
    {
        return accountId;
    }
    public decimal GetBalance()
    {
        return balance;
    }
    public void SetBalance(decimal newBalance)
    {
        balance = newBalance;
    }
}
class AccountTest
{
    static void Main()
    {
        int u = 0;
        Account[] accounts = {new Account(0, 100m), new Account(1, 100m), new Account(2, 100m),
            new Account(3, 100m),new Account(4, 100m),new Account(5, 100m),new Account(6, 100m),
            new Account(7, 100m),new Account(8, 100m),new Account(9, 100m)};

        Console.Write("Choose and ID number: ");
        int response = int.Parse(Console.ReadLine());
        if (response >= 0 &&  response <= 9)
        {
            while (u != 4)
            {
                Console.WriteLine("Main Menu");
                Console.WriteLine("\t1:check balance");
                Console.WriteLine("\t2:withdraw");
                Console.WriteLine("\t3:deposit");
                Console.WriteLine("\t4:exit");
                u = int.Parse(Console.ReadLine());
                switch (u)
                {
                    case 1:
                        Console.WriteLine(accounts[response].GetBalance());
                        break;
                    case 2:
                        Console.WriteLine("Current Balance: " + accounts[response].GetBalance());
                        Console.Write("How much would you like to withdraw?: ");
                        decimal resp = decimal.Parse(Console.ReadLine());
                        decimal newBal = accounts[response].GetBalance() - resp;
                        if (newBal <= 0)
                        {
                            Console.WriteLine("Withdrawal Rejected, choose an amount that leaves $1 or more remaining.");
                        }
                        else
                        {
                            accounts[response].SetBalance(newBal);
                        }
                        break;
                        case 3:
                        Console.WriteLine("Current Balance: " + accounts[response].GetBalance());
                        Console.WriteLine("How much would you like to deposit?: ");
                        decimal res = decimal.Parse(Console.ReadLine());
                        newBal = accounts[response].GetBalance() + res;
                        accounts[response].SetBalance(newBal);
                        break;
                    case 4:
                        Console.WriteLine("Thank you for using our ATM service, bank with us again soon.");
                        break;
                }
            }
        }
        else
        {
            Console.WriteLine("Invalid input. Enter a number from 0 to 9.");
        }
    }
}
