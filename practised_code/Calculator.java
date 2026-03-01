import java.util.Scanner;

public class Calculator{
	public static void main(String[]arg){
		Scanner sc=new Scanner(System.in);
		
		System.out.print("Enter first number:");
		int a= sc.nextInt();
		
		System.out.print("Enter a second number:");
		int b= sc.nextInt();
		
		System.out.print("Choose operator!!!");
		
		System.out.println("1.Addition:");
		System.out.println("2.Subraction:");
		System.out.println("3.Multiplication:");
		System.out.println("4.Division:");
		
		int choice = sc.nextInt();
		switch (choice){
			case 1:
				System.out.println("Result:"+(a+b));
				break;
			case 2:
				System.out.println("Result:"+(a-b));
				break;
			case 3:
				System.out.println("Result:"+(a*b));
				break;
			case 4:
				System.out.println("Result:"+(a%b));
				break;
			default:
				System.out.println("Invalid choice");
		}
	}
}
		
		