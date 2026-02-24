using System;
class EmployeeTest
{
    static void Main()
    {
        Employee employee1 = new Employee("John", "Marks", 1000.00m);
        Employee employee2 = new Employee("Paul", "Lukes", 1200.00m);

        Console.WriteLine($"{employee1.First} + {employee1.Last} + {employee1.Salary}");

    }

    private class Employee
    {
        private string first;
        private string last;
        private decimal salary;
        public Employee(string firstName, string lastName, decimal salaryAmount)
        {
            first = firstName;
            last = lastName;
            salary = salaryAmount;
        }
        public string First { get; set; }
        public string Last { get; set; }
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