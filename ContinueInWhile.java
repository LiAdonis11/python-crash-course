public class ContinueInWhile {
    public static void main(String[] args) {
        int i = 0;
        while (i < 8) {
            i++;
            if (i % 3 == 0) {
                continue;
            }
            System.out.print(i + " ");
        }
        System.out.println();
    }
}
