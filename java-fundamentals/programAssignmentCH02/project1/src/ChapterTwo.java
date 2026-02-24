// Jacob Brenner
// CS 314 01
// Chapter 02
// The program will approximate the amount of customers who purchase one or more
// energy drinks per week, then approximate the amount of customers who prefer citrus flavored 
// energy drinks

public class ChapterTwo {

	public static void main(String[] args) {
		final int TOTAL_CUSTOMERS = 12467;
		double energyDrinks = TOTAL_CUSTOMERS * 0.14;
		double citrusBuyers = energyDrinks * 0.64;
		System.out.println("The total amount of customers is: " + TOTAL_CUSTOMERS);
		System.out.println("The amount of those who purchase one or more energy drinks per week is: " + energyDrinks);
		System.out.println("The amount of those who prefer citrus flavored energy drinks is: " + citrusBuyers);
		

	}

}
