// Jacob Brenner
// CS 314 01
// Chapter 05
// due march 23
// calculates the cost of a hospital stay using local variables and multiple methods. 
package programAssignmentCH05;
import java.util.Scanner;
public class Chapter5 {

	public static void main(String[] args) {
		
		total(0);
		
	}
	public static int days(int CalcStayCharges) {		
		final int BASE = 350;
		System.out.print("How many days have you been in the hospital?: ");
		Scanner keyboard =  new Scanner(System.in);
		int days = keyboard.nextInt();
		CalcStayCharges = days * BASE;
		return CalcStayCharges;
	}
	public static double misc(double CalcMiscCharges) {
		Scanner keyboard =  new Scanner(System.in);
		System.out.print("Enter charges for medicine: $");
		double meds = keyboard.nextDouble();
		System.out.print("Enter charges for lab: $");
		double lab = keyboard.nextDouble();	
		System.out.print("Enter charges for surgery: $");
		double surgery = keyboard.nextDouble();
		System.out.print("Enter charges for physical rehabilitation: $");
		double physical = keyboard.nextDouble();
		CalcMiscCharges = meds + lab + surgery + physical;
		return CalcMiscCharges;
	}
	public static double total(double CalcTotalCharges) {
		double i = days(0);
		double u = misc(0);
		CalcTotalCharges = i + u;
		System.out.println("\n______________|Bill|________________");
		System.out.println("####################################");
		System.out.println("Cost for staying: $" + i);
		System.out.println("Cost for miscellaneous fees: $" + u);
		System.out.println("Total charges: $" + CalcTotalCharges);
		System.out.println("####################################");
		return CalcTotalCharges;			
	}
	
}
