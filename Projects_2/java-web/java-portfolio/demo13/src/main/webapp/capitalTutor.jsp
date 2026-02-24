<%@ page import="java.util.Objects" %>
<jsp:useBean id = "capitalTutor" scope="session" class = "com.example.demo13.CapitalTutor">
</jsp:useBean>

<html>
<head>
    <title>
        State Capital Quiz Answers
    </title>
</head>
<body>
<table>

    <% int correctCount = 0;
        for (int i = 0; i < 5; i++){
            String s = request.getParameter("result" + i);
            String result;
            try{
                result = s;
            }
            catch (Exception ex){
                result = "";
            }%>
    <tr>
        <td><%= capitalTutor.states[i] %>  </td> <td> capital is </td> <td></td><td>= </td>
        <td><%= result %>   </td>

        <td>
            <% if (Objects.equals(result, capitalTutor.capitals[i])){
                correctCount++; %>
            Correct
            <% } else { %>
            Wrong
            <% } %>
        </td>
    </tr>
    <% } %>

</table>
The total correct count is <%= correctCount %>
</body>
</html>