import java.util.ArrayList;
public class duplicates {
    public static <E> ArrayList<E> removeDuplicates(ArrayList<E> list) {
        ArrayList<E> list2 = new ArrayList<>();
        for (E e : list) {
            switch ((int) e) {
                case (0),(1),(2),(3),(4),(5),(6),(7),(8),(9),(10),(11),(12),(13),(14),(15),(16),(17),(18),(19),(20),
                    (21),(22),(23),(24),(25),(26) -> {
                    if (list2.isEmpty()) {
                        list2.add(e);
                    } else if (!list2.contains(e)) {
                        list2.add(e);
                    }
                }
            }
        }
        return list2;
    }
    public static void main(String[] args){
        ArrayList<Integer> randomInts = new ArrayList<>();
        ArrayList<Integer> randomLetters = new ArrayList<>();
        for (int i=0;i<100;i++) {
            randomInts.add((int) (Math.random()*10));
            randomLetters.add((int) (Math.random()*26));
            }
        System.out.println("vv random numbers vv");
        System.out.println(randomInts);
        System.out.println("vv duplicates removed vv");
        System.out.println(removeDuplicates(randomInts));
        System.out.println("vv Random numbers that stand in for letters vv");
        System.out.println(randomLetters);
        ArrayList<Integer> letters = removeDuplicates(randomLetters);
        System.out.println("vv duplicates removed vv");
        System.out.println(letters);
        ArrayList<String> characters = new ArrayList<>();
        for (Integer letter : letters) {
            if (letter == 0) {
                characters.add("a");
            } else if (letter == 1) {
                characters.add("b");
            } else if (letter == 2) {
                characters.add("c");
            } else if (letter == 3) {
                characters.add("d");
            } else if (letter == 4) {
                characters.add("e");
            } else if (letter == 5) {
                characters.add("f");
            } else if (letter == 6) {
                characters.add("g");
            } else if (letter == 7) {
                characters.add("h");
            } else if (letter == 8) {
                characters.add("i");
            } else if (letter == 9) {
                characters.add("j");
            } else if (letter == 10) {
                characters.add("k");
            } else if (letter == 11) {
                characters.add("l");
            } else if (letter == 12) {
                characters.add("m");
            } else if (letter == 13) {
                characters.add("n");
            } else if (letter == 14) {
                characters.add("o");
            } else if (letter == 15) {
                characters.add("p");
            } else if (letter == 16) {
                characters.add("q");
            } else if (letter == 17) {
                characters.add("r");
            } else if (letter == 18) {
                characters.add("s");
            } else if (letter == 19) {
                characters.add("t");
            } else if (letter == 20) {
                characters.add("u");
            } else if (letter == 21) {
                characters.add("v");
            } else if (letter == 22) {
                characters.add("w");
            } else if (letter == 23) {
                characters.add("x");
            } else if (letter == 24) {
                characters.add("y");
            } else if (letter == 25) {
                characters.add("z");
            }
        }
        System.out.println("vv stand ins changed to letters vv");
        System.out.println(characters);
    }
}
