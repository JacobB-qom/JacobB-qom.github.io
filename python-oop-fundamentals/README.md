# Python OOP Fundamentals

A comprehensive demonstration of Object-Oriented Programming (OOP) concepts in Python, featuring geometric shapes and animal inheritance hierarchies.

## Overview

This project showcases core OOP principles including inheritance, encapsulation, method overriding, and polymorphism through practical examples of geometric objects and animal classifications. The code illustrates best practices for class design and the use of the `super()` function in Python.

## Tech Stack

- **Language**: Python 3
- **Paradigm**: Object-Oriented Programming (OOP)
- **Concepts**: Inheritance, Encapsulation, Polymorphism, Method Overriding

## Features

### Geometric Objects Module
**Base Class: GeometricObject**
- Color property with getter/setter methods
- Fill status tracking
- String representation (`__str__` method)
- Private attributes with double underscore naming convention

**Circle Subclass**
- Extends GeometricObject
- Radius manipulation (getter/setter)
- Geometric calculations:
  - Area: πr²
  - Diameter: 2r
  - Perimeter: 2πr
- Method overriding for custom string representation
- Uses `math` module for precise calculations

**Rectangle Subclass**
- Extends GeometricObject
- Width and height properties with getters/setters
- Area and perimeter calculations
- Flexible initialization with default values

### Animal Inheritance Hierarchy
**Base Class: Animals**
- Common properties: legs, domestic status, tail, mammal classification
- Methods: `isMammal()`, `isDomestic()`
- Demonstrates shared behavior across subclasses

**Dogs Subclass**
- Inherits from Animals
- Overrides `isMammal()` method
- Calls superclass method using `super()`

**Cows Subclass**
- Inherits from Animals
- Custom method for checking legs and tail
- Demonstrates inheritance of parent properties

## Project Structure

```
python-oop-fundamentals/
├── GeometricObject.py    # Base class for geometric shapes
├── CircleSub.py          # Circle subclass with calculations
├── RectangleSub.py       # Rectangle subclass
├── Animals.py            # Animal inheritance example
└── GeoTest.py            # Test script demonstrating usage
```

## How to Run

1. **Run the Test Script**
   ```bash
   python GeoTest.py
   ```

2. **Sample Output**
   ```
   A circle Color: green and filled: True radius: 1.5
   the radius is 1.5
   the area is 7.0685834705770345
   the diameter is 3.0
   Color: green and filled: True radius 1.5
   A rectangle Color: green and filled: True width: 2 height: 4
   Color: green and filled: True width: 2 height: 4
   the area is 8
   the perimeter is 12
   ```

3. **Run Animal Examples**
   ```bash
   python Animals.py
   ```

4. **Interactive Usage**
   ```python
   from CircleSub import Circle
   from RectangleSub import Rectangle

   # Create objects
   circle = Circle(5)
   rectangle = Rectangle(4, 6)

   # Access properties and methods
   print(circle.getArea())      # 78.53981633974483
   print(rectangle.getPerimeter())  # 20

   # Override parent behavior
   print(circle)                # Full description with color and radius
   ```

## Key OOP Concepts Demonstrated

### Inheritance
- Single inheritance: Circle and Rectangle extend GeometricObject
- Dogs and Cows extend Animals base class
- Code reuse through parent class functionality

### Encapsulation
- Private attributes: `__color`, `__filled`, `__radius`, `__width`, `__height`
- Controlled access via getter/setter methods
- Data protection through naming conventions

### Polymorphism
- `__str__` method overridden in subclasses
- Different implementations while maintaining interface consistency
- Objects behave differently based on their class type

### Method Overriding
- Subclasses override parent methods to provide specialized behavior
- `super()` used to call parent method implementations
- Demonstrates proper override patterns

### Encapsulation & Access Control
- Double underscore prefix for private attributes
- Name mangling prevents external direct access
- Getter/setter methods control property modification

## Usage Examples

### Circle Example
```python
from CircleSub import Circle

# Create a circle with radius 2.5
c = Circle(2.5)

# Access properties
print(c.getRadius())      # 2.5
print(c.getArea())        # 19.634954084936208
print(c.getDiameter())    # 5.0
print(c.getPerimeter())   # 15.707963267948966

# Change properties
c.setRadius(3)
print(c.getArea())        # 28.274333882308138

# String representation
print(c)                  # Color: green and filled: True radius: 3
```

### Rectangle Example
```python
from RectangleSub import Rectangle

# Create a rectangle
r = Rectangle(4, 5)

# Calculate properties
print(r.getArea())        # 20
print(r.getPerimeter())   # 18

# Modify and recalculate
r.setWidth(6)
r.setHeight(8)
print(r.getArea())        # 48
```

## Learning Outcomes

- Understanding class hierarchy and inheritance
- Implementing encapsulation with private attributes
- Using `super()` for parent class method calls
- Method overriding and polymorphism
- Mathematical calculations in OOP context
- Writing clean, maintainable Python code

## Notes

- All classes follow Python naming conventions (PEP 8)
- Private attributes use name mangling (double underscore)
- Geometric calculations use the `math` module for precision
- Test file demonstrates proper object instantiation and method usage
