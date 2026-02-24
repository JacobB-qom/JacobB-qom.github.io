package com.example.demo13;
import java.sql.*;

public class CapitalTutor {
    public String[] states = new String[5];
    public String[] capitals = new String[5];
    Statement stmt;
    String queryString1 = "select state from statecapital";
    String queryString2 = "select capital from statecapital";

    public CapitalTutor(){
    }
    public void init(){
        initializeJdbc();
    }
    public void refresh() throws SQLException {
        try {
            init();
            ResultSet rs = stmt.executeQuery(queryString1);
            ResultSet rs2 = stmt.executeQuery(queryString2);
                for (int i = 0; i < 5; i++){
                    states[i] = rs.getString(1);
                    capitals[i] = rs2.getString(2);
            }
        } catch (SQLException e){
            throw new RuntimeException(e);
        }
    }
    private void initializeJdbc(){
        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
            System.out.println("Driver loaded");
            Connection connection = DriverManager.getConnection
                    ("jdbc:mysql://localhost:3306/javabook", "root", "root");
            stmt = connection.createStatement();
        } catch (Exception ex) {
            ex.printStackTrace();
        }
    }
}
