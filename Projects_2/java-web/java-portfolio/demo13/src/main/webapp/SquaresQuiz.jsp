<jsp:useBean id = "squaresTutor" scope = "session"
             class = "com.example.demo13.SquaresTutor">
</jsp:useBean>
<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<html>
<head>
    <title>
        Subtraction Quiz
    </title>
</head>
<body>
<form method = "post"  action = "squaresTutor.jsp">
    <% squaresTutor.refresh(); %>
    <table>
        <% for (int i = 0; i < 10; i++){ %>
        <tr>
            <td>
                the square of <%= squaresTutor.number1[i]%> is:
            </td>
            <td>
                <input name = "<%= "result" + i%>" size = 2/>
            </td>
        </tr>
        <% } %>
    </table>
    <br />
    <input type = "submit" name = "Submit"
           value = "Submit" /> Click the browser's Refresh button to get a new quiz
</form>
</body>
</html>