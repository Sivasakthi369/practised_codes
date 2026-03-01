public class mainn {
    public static void main(String[] args) {

        // Create object
        Person p = new Person();

        // Set values
        p.setName("Siva");
        p.setAge(22);

        // Get values
        System.out.println("Name: " + p.getName());
        System.out.println("Age: " + p.getAge());
    }
}