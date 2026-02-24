# Quiz App — MySQL-Backed Web Quiz

A web-based quiz application built with Java Servlets, JSP, and a MySQL database backend.

## Contents

| Component | Description |
|---|---|
| `Quis.java` | Main quiz servlet handling question delivery and scoring |
| `QMenu.html` | Quiz selection / menu page |
| `Quis.jsp` | JSP page rendering quiz questions |
| MySQL connector JAR | Bundled JDBC driver for MySQL connectivity |

## Building and Running

```bash
mvn package
```

1. Set up a MySQL database and import the quiz schema.
2. Update the JDBC connection URL, username, and password in `Quis.java`.
3. Deploy `target/*.war` to Apache Tomcat's `webapps/` directory.
4. Visit `http://localhost:8080/<project-name>/QMenu.html`.

## Requirements

- Java 11+
- Maven
- Apache Tomcat 9+
- MySQL database
