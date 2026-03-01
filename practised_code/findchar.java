import java.util.Scanner;
public class findchar{
	public static void main(String[]args){
		Scanner obj = new Scanner(System.in);
		String[] arr = {"kamali", "mahe", "siva", "hari"};
		
		System.out.print("Enter character to check: ");
		char ch = obj.next().charAt(0);
		
		   for (int i = 0; i < arr.length; i++) {
            for (int j = 0; j < arr[i].length(); j++) {
                if (arr[i].charAt(j) == ch) {
                    System.out.println(arr[i]);
					break;
				}
			}
		}
	}
}