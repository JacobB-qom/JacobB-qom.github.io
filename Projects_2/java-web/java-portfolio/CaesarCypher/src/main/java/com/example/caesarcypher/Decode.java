package com.example.caesarcypher;
import java.io.*;
import java.sql.*;
import java.util.Arrays;
import javax.servlet.ServletException;
import javax.servlet.http.*;
import javax.servlet.annotation.*;

@WebServlet(name = "DecodeServlet", value = "/DecodeServlet")
public class Decode extends HttpServlet {
    Statement stmt;
    String queryString = "select letters from cypher";
    String queryString2;
    public void init() {
        initializeJdbc();
    }
    public void doGet(HttpServletRequest request, HttpServletResponse response) throws IOException, ServletException {
        PrintWriter out = response.getWriter();
        String key = request.getParameter("key");
        String input = request.getParameter("sentence");
        String[] normArray = new String[26];
        char[] inputArray = input.toCharArray();
        String[] subArray = new String[inputArray.length];
        if (key.equals("A")) {
            queryString2 = "select subA from cypher";
            out.println(Arrays.toString(inputArray));
            out.println("picked key A");
        } else {
            queryString2 = "select subB from cypher";
            out.println(Arrays.toString(inputArray));
            out.println("picked key B");
        }
        try {
            ResultSet rs = stmt.executeQuery(queryString);
            if (rs.next()) {
                for (int i = 0; i < 26; i++) {
                    normArray[i] = rs.getString(1);
                    out.println(normArray[i]);
                }
            }
            rs = stmt.executeQuery(queryString2);
            while (rs.next()) {
                for (int i = 0; i < inputArray.length; i++) {
                    switch (inputArray[i]) {
                        case 'a':
                            if (key.equals("A")) {
                                subArray[i] = normArray[23];
                            }else if (key.equals("B")) {
                                subArray[i] = normArray[19];
                            }
                            break;
                        case 'b':
                            if (key.equals("A")) {
                                subArray[i] = normArray[24];
                            } else {
                                subArray[i] = normArray[20];
                            }
                            break;
                        case 'c':
                            if (key.equals("A")) {
                                subArray[i] = normArray[25];
                            } else {
                                subArray[i] = normArray[21];
                            }
                            break;
                        case 'd':
                            if (key.equals("A")) {
                                subArray[i] = normArray[0];
                            } else {
                                subArray[i] = normArray[22];
                            }
                            break;
                        case 'e':
                            if (key.equals("A")) {
                                subArray[i] = normArray[1];
                            } else {
                                subArray[i] = normArray[23];
                            }
                            break;
                        case 'f':
                            if (key.equals("A")) {
                                subArray[i] = normArray[2];
                            } else {
                                subArray[i] = normArray[24];
                            }
                            break;
                        case 'g':
                            if (key.equals("A")) {
                                subArray[i] = normArray[3];
                            } else {
                                subArray[i] = normArray[25];
                            }
                            break;
                        case 'h':
                            if (key.equals("A")) {
                                subArray[i] = normArray[4];
                            } else {
                                subArray[i] = normArray[0];
                            }
                            break;
                        case 'i':
                            if (key.equals("A")) {
                                subArray[i] = normArray[5];
                            } else {
                                subArray[i] = normArray[1];
                            }
                            break;
                        case 'j':
                            if (key.equals("A")) {
                                subArray[i] = normArray[6];
                            } else {
                                subArray[i] = normArray[2];
                            }
                            break;
                        case 'k':
                            if (key.equals("A")) {
                                subArray[i] = normArray[7];
                            } else {
                                subArray[i] = normArray[3];
                            }
                            break;
                        case 'l':
                            if (key.equals("A")) {
                                subArray[i] = normArray[8];
                            } else {
                                subArray[i] = normArray[4];
                            }
                            break;
                        case 'm':
                            if (key.equals("A")) {
                                subArray[i] = normArray[9];
                            } else {
                                subArray[i] = normArray[5];
                            }
                            break;
                        case 'n':
                            if (key.equals("A")) {
                                subArray[i] = normArray[10];
                            } else {
                                subArray[i] = normArray[6];
                            }
                            break;
                        case 'o':
                            if (key.equals("A")) {
                                subArray[i] = normArray[11];
                            } else {
                                subArray[i] = normArray[7];
                            }
                            break;
                        case 'p':
                            if (key.equals("A")) {
                                subArray[i] = normArray[12];
                            } else {
                                subArray[i] = normArray[8];
                            }
                            break;
                        case 'q':
                            if (key.equals("A")) {
                                subArray[i] = normArray[13];
                            } else {
                                subArray[i] = normArray[9];
                            }
                            break;
                        case 'r':
                            if (key.equals("A")) {
                                subArray[i] = normArray[14];
                            } else {
                                subArray[i] = normArray[10];
                            }
                            break;
                        case 's':
                            if (key.equals("A")) {
                                subArray[i] = normArray[15];
                            } else {
                                subArray[i] = normArray[11];
                            }
                            break;
                        case 't':
                            if (key.equals("A")) {
                                subArray[i] = normArray[16];
                            } else {
                                subArray[i] = normArray[12];
                            }
                            break;
                        case 'u':
                            if (key.equals("A")) {
                                subArray[i] = normArray[17];
                            } else {
                                subArray[i] = normArray[13];
                            }
                            break;
                        case 'v':
                            if (key.equals("A")) {
                                subArray[i] = normArray[18];
                            } else {
                                subArray[i] = normArray[14];
                            }
                            break;
                        case 'w':
                            if (key.equals("A")) {
                                subArray[i] = normArray[19];
                            } else {
                                subArray[i] = normArray[15];
                            }
                            break;
                        case 'x':
                            if (key.equals("A")) {
                                subArray[i] = normArray[20];
                            } else {
                                subArray[i] = normArray[16];
                            }
                            break;
                        case 'y':
                            if (key.equals("A")) {
                                subArray[i] = normArray[21];
                            } else {
                                subArray[i] = normArray[17];
                            }
                            break;
                        case 'z':
                            if (key.equals("A")) {
                                subArray[i] = normArray[22];
                            } else {
                                subArray[i] = normArray[18];
                            }
                            break;
                    }
                }
            }
            for (int i = 0; i < subArray.length; i++) {
                String s = subArray[i];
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