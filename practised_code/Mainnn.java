public class Mainnn {
    public static void main(String[] args) {

        // Create Numbers object
        Numbers numbers = new Numbers(10, 5);

        // Create Operations object
        Operations operations = new Operations();

        // Call all operations
        double sumResult = operations.sum(numbers);
        double subResult = operations.subtract(numbers);
        double multiplyResult = operations.multiply(numbers);
        double divideResult = operations.divide(numbers);

        // Print results
        System.out.println("Sum: " + sumResult);
        System.out.println("Subtract: " + subResult);
        System.out.println("Multiply: " + multiplyResult);
        System.out.println("Divide: " + divideResult);
    }
}

