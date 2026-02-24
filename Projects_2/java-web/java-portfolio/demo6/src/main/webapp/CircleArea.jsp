<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<html>
<head>
    <title>Circle Area</title>
</head>
<body>
        <% double radius = Double.parseDouble(request.getParameter("radius"));
        double area = Math.PI * (radius * radius);
        double circumference = Math.PI * 2 * radius; %>
    area = <%= area %><br />
    circumference = <%= circumference %><br />
</body>
</html>
