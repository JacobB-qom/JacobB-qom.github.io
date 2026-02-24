using System;
using System.Linq;
class CH93
{
    static void Main()
    {
        List<char> letters = new List<char>(30);
        int[] list2 =new int[30];
        Random random = new Random();
        for (int i = 0; i < list2.Length; i++)
        {
            list2[i] = random.Next(26);
            switch (list2[i]) {
                case 0:
                    letters.Add('a');
                    break;
                case 1:
                    letters.Add('b');
                    break;
                case 2:
                    letters.Add('c');
                    break;
                case 3:
                    letters.Add('d');
                    break;
                case 4:
                    letters.Add('e');
                    break;
                case 5:
                    letters.Add('f');
                    break;
                case 6:
                    letters.Add('g');
                    break;
                case 7:
                    letters.Add('h');
                    break;
                case 8:
                    letters.Add('i');
                    break;
                case 9:
                    letters.Add('j');
                    break;
                case 10:
                    letters.Add('k');
                    break;
                case 11:
                    letters.Add('l');
                    break;
                case 12:
                    letters.Add('m');
                    break;
                case 13:
                    letters.Add('n');
                    break;
                case 14:
                    letters.Add('o');
                    break;
                case 15:
                    letters.Add('p');
                    break;
                case 16:
                    letters.Add('q');
                    break;
                case 17:
                    letters.Add('r');
                    break;
                case 18:
                    letters.Add('s');
                    break;
                case 19:
                    letters.Add('t');
                    break;
                case 20:
                    letters.Add('u');
                    break;
                case 21:
                    letters.Add('v');
                    break;
                case 22:
                    letters.Add('w');
                    break;
                case 23:
                    letters.Add('x');
                    break;
                case 24:
                    letters.Add('y');
                    break;
                case 25:
                    letters.Add('z');
                    break;
            }
        }
        Console.WriteLine("\nFirst sorted list: ascending\n");
        var sorted = from value in letters orderby value select value;
        foreach (var letter in sorted)
        {
            Console.WriteLine(letter);
        }
        Console.WriteLine("\nNext sorted list:descending\n");
        var sorted2 = from val in letters orderby val descending select val;
        foreach (var letter in sorted2)
        {
            Console.WriteLine(letter);
        }
        Console.WriteLine("\nLast sorted list: duplicates removed\n");
        var sorted3 = from le in letters orderby le select le;
        foreach(var letter in sorted3.Distinct())
        {
            Console.WriteLine(letter);
        }
    }
}