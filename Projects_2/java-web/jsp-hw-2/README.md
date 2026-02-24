# JSP Homework 2 — Servlets, Beans, and Sessions

An intermediate Java web assignment covering Servlets, JavaBeans, and more complex web patterns.

## Contents

| Component | Description |
|---|---|
| `AdditionTutor` | Interactive addition practice tool |
| `Count` | Page visit counter using servlet state |
| `FactorialBean` | JavaBean for computing factorials |
| `Loan` | Loan calculator servlet/bean |
| `index.jsp` | Default landing page |

## Building and Running

```bash
mvn package
```

Deploy the generated `target/*.war` to Apache Tomcat's `webapps/` directory, then visit:

```
http://localhost:8080/<project-name>/
```

## Requirements

- Java 11+
- Maven
- Apache Tomcat 9+
