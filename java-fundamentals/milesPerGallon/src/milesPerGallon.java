import javax.swing.JOptionPane;
public class milesPerGallon {

	public static void main(String[] args) {
		double miles;
		double gallons;
		double mpg;
		String input;
		
		input = JOptionPane.showInputDialog("Enter the miles driven.");
		miles = Double.parseDouble(input);
		
		input = JOptionPane.showInputDialog("Enter the gallons of fuel used.");
		gallons = Double.parseDouble(input);
		
		mpg =  miles / gallons;
		
		JOptionPane.showMessageDialog(null, "The miles-per-gallon is " + mpg);
		
		System.exit(0);

	}

}
