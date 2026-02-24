using System;
class CH3
{
    static void Main() {

        Console.WriteLine("* * * * Assignment 3.24 * * * *");
        int number;
        Console.Write("Enter a number: ");
        number = int.Parse(Console.ReadLine());
        if (number % 2 == 0)
        {
            Console.WriteLine(number + " is even.\n");
        }
        else
        {
            Console.WriteLine(number + " is odd.\n");
        }

        Console.WriteLine("* * * * Assignment 3.25 * * * *");
        int num1;
        int num2;
        Console.Write("Enter the first number: ");
        num1 = int.Parse(Console.ReadLine());
        Console.Write("Enter the second number: ");
        num2 = int.Parse(Console.ReadLine());

        if (num2 % num1 == 0)
        {
            Console.WriteLine($"{num1} is a mutliple of {num2}.\n");
        }
        else
        {
            Console.WriteLine($"{num1} is not a multiple of {num2}.\n");
        }

        Console.WriteLine("* * * * Assignment 3.31 * * * *");
        double weight;
        double height;
        double bmi;
        Console.Write("Enter your weight(lbs): ");
        weight = double.Parse(Console.ReadLine());
        Console.Write("Enter your height(in): ");
        height = double.Parse(Console.ReadLine());
        bmi = (weight * 703) / (height * height);
        if (bmi < 18.5)
        {
            Console.WriteLine("You are underweight.");
        }
        if (bmi > 18.5 && bmi < 24.9)
        {
            Console.WriteLine("You are normal weight.");
        }
        if (bmi > 25 && bmi < 29.9)
        {
            Console.WriteLine("You are overweight.");
        }
        if (bmi > 30)
        {
            Console.WriteLine("You are obese.");
        }   
    }
}