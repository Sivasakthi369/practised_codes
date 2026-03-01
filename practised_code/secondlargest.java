public class secondlargest {
    public static void main(String[] args){
        int a[] = {1,2,3,4,5};
        int largest =0;
        int secondlargest =0;
        for(int i=0; i<a.length; i++){
            if(a[i] > largest){
                secondlargest = largest;
                largest = a[i];
            } else{
                if (a[i] > secondlargest){
                    if (a[i] < largest){
                        secondlargest = a[i];
                    }
                }
            }
        }
        System.out.println("Second largest number: " + secondlargest);
    }
}
