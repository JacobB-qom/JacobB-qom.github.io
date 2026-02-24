# JSP Homework 1 — Introductory Servlets and JSP

An introductory Java web assignment demonstrating Servlet and JSP basics, including form handling and dynamic content generation.

## Contents

| Component | Description |
|---|---|
| `HelloServlet` | A simple "Hello World" servlet |
| `Circle.html` | HTML form that submits to a servlet for circle area calculation |
| `Expression.jsp` | JSP page demonstrating JSP expression tags |
| `index.jsp` | Default landing page |
| `web.xml` | Servlet deployment descriptor |

## Building and Running

```bash
mvn package
```

Deploy the generated `target/*.war` file to Apache Tomcat's `webapps/` directory, then visit:

```
http://localhost:8080/<project-name>/
```

## Requirements

- Java 11+
- Maven
- Apache Tomcat 9+
