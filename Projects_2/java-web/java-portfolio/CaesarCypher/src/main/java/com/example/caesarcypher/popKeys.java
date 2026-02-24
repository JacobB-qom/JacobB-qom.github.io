package com.example.caesarcypher;
import java.sql.*;

public class popKeys {
    public static void main(String[] args) throws Exception {
        Class.forName("com.mysql.cj.jdbc.Driver");
        System.out.println("Driver loaded");
        Connection connection = DriverManager.getConnection(
                "jdbc:mysql://localhost:3306/qdb", "root", "root");
        PreparedStatement statement = connection.prepareStatement("insert into cypher(letters, subA, subB, subC, subD, subE, subF, subG, subH) values (?,?,?,?,?,?,?,?,?)");
        String[] lett = {"a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"};
        String[] keyA = {"d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","a","b","c"};
        String[] keyB = {"h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","a","b","c","d","e","f","g"};
        String[] keyC = {"q","r","s","t","u","v","w","x","y","z","a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p"};
        String[] keyD = {"m","n","o","p","q","r","s","t","u","v","w","x","y","z","a","b","c","d","e","f","g","h","i","j","k","l"};
        String[] keyE = {"o","n","m","l","k","j","i","h","g","f","e","d","c","b","a","z","y","x","w","v","u","t","s","r","q","p"};
        String[] keyF = {"f","e","d","c","b","a","z","y","x","w","v","u","t","s","r","q","p","o","n","m","l","k","j","i","h","g"};
        String[] keyG = {"s","r","q","p","o","n","m","l","k","j","i","h","g","f","e","d","c","b","a","z","y","x","w","v","u","t"};
        String[] keyH = {"z","y","x","w","v","u","t","s","r","q","p","o","n","m","l","k","j","i","h","g","f","e","d","c","b","a"};

        for (int i = 0; i < lett.length; i++) {
            statement.setString(1, lett[i]);
            statement.setString(2, keyA[i]);
            statement.setString(3, keyB[i]);
            statement.setString(4, keyC[i]);
            statement.setString(5, keyD[i]);
            statement.setString(6, keyE[i]);
            statement.setString(7, keyF[i]);
            statement.setString(8, keyG[i]);
            statement.setString(9, keyH[i]);
            statement.execute();
        }
    }
}
