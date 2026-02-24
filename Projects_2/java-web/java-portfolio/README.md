# Java Portfolio — Servlet/JSP Development Portfolio

A large portfolio of Java web development projects demonstrating progressive skill development from basic Servlets to database-backed JSP applications.

## Project Index

### Demo Series (`demo/`, `demo3/`–`demo14/`)
Progressive demonstration projects tracking development of Servlet and JSP skills:

| Directory | Description |
|---|---|
| `demo/` | Basic servlet hello world |
| `demo3/`–`demo9/` | Intermediate servlet demos |
| `demo10/`–`demo14/` | Advanced servlet and JSP demos |

### Named Demos (`Demo1/`, `Demo2/`, `Demo21/`, `Demo22/`)
| Directory | Description |
|---|---|
| `Demo1/` | Loan calculator |
| `Demo2/` | Circle area calculator |
| `Demo21/` / `Demo22/` | Extended calculator demos |

### Algorithm Visualizations (`unit2v1/`–`unit2v3/`)
| Directory | Description |
|---|---|
| `unit2v1/` | Duplicate detection algorithm |
| `unit2v2/` | Maximum finder algorithm |
| `unit2v3/` | Binary search implementation |

### Featured Project: Caesar Cypher (`CaesarCypher/`)
A full-featured Caesar cipher web application with:
- Encryption and decryption via web interface
- MySQL database integration for storing cipher history
- Complete Servlet/JSP architecture

## Building Any Project

```bash
cd <project-directory>
mvn package
```

Deploy the generated `target/*.war` to Apache Tomcat's `webapps/` directory.

## Requirements

- Java 11+
- Maven
- Apache Tomcat 9+
- MySQL (for `CaesarCypher` and database-backed demos)
