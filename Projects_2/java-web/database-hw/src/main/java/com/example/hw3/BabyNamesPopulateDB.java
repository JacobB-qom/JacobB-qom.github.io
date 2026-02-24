package com.example.hw3;

import java.net.URL;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.util.Scanner;

//DON'T FORGET TO ADD the mysql jar file to your project. And delete mine.

public class BabyNamesPopulateDB {
    public static void main(String[] args) throws Exception {
        Class.forName("com.mysql.cj.jdbc.Driver");
        System.out.println("Driver loaded");
        Connection connection = DriverManager.getConnection(
                "jdbc:mysql://localhost:3306", "root", "r45o$5o@!T");
        //add the prepared statement that will insert tuple into babyname
        PreparedStatement statement = connection.prepareStatement("insert into babyname(bname, bname, gender, bcount) values (?,?,?,?)");
        //declare variables
        int boyNum, girlNum;
        String boyName, girlName;
        Scanner data;

        //loop to read files
        for (int year = 2001; year <=2010; year++) {
            //go here to see how a single year of date is formatted
            //http://liveexample.pearsoncmg.com/data/babynamesranking2001.txt
            //there is a separate textfile for each year, 2001 thru 2010
            data = new Scanner(new URL(
                    "http://liveexample.pearsoncmg.com/data/babynamesranking" + year + ".txt").openStream());
            System.out.print(year + " has:\n ");
            int count = 0;

            //loop to read process a single year and insert into db
            while (data.hasNext()){
                count++;
                data.next(); // Skip rank. It is not saved in the table.
                //read boyName
                boyName = data.next();
                //read boyNum
                boyNum = data.nextInt();
                //read girlName
                girlName = data.next();
                //read girlNum
                girlNum = data.nextInt();

                //System.out.println(boyName + " "+ boyNum + " " + girlName + " "+ girlNum );
                // uncomment above to see if file was read correctly before writing to database.

                //insert boy variables into prepared statement and execute
                statement.setString(1, "byear");
                statement.setString(2, "bname");
                statement.setString(3, "M");
                statement.setString(4, "bcount");
                statement.execute();

                statement.setString(1, "byear");
                statement.setString(2, "bname");
                statement.setString(3, "F");
                statement.setString(4, "bcount");
                statement.execute();

            }
            System.out.println("count= " + count);
        }
    }
}
