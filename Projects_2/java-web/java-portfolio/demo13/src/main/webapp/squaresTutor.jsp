<jsp:useBean id = "squaresTutor" scope="session" class = "com.example.demo13.SquaresTutor">
</jsp:useBean>

<html>
<head>
    <title>
        Squares Quiz Answer
    </title>
</head>
<body>
<table>

    <% int correctCount = 0;
        for (int i = 0; i < 10; i++){
            String s = request.getParameter("result" + i);
            int result;
            try{
                result = Integer.parseInt(s);
            }
            catch (Exception ex){
                result = 0;
            }%>
    <tr>
        <td><%= squaresTutor.number1[i] %>  </td> <td> squared </td> <td></td><td> =</td>
        <td><%= result %>   </td>

        <td>
            <% if (result == Math.pow(squaresTutor.number1[i], 2)){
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