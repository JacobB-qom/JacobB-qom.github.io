package chapter03;

import java.util.Scanner;
public class chapterThree {

	public static void main(String[] args) {
		double priceOne = 1.10;
		double twoToSix = 2.20;
		double sixToTen = 3.70;
		double tenPlus = 3.80;
		int weight = 0;
		int distance = 0;
		double cost = 0;
		double originalCost = 0;
		Scanner keyboard = new Scanner(System.in);
		System.out.print("How many pounds does your package weigh: ");
		weight = keyboard.nextInt();
		System.out.print("How far will the package be shipped: ");
		distance = keyboard.nextInt();
		int count = distance / 500;
			
		if (weight <= 2) {
			originalCost = priceOne;
		} else if (weight > 2 && weight <= 6) {
			originalCost = twoToSix;
		} else if (weight > 6 && weight < 10) {
			originalCost = sixToTen;
		} else if (weight >= 10) {
			originalCost = tenPlus;
		}
		if (distance <= 500) {
			cost = originalCost;
		} else if (distance >= 500) {
			if (count == 1) {
				count = count + 1;
			}
			cost = originalCost * count;
		} 
		
		System.out.println("Your shipping cost is: $" + cost);
		
	}

}
