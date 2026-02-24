# Java Fundamentals

A collection of Java programming assignments covering core concepts: object-oriented design, file I/O, GUI programming, control flow, and data processing.

**Tech Stack:** Java, Swing (JOptionPane), OOP

---

## Projects

| Project | Description |
|---------|-------------|
| **dice** | Multi-sided die class with encapsulation, random number generation, and a test driver |
| **example5** | Hotel occupancy calculator with multi-floor input, validation, and occupancy rate reporting |
| **example6** | Number guessing game with random generation, hints, and attempt tracking |
| **milesPerGallon** | GUI-based MPG calculator using Swing's JOptionPane dialogs |
| **programAssignmentCH04** | Running total tracker that records min/max values from user input until sentinel (-99) |
| **restaraunt** | Restaurant bill calculator with tax and tip computation |
| **FinalProject** | Super Bowl data lookup application using file I/O — reads from text files, supports team/year queries |
| **cellphone** | CellPhone data class with manufacturer, model, and price fields — demonstrates JavaBean pattern |
| **Chapter06 / ProgramAssignmentCH06** | Temperature conversion class (Fahrenheit → Celsius, Kelvin) with test driver |
| **Chapter06EC / ProgramAssignmentCH06EC** | Roulette pocket color lookup class (red/black/green) with test driver |
| **ProgramAssignmentCh03** | Shipping cost calculator with tiered distance and weight pricing |
| **programAssignmentCH02** | Energy drink customer statistics calculator |
| **programAssignmentCH05** | Hospital bill calculator broken into methods for stay charges and miscellaneous fees |
| **Company** | Tiered discount pricing calculator |
| **Contribution** | Retirement contribution display for multiple percentage rates |
| **discount** | Simple discount calculator |
| **classexample4** | Coin flip and speed conversion table demonstrations |
| **extraCreditCH04** | Color guessing game |

---

## Running a Project

Each project is a standalone Java program. To compile and run from the command line:

```bash
cd <ProjectName>/src
javac <MainFile>.java
java <MainFile>
```

For module-based projects:
```bash
cd <ProjectName>
javac -d out src/module-info.java src/<package>/<File>.java
java --module-path out -m <module>/<main.class>
```

---

## Concepts Demonstrated

- Object-oriented design (encapsulation, classes, constructors, getters/setters)
- File I/O with Scanner and file reading
- GUI programming with `javax.swing.JOptionPane`
- Control flow (loops, conditionals, sentinel values)
- Random number generation
- Input validation
- Method decomposition
- Java module system basics
