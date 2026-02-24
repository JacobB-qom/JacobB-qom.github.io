package chapter06;
// Jacob Brenner
// April 6, 2022
// Takes a number as input representing fahrenheit, then displays that
// temperature in celsius and kelvin
import java.util.Scanner;
public class TempTest {

    public static void main(String[] args) {
    	double temp1 = 0;
    	double fahrenheit ;
    	double celsius;
    	double kelvin;
        Scanner keyboard = new Scanner(System.in);
        System.out.print("Enter a fahrenheit temperature: ");
        temp1 = keyboard.nextDouble();
        Temperature temp = new Temperature(temp1);
        fahrenheit = temp.getFahrenheit();
        celsius = temp.getCelsius();
        kelvin = temp.getKelvin();
        System.out.println("fahrenheit: " + fahrenheit);
        System.out.println("celsius: " + celsius);
        System.out.println("kelvin: " + kelvin);
        
        
    
    }

}
