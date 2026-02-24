package com.example.demo13;
public class MultiplicationTutor {
    public int[] number1 = new int[10];
    public int[] number2=new int[10];

    public MultiplicationTutor(){ }
    public void refresh(){
        for (int i = 0; i < 10; i++){
            number1[i] = (int)(Math.random() * 12);
            number2[i] = (int)(Math.random() * 12);
        }
    }
}
