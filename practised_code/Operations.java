public class Operations {

    // Sum
    public double sum(Numbers numbers) {
        return numbers.getNum1() + numbers.getNum2();
    }

    // Subtract
    public double subtract(Numbers numbers) {
        return numbers.getNum1() - numbers.getNum2();
    }

    // Multiply
    public double multiply(Numbers numbers) {
        return numbers.getNum1() * numbers.getNum2();
    }

    // Divide
    public double divide(Numbers numbers) {
        if(numbers.getNum2() != 0) {
            return numbers.getNum1() / numbers.getNum2();
        } else {
            System.out.println("Cannot divide by zero!");
            return 0;
        }
    }
}