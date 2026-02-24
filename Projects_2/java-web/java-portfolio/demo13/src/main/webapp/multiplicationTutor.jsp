<jsp:useBean id = "multiplicationTutor" scope="session" class = "com.example.demo13.MultiplicationTutor">
</jsp:useBean>

<html>
<head>
  <title>
    Multiplication Quiz Answer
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
    <td><%= multiplicationTutor.number1[i] %>  </td> <td>+ </td> <td><%=
  multiplicationTutor.number2[i] %></td><td> =</td>
    <td><%= result %>   </td>

    <td>
      <% if (result == multiplicationTutor.number1[i] * multiplicationTutor.number2[i]){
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