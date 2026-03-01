public class Mainnnn {  // This file name must be Main.java
    public static void main(String[] args) {

        // Create array of students
        Student[] students = new Student[3];
        students[0] = new Student(101, "Siva", 92);
        students[1] = new Student(102, "Kavi", 68);
        students[2] = new Student(103, "Arun", 45);

        // Traverse array and print info + grade
        for (Student s : students) {
            System.out.println(s);
            System.out.println("Grade: " + s.calculateGrade());
            System.out.println("-----------------");
        }
    }
}

// POJO class inside the same file (non-public)
class Student {
    private int id;
    private String name;
    private double marks;

    public Student(int id, String name, double marks) {
        this.id = id;
        this.name = name;
        this.marks = marks;
    }

    public int getId() { return id; }
    public String getName() { return name; }
    public double getMarks() { return marks; }

    public String calculateGrade() {
        if (marks >= 90) return "A";
        else if (marks >= 75) return "B";
        else if (marks >= 50) return "C";
        else return "Fail";
    }

    @Override
    public String toString() {
        return "Student{id=" + id + ", name='" + name + "', marks=" + marks + "}";
    }
}