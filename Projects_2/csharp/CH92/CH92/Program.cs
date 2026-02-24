using System;
using System.Linq;

class RemoveDupes
{
    static void Main()
    {
        Console.Write("Enter a sentence: ");
        string response = Console.ReadLine();
        Console.WriteLine(response);
        response.ToLower();
        string[] split = response.Split();
        string[] split2 = response.Split();
        var sort = from value in split orderby value select value;
        foreach (var item in sort.Distinct())
        {
            Console.WriteLine(item);
        }
    }
}