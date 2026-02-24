package example6;
import java.util.Scanner;
import java.util.Random;


public class Six {

	public static void main(String[] args) {
		final int MAX_NUMBER = 10;
		int guess, randNum;
		int count;
		Scanner keyboard = new Scanner(System.in);
		Random rand = new Random();
		
		randNum = rand.nextInt(MAX_NUMBER) + 1;
		
		System.out.println("I'm thinking of a number between 1 and 10.");
		System.out.print("Guess what it is: ");
		guess = keyboard.nextInt();
		count = 1;
		while (guess != randNum) {
			if (guess < randNum) {
				System.out.println("That is too low");
			} else if (guess > randNum)
				System.out.println("That is too high.");
					
			System.out.print("guess again: ");
			guess = keyboard.nextInt();
			count += 1;
			}
			System.out.println("You guessed correctly");
			System.out.println("I was thinking of a number: " + randNum);
			System.out.println("Attempts taken: " + count);
		}
	}


