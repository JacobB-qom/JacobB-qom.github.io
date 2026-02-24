package com.example.demo1;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.io.PrintWriter;
@WebServlet(name = "CircleArea", value = "/CircleArea")
public class CircleArea extends HttpServlet {
    public void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException{
        double radius = Double.parseDouble(request.getParameter("radius"));
        double area = Math.PI * (radius * radius);
        double circumference = Math.PI * 2 * radius;
        PrintWriter out = response.getWriter();
        out.println("The Area of the circle is: " + area);
        out.println("The Circumference of the circle is: " + circumference);
        out.close();
    }
}