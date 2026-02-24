package roulette;
// Jacob Brenner
// April 6, 2022
// takes a number as input, is checked to see if it is even or odd and which
// numbers it is between which determine which color the number corresponds to
import java.util.Scanner;
public class RouletteTest {
	public static void main(String[] args) {
		String pass = "";
		int count = 0;
		int guess = 0;
		Scanner keyboard = new Scanner(System.in);
		while (count < 1) {
			System.out.print("Enter a number between 0 and 36: ");
			guess = keyboard.nextInt();
			RoulettePocket roulette = new RoulettePocket(guess);
			while (guess < 0 || guess > 36) {
				System.out.print("Error: enter a number between 0 and 36: ");
				guess = keyboard.nextInt();	
			}
			count++;
			System.out.println(roulette.getPocketColor());
		}	
	}
}