using System;
class HW7v2
{
    static void Main()
    {
        int count = 0;
        while (count < 4) {
            ++count;
            Random rand = new Random();
            int random1 = rand.Next(0, 9);
            int random2 = rand.Next(0, 9);
            int answer = random1 * random2;
            int guess = 0;
            Console.Write($"{count}. What is the product of: {random1} x {random2}? ");
            while (guess != answer)
            {
                guess = int.Parse(Console.ReadLine());
                if (answer == guess)
                {
                    int random3 = rand.Next(0, 3);
                    switch (random3)
                    {
                    case 0:
                        Console.WriteLine("Very good!");
                        break;
                    case 1:
                        Console.WriteLine("Excellent!");
                        break;
                    case 2:
                        Console.WriteLine("Nice work!");
                        break;
                    case 3:
                        Console.WriteLine("Keep up the good work!");
                        break;
                    }
                }
                else
                {
                    int random4 = rand.Next(0, 3);
                        switch (random4)
                        {
                        case 0:
                            while (guess != answer)
                            {
                                Console.WriteLine("No. Please try again.");
                                Console.Write($"{count}. What is the product of: {random1} x {random2}? ");
                                guess = int.Parse(Console.ReadLine());
                            }
                            if (answer == guess)
                            {
                                int random3 = rand.Next(0, 3);
                                switch (random3)
                                {
                                    case 0:
                                        Console.WriteLine("Very good!");
                                        break;
                                    case 1:
                                        Console.WriteLine("Excellent!");
                                        break;
                                    case 2:
                                        Console.WriteLine("Nice work!");
                                        break;
                                    case 3:
                                        Console.WriteLine("Keep up the good work!");
                                        break;
                                }
                            }
                                break;
                        case 1:
                            while (guess != answer)
                            {
                                Console.WriteLine("Wrong. Try once more.");
                                Console.Write($"{count}. What is the product of: {random1} x {random2}? ");
                                guess = int.Parse(Console.ReadLine());
                            }
                            if (answer == guess)
                            {
                                int random3 = rand.Next(0, 3);
                                switch (random3)
                                {
                                    case 0:
                                        Console.WriteLine("Very good!");
                                        break;
                                    case 1:
                                        Console.WriteLine("Excellent!");
                                        break;
                                    case 2:
                                        Console.WriteLine("Nice work!");
                                        break;
                                    case 3:
                                        Console.WriteLine("Keep up the good work!");
                                        break;
                                }
                            }
                            break;
                        case 2:
                            while (guess != answer)
                            {
                                Console.WriteLine("Don't give up!");
                                Console.Write($"{count}. What is the product of: {random1} x {random2}? ");
                                guess = int.Parse(Console.ReadLine());
                            }
                            if (answer == guess)
                            {
                                int random3 = rand.Next(0, 3);
                                switch (random3)
                                {
                                    case 0:
                                        Console.WriteLine("Very good!");
                                        break;
                                    case 1:
                                        Console.WriteLine("Excellent!");
                                        break;
                                    case 2:
                                        Console.WriteLine("Nice work!");
                                        break;
                                    case 3:
                                        Console.WriteLine("Keep up the good work!");
                                        break;
                                }
                            }
                            break;
                        case 3:
                            while (guess != answer)
                            {
                                Console.WriteLine("No. Keep trying.");
                                Console.Write($"{count}. What is the product of: {random1} x {random2}? ");
                                guess = int.Parse(Console.ReadLine());
                            }
                            if (answer == guess)
                            {
                                int random3 = rand.Next(0, 3);
                                switch (random3)
                                {
                                    case 0:
                                        Console.WriteLine("Very good!");
                                        break;
                                    case 1:
                                        Console.WriteLine("Excellent!");
                                        break;
                                    case 2:
                                        Console.WriteLine("Nice work!");
                                        break;
                                    case 3:
                                        Console.WriteLine("Keep up the good work!");
                                        break;
                                }
                            }
                            break;
                    }
                }
            }
        }
    }
}