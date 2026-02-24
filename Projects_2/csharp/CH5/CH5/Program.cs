using System;
class CH5
{
    static void Main()
    {
        int counter = 0;
        int number = 0;
        int largest = 0;
        while (counter < 10)
        {
            ++counter;
            Console.Write("Enter a number: ");
            number = int.Parse(Console.ReadLine());
            if (number > largest)
            {
                largest = number;
            }
            else
            {
                continue;
            }
        }
        Console.WriteLine($"The largest number entered was: {largest}");
    }
}