# Java Web Projects

A collection of Java web development projects using Servlets, JSP, and Maven. Projects are deployed to a Servlet container such as Apache Tomcat.

## Projects

| Directory | Description |
|---|---|
| `jsp-hw-1/` | Introductory JSP/Servlet homework — HelloServlet, Circle form, Expression JSP |
| `jsp-hw-2/` | Intermediate JSP — AdditionTutor, Count, FactorialBean, Loan servlet and beans |
| `hw-5-servlet/` | Database-backed servlet with HTML frontend |
| `quiz-app/` | MySQL-backed quiz web application (Servlet + JSP) |
| `socket-demo/` | TCP client/server socket pair demonstrating Java networking |
| `database-hw/` | JDBC database homework — BabyNames queries and DB population scripts |
| `java-portfolio/` | Large portfolio of 20+ progressively developed Servlet/JSP demos, including CaesarCypher web app and algorithm visualizations |

## Requirements

- Java 11+
- Maven
- Apache Tomcat (or compatible Servlet container)
- MySQL (for `quiz-app` and some `java-portfolio` demos)

## Building a Maven Project

```bash
mvn package
# Produces a WAR file in target/
# Deploy the WAR to Tomcat's webapps/ directory
```

## Running the Socket Demo

```bash
# Compile
javac TCPServer.java TCPClient.java

# In one terminal, start the server:
java TCPServer

# In another terminal, run the client:
java TCPClient
```
