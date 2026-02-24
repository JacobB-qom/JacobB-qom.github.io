/***********  Expression EXAMPLE  ExpressionExample.jsp   ********/
<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<html>
<head>
    <title>Example using Expression</title>
</head>
<body>
<%= new String("JSP is really easy").toUpperCase() %>
</body>
</html>
/********* DECLARATION EXAMPLE  DeclarationExample.jsp ******/
<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<html>
<head>
    <title>Declaration Example</title>
</head>
<body>
<%!
    String makeItLower(String str){
        return str.toLowerCase();
    }

%>
Lower case of "HELLO World!": <%= makeItLower("HELLO World!")%>
</body>
</html>
/***** ScriptletExample.jsp     ***********/
<html>
<head>
    <title>Scriptlet Example</title>
</head>
<body>
<%
    for (int i = 1; i <= 5; i++){
        out.println("<br/> printing another line: "+ i);
    }
%>
</body>
</html>
/******* ComputeLoan.jsp    *********/
<html>
<head>
    <title>ComputeLoan</title>
</head>
<body>
<% double loanAmount = Double.parseDouble(
        request.getParameter("loanAmount"));
    double annualInterestRate = Double.parseDouble(
            request.getParameter("annualInterestRate"));
    double numberOfYears = Integer.parseInt(
            request.getParameter("numberOfYears"));
    double monthlyInterestRate = annualInterestRate / 1200;
    double monthlyPayment = loanAmount * monthlyInterestRate /
            (1 - 1 / Math.pow(1 + monthlyInterestRate, numberOfYears * 12));
    double totalPayment = monthlyPayment * numberOfYears * 12; %>
Loan Amount: <%= loanAmount %><br />
Annual Interest Rate: <%= annualInterestRate %><br />
Number of Years: <%= numberOfYears %><br />
<b>Monthly Payment: <%= monthlyPayment %><br />
    Total Payment: <%= totalPayment %><br /></b>
</body>
</html>

/******* ComputeLoan.html    ******/
<html>
<head>
    <title>ComputeLoan</title>
</head>
<body>
<form method = "get" action = "ComputeLoan.jsp">
    Compute Loan Payment<br />
    Loan Amount
    <input type = "text" name = "loanAmount" /><br />
    Annual Interest Rate
    <input type = "text" name = "annualInterestRate" /><br />
    Number of Years
    <input type = "text" name = "numberOfYears" size = "3" /><br />
    <p><input type = "submit" name = "Submit"
              value = "Compute Loan Payment" />
        <input type = "reset" value = "Reset" /></p>
</form>
</body>
</html>
/***** ComputeLoan1.jsp    Using Loan Class ****/
<html>
<head>
    <title>ComputeLoan Using the Loan Class</title>
</head>
<body>
<%@ page import = "com.belinda.jspexamples.Loan" %>
<% double loanAmount = Double.parseDouble(
        request.getParameter("loanAmount"));
    double annualInterestRate = Double.parseDouble(
            request.getParameter("annualInterestRate"));
    int numberOfYears = Integer.parseInt(
            request.getParameter("numberOfYears"));
    Loan loan =
            new Loan(annualInterestRate, numberOfYears, loanAmount);
%>
Loan Amount: <%= loanAmount %><br />
Annual Interest Rate: <%= annualInterestRate %><br />
Number of Years: <%= numberOfYears %><br />
<b>Monthly Payment: <%= loan.getMonthlyPayment() %><br />
    Total Payment: <%= loan.getTotalPayment() %><br /></b>
</body>
</html>

/***** ComputeLoan1.html     *****/
<html>
<head>
    <title>ComputeLoan</title>
</head>
<body>
<form method = "get" action = "ComputeLoan1.jsp">
    Compute Loan Payment<br />
    Loan Amount
    <input type = "text" name = "loanAmount" /><br />
    Annual Interest Rate
    <input type = "text" name = "annualInterestRate" /><br />
    Number of Years
    <input type = "text" name = "numberOfYears" size = "3" /><br />
    <p><input type = "submit" name = "Submit"
              value = "Compute Loan Payment" />
        <input type = "reset" value = "Reset" /></p>
</form>
</body>
/**** TestBeanScope.jsp  goes with Count.java   *****/
<!-- TestBeanScope.jsp -->
<%@ page import = "com.example.demo04192021.Count" %>
<jsp:useBean id = "count" scope = "application"
             class = "com.example.demo04192021.Count">
</jsp:useBean>
<html>
<head>
    <title>TestBeanScope</title>
</head>
<body>
<h3>Testing Bean Scope in JSP (Application)</h3>
<% count.increaseCount(); %>
You are visitor number <%= count.getCount() %><br />
From host: <%= request.getRemoteHost() %>
and session: <%= session.getId() %>
</body>
</html>
/***************  FactorialBean.jsp  ******/
<!-- FactorialBean.jsp -->
<%@ page import = "chapter43.FactorialBean" %>
<jsp:useBean id = "factorialBeanId"
             class = "chapter43.FactorialBean" scope = "page" >
</jsp:useBean>
<jsp:setProperty name = "factorialBeanId" property = "*" />
</html>
<head>
    <title>
        FactorialBean
    </title>
</head>
<body>
<h3>Compute Factorial Using a Bean</h3>
<form method = "post">
    Enter new value: <input name = "number" value = <jsp:getProperty name = "factorialBeanId"
                                                                     property = "number" /> ><br /><br />
    <input type = "submit" name = "Submit"
           value = "Compute Factorial" />
    <input type = "reset" value = "Reset" /><br /><br />
    Factorial of
    <jsp:getProperty name = "factorialBeanId"
                     property = "number" /> is
    <%@ page import = "java.text.*" %>
    <% NumberFormat format = NumberFormat.getNumberInstance(); %>
    <%= format.format(factorialBeanId.getFactorial()) %>
</form>
</body>
</html>
/*******  AdditionPresenter.jsp   *****/
<jsp:useBean id = "additionTutor" scope = "session"
             class = "com.example.demo18.AdditionTutor">
</jsp:useBean>
<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<html>
<head>
    <title>
        Addition Quiz
    </title>
</head>
<body>
<form method = "post"  action = "AdditionResult.jsp">
    <% additionTutor.refresh(); %>
    <table>
        <% for (int i = 0; i < 10; i++){ %>
        <tr>
            <td>
                <%= additionTutor.number1[i]%>
            </td>
            <td>
                +
            </td>
            <td><%= additionTutor.number2[i]%>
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
/ *******  AdditionPresenter.jsp   *****/
/*****   AdditionResult.jsp     *****/
<jsp:useBean id = "additionTutor" scope="session"
             class = "com.example.demo18.AdditionTutor">
</jsp:useBean>
<html>
<head>
    <title>
        Addition Quiz Answer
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
        <td><%= additionTutor.number1[i] %>  </td> <td>+ </td> <td><%=
    additionTutor.number2[i] %></td><td> =</td>
        <td><%= result %>   </td>

        <td>
            <% if (result == additionTutor.number1[i] +
                    additionTutor.number2[i]){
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
/*****  END  AdditionResult.jsp     *****/
/***** index.jsp    ****/
<a href="hello-servlet">Hello Servlet</a><br/>
<a href="CurrentTime.jsp">The time is...</a><br/>
<a href="Factorial.jsp">Factorial JSP</a><br/>
<a href="ExpressionExample.jsp">Expression Example</a><br/>
<a href="DeclarationExample.jsp">Declaration Example</a><br/>
<a href="ScriptletExample.jsp">Scriptlet Example</a><br/>
<a href="ComputeLoan.html">Loan w/o Loan Class</a><br/>
<a href="ComputeLoan1.html">Loan with Loan Class</a><br/>
<a href="TestBeanScope.jsp">Bean Example</a><br/>
<a href="FactorialBean.jsp">Factorial JSP using JavaBeans</a><br/>
<a href="AdditionPresenter.jsp">Addition Quiz</a>
