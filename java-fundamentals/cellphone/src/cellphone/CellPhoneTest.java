package cellphone;
import java.util.Scanner;

public class CellPhoneTest {

	public static void main(String[] args) {
		String testMan;
		String testMod;
		double testPrice;
		Scanner keyboard = new Scanner (System.in);
		System.out.print("Enter the manufacturer: ");
		testMan = keyboard.nextLine();
		System.out.print("Enter the model number: ");
		testMod = keyboard.nextLine();
		System.out.print("Enter the retial price: $");
		testPrice = keyboard.nextDouble();
		Cellphone phone = new Cellphone(testMan, testMod, testPrice);
		System.out.println();
		System.out.println("Provided data: ");
		System.out.println("Manufacturer: " + phone.getManufact());
		System.out.println("Model Number: " + phone.getModel());
		System.out.println("Retail Price: " + phone.getRetailPrice());
		
		
	}

}
