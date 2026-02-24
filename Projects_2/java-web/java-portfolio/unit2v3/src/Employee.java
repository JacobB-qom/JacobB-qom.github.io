public class Employee{
    private String first;
    private String last;
    private double salary;
    public Employee(String firstName, String lastName, double theSalary){
        first = firstName;
        last = lastName;
        salary = theSalary;
    }
    public  void setFirst(String firstName){
        first = firstName;
    }
    public String getFirst(){
        return first;
    }
    public  void setLast(String lastName){
        last = lastName;
    }
    public String getLast(){
        return last;
    }
    public  void setSalary(double theSalary){
        salary = theSalary;
    }
    public double getSalary(){
        return salary;
    }
    public String toString(){
        return first + " " + last + " $" + salary;
    }
}