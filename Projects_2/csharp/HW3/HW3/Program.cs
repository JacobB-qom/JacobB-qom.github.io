using System;
class EmployeeTest
{
    static void Main()
    {
        Employee employee1 = new Employee("John", "Marks", 150000.00m);
        Employee employee2 = new Employee("Paul", "Lukes", 175000.00m);

        Console.WriteLine($"{employee1.First} {employee1.Last}, makes {employee1.Salary:C} per year.");
        Console.WriteLine($"{employee2.First} {employee2.Last}, makes {employee2.Salary:C} per year.");
        Console.WriteLine($"\n{employee1.First} {employee1.Last} got a 10% raise, he now makes {employee1.Salary + (employee1.Salary * .1m):C} per year.");
        Console.WriteLine($"{employee2.First} {employee2.Last} got a 10% raise, he now makes {employee2.Salary + (employee2.Salary * .1m):C} per year.");
    }

    private class Employee
    {
        //there is a monthly and yearly salary to alter
        private string first;
        private string last;
        private decimal salary;
        public Employee(string firstName, string lastName, decimal salaryAmount)
        {
            first = firstName;
            last = lastName;
            salary = salaryAmount;
        }
        public string First { 
            get
            {
            return first;
            } 
            private set
            {
            first = value;
            }
            }
        public string Last
        {
            get
            {
                return last;
            }
            private set
            {
                last = value;
            }

        }
        public decimal Salary
        {
            get
            {
                return salary;
            }
            set
            {
                if (salary < 0)
                {
                    salary = value;
                }
            }
        }
    }
}