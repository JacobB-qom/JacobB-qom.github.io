package com.example.demo9;
import javax.servlet.*;
import java.io.*;
import javax.servlet.http.*;
import javax.servlet.annotation.*;
import java.sql.*;

@WebServlet(name = "BabyNameServlet", value = "/BabyNameServlet")
public class BabyNameServlet extends HttpServlet {
    Statement stmt;
    String queryString = null;

    public BabyNameServlet() throws SQLException {
    }

    public void init() throws ServletException {
        initializeJdbc();
    }
    public void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        PrintWriter out = response.getWriter();
        String gender = request.getParameter("gender");
        String firstLetter = request.getParameter("firstLetter");
        String year = request.getParameter("year");
        if (gender.equals("M")) {
            queryString = "select bname from babyname " +
                    " where bname like '" + firstLetter + "%'" +
                    " and byear = " + year +
                    " and gender = 'M'";
        } else if (gender.equals("F")){
            queryString = "select bname from babyname " +
                    " where bname like '" + firstLetter + "%'" +
                    " and byear = " + year +
                    " and gender = 'F'";
        }
        try {
            ResultSet rs = stmt.executeQuery(queryString);
            while (rs.next()) {
                String name = rs.getString(1);
                out.println(name);
            }
        } catch(SQLException e){
            throw new RuntimeException(e);
            
        } finally{
            out.close();
        }
    }
    private void initializeJdbc(){
        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
            System.out.println("Driver loaded");
            Connection connection = DriverManager.getConnection
                    ("jdbc:mysql://localhost:3306/babynames", "root", "root");
            stmt = connection.createStatement();
        } catch (Exception ex) {
            ex.printStackTrace();
        }
    }
    public void destroy() {
    }
}