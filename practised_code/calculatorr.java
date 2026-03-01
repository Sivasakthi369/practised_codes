class calculatorr {

    private double num1;
    private double num2;

    // Constructor
    public calculatorr(double num1, double num2) {
        this.num1 = num1;
        this.num2 = num2;
    }

    // STORE values
    public void setNumbers(double num1, double num2) {
        this.num1 = num1;
        this.num2 = num2;
    }

    // GET values
    public double getNum1() { return num1; }
    public double getNum2() { return num2; }

    // SUM
    public double add() {
        return num1 + num2;
    }

    // SUBTRACT
    public double subtract() {
        return num1 - num2;
    }

    // MULTIPLY
    public double multiply() {
        return num1 * num2;
    }

    // DIVIDE
    public double divide() {
        if(num2 != 0)
            return num1 / num2;
        else {
            System.out.println("Cannot divide by zero");
            return 0;
        }
    }

    // MODULUS
    public double modulus() {
        return num1 % num2;
    }
}