public class Student {
    public static void main(String[] args) {

        // Using default constructor
        Student s1 = new Student();
        s1.setId(101);
        s1.setName("Siva");
        s1.setMarks(90);

        System.out.println(s1);

        // Using parameterized constructor
        Student s2 = new Student(102, "Kavi", 85);
        System.out.println(s2);
    }
}