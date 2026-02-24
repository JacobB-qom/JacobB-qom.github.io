import java.util.Arrays;
public class Maximum {
    public static <E extends Comparable<E>> E max(E[] list) {
        Arrays.sort(list);
        return list[list.length-1];
    }
    public static void main(String[] args) {
        Integer[] array = new Integer[100];
        Double[] array2 = new Double[100];
        for (int i = 0; i < 100; i++) {
            array[i] = (int) (Math.random() * 10001);
            array2[i] = Math.random() * 1;
        }
        Arrays.sort(array);
        Arrays.sort(array2);
        System.out.println(Arrays.toString(array));
        System.out.println(Arrays.toString(array2));
        System.out.println(max(array));
        System.out.println(max(array2));
    }
}