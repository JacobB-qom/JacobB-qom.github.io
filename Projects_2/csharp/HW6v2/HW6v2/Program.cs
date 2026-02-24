using System;
class Sales
{
    static void Main()
    {
        decimal product1 = 2.98m;
        decimal product2 = 4.50m;
        decimal product3 = 9.98m;
        int productNum = 0;
        int productQuant;
        int num = 0;
        decimal total;
        while (productNum != -1)
        {
            Console.Write("Enter the product number: ");
            productNum = int.Parse(Console.ReadLine());
            if (productNum == -1)
            {
                break;
            }
            Console.Write("Enter the quantity: ");
            productQuant = int.Parse(Console.ReadLine());
            switch (productNum)
            {
                case 1:
                    total = product1 * productQuant;
                    Console.WriteLine($"The total cost of {productQuant} units of product 1: {total:C}");
                    break;
                case 2:
                    total = product2 * productQuant;
                    Console.WriteLine($"The total cost of {productQuant} units of product 2: {total:C}");
                    break;
                case 3:
                    total = product3 * productQuant;
                    Console.WriteLine($"The total cost of {productQuant} units of product 3: {total:C}");
                    break;
            }
        }
    }
}