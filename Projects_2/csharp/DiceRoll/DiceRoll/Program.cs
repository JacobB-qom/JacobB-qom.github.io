using System;
class DiceRoll
{
    static void Main()
    {
        int[] sums = new int[11];
        Random rand = new Random();
       
        for(int i = 0; i < 36000; i++)
        {
            int roll1 = rand.Next(1, 7);
            int roll2 = rand.Next(1, 7);
            int sum = roll1 + roll2;
            switch (sum)
            {
                case 2: sums[0]++; break;
                case 3: sums[1]++; break;
                case 4: sums[2]++; break;
                case 5: sums[3]++; break;
                case 6: sums[4]++; break;
                case 7: sums[5]++; break;
                case 8: sums[6]++; break;
                case 9: sums[7]++; break;
                case 10: sums[8]++; break;
                case 11: sums[9]++; break;
                case 12: sums[10]++; break;
            }
        }
        Console.WriteLine("Dice Roll Sums:");
        Console.WriteLine($"\t2 was rolled: " + sums[0] + " times.");
        Console.WriteLine($"\t3 was rolled: " + sums[1] + " times.");
        Console.WriteLine($"\t4 was rolled: " + sums[2] + " times.");
        Console.WriteLine($"\t5 was rolled: " + sums[3] + " times.");
        Console.WriteLine($"\t6 was rolled: " + sums[4] + " times.");
        Console.WriteLine($"\t7 was rolled: " + sums[5] + " times.");
        Console.WriteLine($"\t8 was rolled: " + sums[6] + " times.");
        Console.WriteLine($"\t9 was rolled: " + sums[7] + " times.");
        Console.WriteLine($"\t10 was rolled: " + sums[8] + " times.");
        Console.WriteLine($"\t11 was rolled: " + sums[9] + " times.");
        Console.WriteLine($"\t12 was rolled: " + sums[10] + " times.");
    }
}