/** Simple 0-100 health score from strain (ue) and settlement (mm). */
public class HealthIndex {
    static double score(double strain, double settlement) {
        double penalty = Math.max(0, strain - 120) * 0.8 + Math.max(0, settlement - 3) * 10;
        return Math.max(0, 100 - penalty);
    }

    public static void main(String[] args) {
        System.out.printf("health=%.1f%n", score(150, 4.2));
    }
}
