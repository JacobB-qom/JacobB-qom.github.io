# Database HW — JDBC Baby Names

A Java homework assignment querying and populating a database of baby names using JDBC.

## Files

| Component | Description |
|---|---|
| `BabyNames.java` | Executes JDBC queries against the baby names database |
| `BabyNamesPopulateDB.java` | Seeds / populates the database with baby names data |

## Building and Running

This project uses Maven:

```bash
mvn package
```

Run the population script first, then run the query script:

```bash
java -cp target/<jar> BabyNamesPopulateDB
java -cp target/<jar> BabyNames
```

> **Note:** Update the JDBC connection string with your database credentials before running.

## Requirements

- Java 11+
- Maven
- MySQL or compatible database
