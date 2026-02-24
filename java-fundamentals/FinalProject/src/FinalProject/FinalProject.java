// Jacob Brenner
// April 27, 2023
// CS314
// This will read in the text files to three arrays, which are then accessed to display the respective data for an input team
package FinalProject;
import java.util.Scanner;
import java.io.*;
public class FinalProject {
public static void main(String[] args) throws IOException {
	final int SIZE = 57;
	String[] years = new String[SIZE];
	String[] win = new String[SIZE];
	String[] lose = new String[SIZE];
	String input = "";
	int count = 0;
	int index = 0;
	int choice = 0;
	int ind = 0;
	boolean bool = false;
	Scanner keyboard = new Scanner(System.in);
	// reading in files, then writing them to arrays
	File file1 = new File("SuperBowlYear.txt");
	File file2 = new File("SuperBowlWinningTeams.txt");
	File file3 = new File("SuperBowlLosingTeams.txt");
	Scanner inputFile = new Scanner(file1);
	Scanner inputFile2 = new Scanner(file2);
	Scanner inputFile3 = new Scanner(file3);
	while (inputFile.hasNext() && inputFile2.hasNext() && inputFile3.hasNext()
			&& index < years.length && index < win.length && index < lose.length) {
		years[index] = inputFile.nextLine();
		win[index] = inputFile2.nextLine();
		lose[index] = inputFile3.nextLine();
		index++;	
	}	
	// menu, will reappear at the end of each if statement when the message is displayed and the bool is set to true
	while (choice == 0 || bool) {
		System.out.println("Choose from the menu:");
		System.out.println("1. Show game results for year: ");
		System.out.println("2. Show wins for a specific team: ");
		System.out.println("3. Show losses for a specific team: ");
		System.out.println("4. Show how many times a team has played: ");
		System.out.println("5. Quit: ");
		System.out.print("Your choice: ");
		choice = keyboard.nextInt();
	// displays teams present for an input superbowl year from 2023 to 1967, or 57-0 for 1967 to 2023	
	// [FIXED by Claude] `count` and `ind` were never reset between menu iterations,
	// so options 1-4 would produce wrong results on second use. Added resets at
	// the start of each option. Also replaced `while (count != 1)` with a simple
	// if block since option 1 only needs to run once per selection.
	if (choice == 1) {
		count = 0;
		System.out.print("Enter Super Bowl from 1-57 (2023-1967): ");
		index = keyboard.nextInt();
		System.out.println("Winner: " + win[index - 1]);
		System.out.println("Loser: " + lose[index - 1]);
		System.out.println("Year: " + years[index - 1]);
		System.out.println("********************************");
		bool = true;
	}
	// displays the input team, what years they won, and how many times they won
	else if (choice == 2) {
		count = 0;
		ind = 0;
		System.out.print("Which team?: ");
		keyboard.nextLine();
		input = keyboard.nextLine();
		for (String name: win) {
			ind++;
			if (name.equals(input))
				count++;
			if(name.equals(input))
				System.out.println("years won: " + years[ind-1]);
		}
		System.out.println("The " + input + " won " + count + " times.");
		System.out.println("********************************");
		bool = true;
	}
	// displays the input team, what years they lost, and how many times they lost
	else if (choice == 3) {
		count = 0;
		ind = 0;
		System.out.print("Which team?: ");
		keyboard.nextLine();
		input = keyboard.nextLine();
		for (String name: lose) {
			ind++;
			if (name.equals(input))
				count++;
			if (name.equals(input))
				System.out.println("years lost: " + years[ind-1]);
		}
		System.out.println("The " + input + " lost " + count + " times.");
		System.out.println("********************************");
		bool = true;
	}
	// displays how many times an input team has played in a superbowl
	else if (choice == 4) {
		count = 0;
		ind = 0;
		System.out.print("Which team?: ");
		keyboard.nextLine();
		input = keyboard.nextLine();
		for (String name: lose) {
			for(String name2: win) {
					if (name2.equals(input) && name.equals(input))
						count++;
			}
		}
		if (count==0) {
			count = 1;
		}
		System.out.println("The " + input + " played " + (count-1) + " times.");
		System.out.println("********************************");
		bool = true;
	}	
	// quits
	else if (choice == 5) {
		System.out.println("* * Exiting: Thank you for using this service! * *");
		break;
	}	
	inputFile.close();
	inputFile2.close();
	inputFile3.close();
		}
	}
}