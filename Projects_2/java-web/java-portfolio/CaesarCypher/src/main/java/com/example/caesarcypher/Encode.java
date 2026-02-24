package com.example.caesarcypher;
import java.io.*;
import java.sql.*;
import java.util.Arrays;
import javax.servlet.ServletException;
import javax.servlet.http.*;
import javax.servlet.annotation.*;

@WebServlet(name = "Encoder", value = "/EncodeServlet")
public class Encode extends HttpServlet {
    String queryString;
    Statement stmt;

    public void init() {
        initializeJdbc();
    }

    public void doGet(HttpServletRequest request, HttpServletResponse response) throws IOException, ServletException {
        PrintWriter out = response.getWriter();
        String key = request.getParameter("key");
        String input = request.getParameter("sentence");
        String[] keyArray = new String[26];
        char[] inputArray = input.toCharArray();
        String[] subArray = new String[inputArray.length];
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
        try {
            ResultSet rs = stmt.executeQuery(queryString);
            while (rs.next()) {
                for (int i = 0; i < 26; i++) {
                    keyArray[i] = rs.getString(1);
                    out.print(keyArray[i]);
                }
            }
            for (int i = 0; i < inputArray.length; i++) {
                switch (inputArray[i]) {
                    case 'a':
                        subArray[i] = keyArray[0];
                        break;
                    case 'b':
                        subArray[i] = keyArray[1];
                        break;
                    case 'c':
                        subArray[i] = keyArray[2];
                        break;
                    case 'd':
                        subArray[i] = keyArray[3];
                        break;
                    case 'e':
                        subArray[i] = keyArray[4];
                        break;
                    case 'f':
                        subArray[i] = keyArray[5];
                        break;
                    case 'g':
                        subArray[i] = keyArray[6];
                        break;
                    case 'h':
                        subArray[i] = keyArray[7];
                        break;
                    case 'i':
                        subArray[i] = keyArray[8];
                        break;
                    case 'j':
                        subArray[i] = keyArray[9];
                        break;
                    case 'k':
                        subArray[i] = keyArray[10];
                        break;
                    case 'l':
                        subArray[i] = keyArray[11];
                        break;
                    case 'm':
                        subArray[i] = keyArray[12];
                        break;
                    case 'n':
                        subArray[i] = keyArray[13];
                        break;
                    case 'o':
                        subArray[i] = keyArray[14];
                        break;
                    case 'p':
                        subArray[i] = keyArray[15];
                        break;
                    case 'q':
                        subArray[i] = keyArray[16];
                        break;
                    case 'r':
                        subArray[i] = keyArray[17];
                        break;
                    case 's':
                        subArray[i] = keyArray[18];
                        break;
                    case 't':
                        subArray[i] = keyArray[19];
                        break;
                    case 'u':
                        subArray[i] = keyArray[20];
                        break;
                    case 'v':
                        subArray[i] = keyArray[21];
                        break;
                    case 'w':
                        subArray[i] = keyArray[22];
                        break;
                    case 'x':
                        subArray[i] = keyArray[23];
                        break;
                    case 'y':
                        subArray[i] = keyArray[24];
                        break;
                    case 'z':
                        subArray[i] = keyArray[25];
                        break;
                }
            }
            for (String s : subArray) {
                out.print(s);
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
                    ("jdbc:mysql://localhost:3306/qdb", "root", "root");
            stmt = connection.createStatement();
        } catch (Exception ex) {
            ex.printStackTrace();
        }
    }
    public void destroy(){
    }
}