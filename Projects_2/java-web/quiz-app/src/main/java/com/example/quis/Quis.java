package com.example.quis;
import java.sql.*;
import java.util.Random;

public class Quis {
    PreparedStatement pstmt;
    private char chara;
    private char count;
    public void init() {
        initializeJdbc();
    }
    public Quis(char character, char counterpart){
        chara = character;
        count = counterpart;
    }
    public void refresh(){
        char[] chara = {'a','b','c','d','e','f','g','h','i','j','k','l',
                'm','n','o','p','q','r','s','t','u','v','w','x','y','z',' '};
        char[] count = {'a','b','c','d','e','f','g','h','i','j','k','l',
                'm','n','o','p','q','r','s','t','u','v','w','x','y','z',
                ',','<','>','?','*','!','@','#','$','%','^','&','/'
                ,'1','2','3','4','5','6','7','8','9','0','-','=','+'};
        for (int i = 0; i < chara.length; i++){
            Random random = new Random(count.length);
            int index = random.nextInt(count.length);
            System.out.println(index);
        }

    }












    private void initializeJdbc() {
        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
            System.out.println("Driver loaded");
            Connection connection = DriverManager.getConnection
                    ("jdbc:mysql://localhost:3306/qdb", "root", "root");
            pstmt = connection.prepareStatement("insert into cyphertable('character', counterpart) values (?,?)");
        } catch (Exception ex) {
            ex.printStackTrace();
        }
    }
    public void destroy() {
    }
}