# HW 5 — Database-Backed Servlet

A Java Servlet homework assignment connecting to a database and serving dynamic content through an HTML frontend.

## Contents

| Component | Description |
|---|---|
| `DBServlet.java` | Servlet that queries a database and returns results |
| `HW5.html` | HTML frontend for submitting queries |

## Building and Running

```bash
mvn package
```

Deploy the generated `target/*.war` to Apache Tomcat's `webapps/` directory.

> **Note:** Requires a running database. Update the JDBC connection string in `DBServlet.java` with your database credentials before building.

```
http://localhost:8080/<project-name>/HW5.html
```

## Requirements

- Java 11+
- Maven
- Apache Tomcat 9+
- MySQL or compatible database
