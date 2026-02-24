using System;
class HW7v1{
    static void Main()
    {
        int guess;
        int guesses = 0;
        Random rand = new Random();
        int random = rand.Next(1, 1001);
        Console.Write("Guess a number between 1 and 1000: ");
        guess = int.Parse(Console.ReadLine());
        while (guess != random)
        {
            if (guess < random)
            {

                ++guesses;
                Console.Write("Entry too low, try again: ");
                guess = int.Parse(Console.ReadLine());
               
            }
            else if (guess > random)
            {
                ++guesses;
                Console.Write("Entry too high, try again: ");
                guess = int.Parse(Console.ReadLine());
            }
            else
            {
                Console.WriteLine("You guessed correctly!");
                guesses = 9;
            }
        }
        if (guesses < 9)
        {
            Console.WriteLine("Either you know the secret or you got lucky!");
        }
        else if (guesses == 9)
        {
            Console.WriteLine("Aha! You know the secret!");
        }
        else
        {
            Console.WriteLine("Oh no, you didn't figure it out!");
        }
    }
}