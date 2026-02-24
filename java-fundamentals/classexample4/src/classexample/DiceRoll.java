package classexample;
import java.util.Random;


public class DiceRoll {

	public static void main(String[] args) {
		// [FIXED by Claude] Three issues in original code:
		//   1. Semicolon after for loop `for (...);` made the loop body empty
		//   2. Semicolon after if statement `if (...);` made the if body empty,
		//      causing "else without if" compile error
		//   3. Undefined variable `headsCount` — should be `headCount` (matching declaration)
		Random rand = new Random();
		int headCount = 0, tailsCount = 0;
		for (int count = 0; count < 10; count++) {

			if (rand.nextInt(2) == 0)

				tailsCount += 1;
			else
				headCount += 1;
		}
			
		
		
		

	}

}
