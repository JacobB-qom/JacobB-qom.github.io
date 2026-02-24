package com.example.caesarcypher;
import java.io.IOException;
import java.io.PrintWriter;
import java.sql.*;
import javax.servlet.*;
import javax.servlet.http.*;
import javax.servlet.annotation.*;
@WebServlet(name="KeyCharts", value="/KeyCharts")
public class KeyCharts extends HttpServlet {
    Statement stmt;
    String queryString = null;
    public KeyCharts(){
    }
    public void init(){
        initializeJdbc();
    }
    public void doGet(HttpServletRequest request, HttpServletResponse response) throws IOException, ServletException{
        PrintWriter out = response.getWriter();
        String key = request.getParameter("key");
        switch (key) {
            case "A":
                queryString = "select subA from cypher";
                break;
            case "B":
                queryString = "select subB from cypher";
                break;
            case "C":
                queryString = "select subC from cypher";
                break;
            case "D":
                queryString = "select subD from cypher";
                break;
            case "E":
                queryString = "select subE from cypher";
                break;
            case "F":
                queryString = "select subF from cypher";
                break;
            case "G":
                queryString = "select subG from cypher";
                break;
            case "H":
                queryString = "select subH from cypher";
                break;
        }
        out.println("Cypher for Key " + key + ":");
        out.println("#################");
        out.println("\n-----------------------------------------------------------------------------------------------------");
        try {
            ResultSet rs = stmt.executeQuery(queryString);
            while (rs.next()) {
                String letter = rs.getString(1);
                out.print(letter + "   ");
            }
            out.print("\n-----------------------------------------------------------------------------------------------------");
            out.print("\n|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |");
            out.print("\nv   v   v   v   v   v   v   v   v   v   v   v   v   v   v   v   v   v   v   v   v   v   v   v   v   v");
            out.print("\n-----------------------------------------------------------------------------------------------------");
            out.print("\na   b   c   d   e   f   g   h   i   j   k   l   m   n   o   p   q   r   s   t   u   v   w   x   y   z");
            out.print("\n-----------------------------------------------------------------------------------------------------");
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
                    ("jdbc:mysql://localhost:3306/qdb", "root", "root");
            stmt = connection.createStatement();
        } catch (Exception ex) {
            ex.printStackTrace();
        }
    }
    public void destroy(){
    }
}
