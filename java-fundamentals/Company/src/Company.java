import java.util.Scanner;
public class Company {

	public static void main(String[] args) {
		final double UNIT_PRICE = 99.0;
		final double DISC_RATE1 = 0.50;
		final double DISC_RATE2 = 0.40;
		final double DISC_RATE3 = 0.30;
		final double DISC_RATE4 = 0.20;
		int units;
		double price, discPercent, discount, cost;
		
		Scanner keyboard = new Scanner(System.in);
		System.out.print("Enter the units sold: ");
		units = keyboard.nextInt();
		
		if (units >= 100)
			discPercent = DISC_RATE1;
		else if (units >= 50)
			discPercent = DISC_RATE2;
		else if (units >= 20)
			discPercent = DISC_RATE3;
		else if (units >= 10)
			discPercent = DISC_RATE4;
		else
			discPercent = 0.0;
		
		price = units * UNIT_PRICE;
		discount = price * discPercent;
		cost = price - discount;
		
		System.out.println("Units sold: $" + units);
		if (discount > 0.0) {
			System.out.println("Subtotal price: $" + price);
			System.out.println("Discount amount: $" + discount);
			
		}
		System.out.println("Total due: $" + cost);
	}

}
