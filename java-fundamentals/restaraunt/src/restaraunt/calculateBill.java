package restaraunt;

import java.util.Scanner;

public class calculateBill {

	public static void main(String[] args) {
		final double TAX_RATE = 0.0675;
		final double TIP_RATE = 0.2;
		
		double mealCharge, tax, tip, total;
		
		Scanner keyboard = new Scanner(System.in);
		
		System.out.print("Enter the charge for the meal");
		mealCharge = keyboard.nextDouble();
		
		tax = mealCharge * TAX_RATE;
		tip = (mealCharge + tax) * TIP_RATE;
		total = mealCharge + tax + tip;
		
		System.out.println("Meal Charge: $" + mealCharge);
		System.out.println("Tax:         $" + tax);
		System.out.println("Tip:         $" + tip);
		System.out.println("Total:       $" + total);
	}

}
