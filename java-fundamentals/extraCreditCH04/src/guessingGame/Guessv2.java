// Jacob Brenner
// CS 314 01
// Chapter 04EC
// program will ask you to enter a number that corresponds with a color, which is randomly selected
// and it will loop 10 times, and display how many correct guesses you made

// [FIXED by Claude] Major issues in original code:
//   1. Lines 14-17 had an infinite loop: `while (y < 100) { x += y; }` — y never changed
//   2. `rand.nextInt(1, 5)` is only available in Java 17+; changed to `rand.nextInt(5) + 1`
//   3. `for (guess = 0; ...)` overwrote the user's input on line 29
//   4. The random number was generated once outside the loop instead of each round
//   5. `if (random == 1 || count == 10)` used OR with count check — color mapping should
//      only depend on the random number, not the count
//   6. Nested `while (count != 10)` inside the for loop created convoluted, broken control flow
//   Rewrote the game loop to: generate a new random color each round, prompt the user,
//   compare, and track correct guesses across 10 rounds.
package guessingGame;
import java.util.Random;
import java.util.Scanner;
public class Guessv2 {

	public static void main(String[] args) {

		int count = 0;
		int guess;
		int random;
		int correct = 0;
		String word = "";
		Random rand = new Random();
		Scanner keyboard = new Scanner(System.in);

		while (count < 10) {
			random = rand.nextInt(5) + 1;
			if (random == 1) {
				word = "Red";
			} else if (random == 2) {
				word = "Green";
			} else if (random == 3) {
				word = "Blue";
			} else if (random == 4) {
				word = "Orange";
			} else if (random == 5) {
				word = "Yellow";
			}
			System.out.println("________________________________________________________________________");
			System.out.println("Attempt: " + (count + 1));
			System.out.print("Guess a color: | 1) red | 2) green | 3) blue | 4) orange | 5) yellow |: ");
			guess = keyboard.nextInt();
			if (guess == random) {
				correct++;
			}
			count++;
		}
		System.out.println("________________________________________________________________________");
		System.out.println("The last correct answer was: " + word);
		System.out.println("Total correct guesses: " + correct + "/10");
	}
}
