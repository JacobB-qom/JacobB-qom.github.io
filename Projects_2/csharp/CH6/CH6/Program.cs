using System;
class hw6v1 {
    static void Main() {
    int num1;
    int num2;
    int num3;
    int count1 = 0;
    int count2 = 0;
    int count3 = 0;
    Console.Write("Enter the first number between 1 and 30: \n");
    num1 = int.Parse(Console.ReadLine());
    Console.Write("Enter the second number between 1 and 30: \n");
    num2 = int.Parse(Console.ReadLine());
    Console.Write("Enter the last number between 1 and 30: \n");
    num3 = int.Parse(Console.ReadLine());
        while (count1 < num1)
        {
            Console.Write("* ");
            count1++;
            if (count1 == num1)
            {
                Console.WriteLine();
            }
        }
        while (count2 < num2)
        {
            Console.Write("* ");
            count2++;
            if (count2 == num2)
            {
                Console.WriteLine();
            }
        }
        while (count3 < num3)
        {
            Console.Write("* ");
            count3++;
            if (count3 == num3)
            {
                Console.WriteLine();
            }
        }
    }
}