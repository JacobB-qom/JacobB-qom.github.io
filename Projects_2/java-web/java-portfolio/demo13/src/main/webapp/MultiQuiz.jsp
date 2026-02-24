<jsp:useBean id = "multiplicationTutor" scope = "session"
             class = "com.example.demo13.MultiplicationTutor">
</jsp:useBean>
<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<html>
<head>
    <title>
        Subtraction Quiz
    </title>
</head>
<body>
<form method = "post"  action = "multiplicationTutor.jsp">
    <% multiplicationTutor.refresh(); %>
    <table>
        <% for (int i = 0; i < 10; i++){ %>
        <tr>
            <td>
                <%= multiplicationTutor.number1[i]%>
            </td>
            <td>
                x
            </td>
            <td><%= multiplicationTutor.number2[i]%>
            </td>
            <td>
                =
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