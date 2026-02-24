using System;

class AutoPolicy
{
    
    public int AccountNumber { get; set; }
    public string MakeAndModel { get; set; }
    public string State { get; set; }
    public AutoPolicy (int accountNumber, string makeAndModel, string state)
    {
        AccountNumber = accountNumber;
        MakeAndModel = makeAndModel;
        State = state;
    }
    public bool IsNeState
    {
        get
        {
            bool neState;
            switch (State)
            {
                case "MA":
                case "NJ":
                case "NY":
                case "PA":
                case "NH":
                case "VT":
                case "ME":
                case "CT":
                    neState = true;
                    break;
                default:
                    neState = false;
                    break;
            }
            return neState;
        }
    }
    static void Main()
    {
        Console.Write("Enter an account number: ");
        int accountNumber = int.Parse(Console.ReadLine());
        Console.Write("Enter make and Model: ");
        string makeAndModel = Console.ReadLine();
        Console.Write("Enter the State: ");
        string state = Console.ReadLine();
        AutoPolicy auto = new AutoPolicy(accountNumber, makeAndModel, state);
    }
}