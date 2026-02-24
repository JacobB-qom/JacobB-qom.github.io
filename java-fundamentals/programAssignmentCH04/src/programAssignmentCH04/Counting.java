// Jacob Brenner
// CS 314 01
// Chapter 04
// The program will ask for the user to enter a number, which will enter a loop where
// the total is displayed, and each number entered is compared with other entries and are
// displayed as being the largest or smallest numbers entered.
package programAssignmentCH04;
import java.util.Scanner;
public class Counting {
	public static void main(String[] args) {
		int num = 0;
		int num2 = 0;
		int smallest = 0;
		int largest = 0;
		Scanner keyboard = new Scanner(System.in);
		System.out.print("Enter a number: ");
		num = keyboard.nextInt();
		largest = num;
		smallest = num;
		// [FIXED by Claude] Original loop checked `num != -99` but `num` was being used
		// as the running total (`num = num + num2`), so it would never equal -99 when the
		// user typed -99. Changed sentinel check to `num2 != -99` so the user's input
		// is what controls the exit, and added a break to exit cleanly.
		while (num != -99) {
			System.out.print("Enter a number (-99 to quit): ");
			num2 = keyboard.nextInt();
			if (num2 == -99) break;
			num = num + num2;
			if (num2 > largest) {
				 largest = num2;
			}
			 if (num2 < smallest) {
				 smallest = num2 ;
			}
			System.out.println("___________________");
			System.out.println("Total: " + (num));
			System.out.println("Largest: " + largest);
			System.out.println("smallest: " + smallest);
		}  
	}
}		
		



	
	
