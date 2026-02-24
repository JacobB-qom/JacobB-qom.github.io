package com.example.demo6;

import java.io.*;
import javax.servlet.ServletException;
import javax.servlet.http.*;
import javax.servlet.annotation.*;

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

    public void destroy() {
    }
}