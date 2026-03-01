public class LeapYear {
    static String leapYear(int year) {

        if (year % 400 == 0) {
            return "leap year.";
        }
        else if (year % 100 == 0) {
            return "not leap year.";
        }
        else if (year % 4 == 0) {
            return "leap year.";
        }
        else {
            return "not leap year.";
        }
    }

    public static void main(String[] args) {

        System.out.println("The year 2010 is " + leapYear(2010));
        System.out.println("The year 2024 is " + leapYear(2024));
    }
}
