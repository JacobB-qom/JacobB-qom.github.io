package dice;

public class DiceTest {

	public static void main(String[] args) {
		final int dice1_sides = 6;
		final int dice2_sides = 12;
		final int max_rolls = 5;
		Dice dice1 = new Dice(dice1_sides);
		Dice dice2 = new Dice(dice2_sides);
		System.out.println("This is a " + dice1_sides + " sides dice and a " + dice2_sides + " sides dice");
		System.out.println("intial value of the dice: ");
		System.out.println(dice1.getValue() + " " + dice2.getValue());
		System.out.println("Rolling dice " + max_rolls + " times");
		for (int i = 0; i < max_rolls; i++) {
			dice1.roll();
			dice2.roll();
			System.out.println(dice1.getValue() + " " + dice2.getValue());
			
		}
		

	}

}
