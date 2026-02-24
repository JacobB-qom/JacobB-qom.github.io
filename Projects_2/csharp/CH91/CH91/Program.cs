using System.Linq;
using System;
class Invoice
{
    public string PartDescription { get; }
    public int PartNumber { get; }
    private int quantity;
    private decimal price;
    public Invoice(string partDescription, int partNumber, int quantity, decimal price)
    {
        PartDescription = partDescription;
        PartNumber = partNumber;
        Quantity = quantity;
        Price = price;
    }
    public int Quantity
    {
        get
        {
            return quantity;
        }
        set
        {
            if (value < 0)
            {
                throw new ArgumentOutOfRangeException(nameof(value),
                    value, $"{nameof(Quantity)} must be greater than or equal to 0");
            }
            quantity = value;
        }
    }
    public decimal Price
    {
        get
        {
            return price;
        }
        set
        {
            if (value < 0)
            {
                throw new ArgumentOutOfRangeException(nameof(value),
                    value, $"{nameof(Price)} must be greater than or equal to 0");
            }
            price = value;
        }
    }
    public override string ToString() =>

            $"part number: {PartNumber} ({PartDescription})\nquantity: {Quantity}\nprice: {Price:C}\n";

    public decimal GetPayment() => Quantity * Price;
    static void Main()
    {
        string[] partDesc = { "Electric Sander", "Power Saw", "Sledge Hammer", "Hammer", "Lawn Mower", "Screwdriver", "Jig Saw", "Wrench" };
        int[] partNum = { 83, 24, 7, 77, 39, 68, 56, 3 };
        int[] quantity = { 7, 18, 11, 76, 3, 106, 21, 34 };
        decimal[] price = { 57.98m, 99.99m, 21.50m, 11.99m, 79.50m, 6.99m, 11.00m, 7.50m };
        Invoice[] invoice = new[]{
            new Invoice(partDesc[0], partNum[0], quantity[0], price[0]),
            new Invoice(partDesc[1], partNum[1], quantity[1], price[1]),
            new Invoice(partDesc[2], partNum[2], quantity[2], price[2]),
            new Invoice(partDesc[3], partNum[3], quantity[3], price[3]),
            new Invoice(partDesc[4], partNum[4], quantity[4], price[4]),
            new Invoice(partDesc[5], partNum[5], quantity[5], price[5]),
            new Invoice(partDesc[6], partNum[6], quantity[6], price[6]),
            new Invoice(partDesc[7], partNum[7], quantity[7], price[7])};
        var sorted1 = from value in invoice orderby value.PartDescription descending select value;
        Console.WriteLine("           Invoice           ");
        Console.WriteLine("_____________________________");
        Console.WriteLine("\nSorted by Part Description descending\n");
        foreach (var item in sorted1)
        {
            Console.Write(item);
        }
        var sorted2 = from value2 in invoice orderby value2.Price descending select value2;
        Console.WriteLine("_____________________________");
        Console.WriteLine("\nSorted by Price descending\n");
        foreach (var item in sorted2)
        {
            Console.Write(item);
        }
        var selectandsort1 = from entry in invoice orderby entry.Quantity select new {entry.PartDescription, entry.Quantity};
        Console.WriteLine("_____________________________");
        Console.WriteLine("\nSelected partDesc and Quantity, then sorts by Quantity\n");
        foreach (var item in selectandsort1)
        {
            Console.WriteLine(item);
        }
        var findingthevalue = from sel in invoice
                              let total = sel.Price * sel.Quantity
                              select new { sel.PartDescription, total};
        Console.WriteLine("_____________________________");
        Console.WriteLine("\nSelects Part Description and Quantity * Price using the 'let' clause");
        foreach (var item in findingthevalue)
        {
            Console.WriteLine(item);
        }
        var findingthevalue2 = from sel in invoice
                              let total = sel.Price * sel.Quantity
                              where total >= 200 && total <= 500
                              select new { sel.PartDescription, total };
        Console.WriteLine("_____________________________");
        Console.WriteLine("\nSelects Part Description and Quantity * Price between 200 and 500 using the 'let' clause");
        foreach (var item in findingthevalue2)
        {
            Console.WriteLine(item);
        }
    }
}
    