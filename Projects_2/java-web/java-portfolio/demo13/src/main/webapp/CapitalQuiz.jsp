<jsp:useBean id = "capitalTutor" scope = "session"
             class = "com.example.demo13.CapitalTutor">
</jsp:useBean>
<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<html>
<head>
    <title>
        State Capitals Quiz
    </title>
</head>
<body>
<form method = "post"  action = "capitalTutor.jsp">
    <% capitalTutor.refresh(); %>
    <table>
        <% for (int i = 0; i < 5; i++){ %>
        <tr>
            <td>
                the capital of <%= capitalTutor.states[i]%> is:
            </td>
            <td>
                <input name = "<%= "result" + i %>" size = 2/>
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