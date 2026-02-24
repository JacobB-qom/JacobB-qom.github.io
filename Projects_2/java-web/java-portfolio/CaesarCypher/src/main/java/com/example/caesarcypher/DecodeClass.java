package com.example.caesarcypher;
import java.sql.*;
import java.util.ArrayList;
public class DecodeClass implements Comparable {
    public static <E> ArrayList<E> sentences(ArrayList<E> wordList){
        Statement stmt;
        String queryString = null;
        ArrayList<E> sentence = new ArrayList<>();
        queryString = "select letters from cypher";
        for (E e : wordList) {

        }
        return sentence;
    }
    public static void main(String[] args) throws Exception {
        Class.forName("com.mysql.cj.jdbc.Driver");
        System.out.println("Driver loaded");
        Connection connection = DriverManager.getConnection
                ("jdbc:mysql://localhost:3306/qdb", "root", "root");
        ArrayList<String> letters = new ArrayList<>();
        ArrayList<String> words = new ArrayList<>();

    }

    @Override
    public int compareTo(Object o) {
        return 0;
    }
}