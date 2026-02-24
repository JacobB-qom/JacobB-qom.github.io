package com.example.demo12;
import java.io.*;

import jakarta.servlet.ServletException;
import jakarta.servlet.http.*;
import jakarta.servlet.annotation.*;
@WebServlet(name = "Area of a Circle", value = "/areaServlet")
public class CircleArea extends HttpServlet {
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws IOException {
        double radius = Double.parseDouble(request.getParameter("radius"));
        double area = Math.PI * radius * radius;
        double circumference = 2 * Math.PI * radius;
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();
        out.println("<html><body>");
        out.println("<p>The Area of the circle is: " + area + "</p>");
        out.println("<p>The Circumference of the circle is: " + circumference + "</p>");
        out.println("</body></html>");
    }
}