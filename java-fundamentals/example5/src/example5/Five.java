package example5;
import java.util.Scanner;
public class Five {

	public static void main(String[] args) {
		int floors, totalRooms, rooms, totalOccupied, occupied, vacantRooms;
		double occupancy;
		Scanner keyboard = new Scanner(System.in);
		
		totalRooms = 0;
		totalOccupied = 0;
		
		System.out.print("How many floors are there: ");
		floors = keyboard.nextInt();
		while(floors < 1) {
			System.out.print("Invalid, must be 1 or more: ");
			floors = keyboard.nextInt();
			
		}
		for (int i =  0; i < floors; i++) {
			System.out.print("How many rooms does floor " + (i+1) + " have?: ");
			rooms = keyboard.nextInt();
			
			while (rooms < 10) {
				System.out.print("Invalid, Enter 10 or more: ");
				rooms = keyboard.nextInt();
			}
			totalRooms += rooms;
			System.out.print("How many occupied rooms does floor " + (i + 1) + " have?: ");
			occupied = keyboard.nextInt();
			while (occupied > rooms) {
				System.out.print("Invalid, must be " + rooms + " or less. reenter: ");
				occupied = keyboard.nextInt();
				
			}
			totalOccupied += occupied;
		}
		
		vacantRooms = totalRooms - totalOccupied;
		occupancy = (double)totalOccupied/totalRooms;
		
		System.out.println("Number of rooms: " + totalRooms);
		System.out.println("Occupied rooms: " + totalOccupied);
		System.out.println("Vacant rooms: " + vacantRooms);
		System.out.println("Occupancy rate: " + (occupancy*100) + "%");
		
	}

}
