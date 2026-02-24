using System;
class DateTest
    {
    static void Main()
    {
        Date date = new Date(08, 21, 2023);
        date.ToString();
        Console.WriteLine($"the date is: {date.DisplayDate()}");
    }


}
    class Date
    {
        private int month;
        private int day;
        private int year;
        public Date(int theMonth, int theDay, int theYear)
        {
            month = theMonth;
            day = theDay;
            year = theYear;
        }
        public int Month {
        get
        {
            return month;
        }
        set
        {
            month = value;
        }
        }
        public int Day
        {
        get
        {
            return day;
        }

        set
        {
            day = value;
        }
        }
        public int Year
        {
        get
        {
            return year;
        }
        set
        {
            year = value;
        }
        }
        public String DisplayDate()
        {
        String theDate = $"{month}/{day}/{year}";
        return theDate;
        }
    }