import java.util.Arrays;
import java.util.Scanner;
public class BinarySearch {
    /** Use binary search to find the key in the list */
    public static <E extends Comparable<E>> int binarySearch(E[] list, E key) {
        int low = 0;
        int high = list.length - 1;
        while (high >= low) {
            int mid = (low + high) / 2;
            if (key.compareTo(list[mid])<0)
                high = mid - 1;
            else if (key == list[mid])
                return mid;
            else
                low = mid + 1;
        }
        return -low - 1; // Now high < low
    }
    public static void main(String[] args) {
        Scanner type = new Scanner(System.in);
        int num;
        String word;
        Integer[] array1 = new Integer[100];
        for (int i = 0; i < 100; i++) {
            array1[i] = (int) (Math.random() * 99);
        }
        Arrays.sort(array1);
        System.out.println(Arrays.toString(array1));
        System.out.println();
        System.out.print("Enter an integer between 0 and 100: ");
        num = type.nextInt();
        System.out.println(binarySearch(array1, num));
        String[] array2 = {"string", "yarn", "plant", "pillowcase", "coffee"};
        System.out.println(Arrays.toString(array2));
        System.out.println("Enter a string: ");
        word = type.next();
        int x = binarySearch(array2, word);
        System.out.println(word + " was found at index " + x);
        Employee employee1 = new Employee("Paulo", "Johns", 30000);
        Employee employee2 = new Employee("Timmy", "Steel", 65750);
        Employee employee3 = new Employee("Peter", "James", 95675);
        Employee employee4 = new Employee("Matty", "Smith", 30200);
        Employee employee5 = new Employee("Jorge", "Jacks", 15300);
        String[] employees = new String[5];
        employees[0] = String.valueOf(employee1);
        employees[1] = String.valueOf(employee2);
        employees[2] = String.valueOf(employee3);
        employees[3] = String.valueOf(employee4);
        employees[4] = String.valueOf(employee5);
        System.out.println(Arrays.toString(employees));
        System.out.print("Enter a name: ");
        String name = type.next();
        int y = binarySearch(employees, name);
        System.out.println(name + " was found at index " + y);
    }
}