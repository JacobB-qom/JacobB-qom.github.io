package com.example.demo13;
public class SquaresTutor {
    public int[] number1 = new int[10];
    public SquaresTutor(){ }
    public void refresh(){
        for (int i = 0; i < 10; i++){
            number1[i] = (int)(Math.random() * 12);
        }
    }
}
