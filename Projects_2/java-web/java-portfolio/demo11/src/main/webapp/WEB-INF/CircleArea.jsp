<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<html>
<head>
    <title>Circle Area</title>
</head>
<body>

  public Circle(double radius) {
        super("red", false);
        this.radius = radius;
    }

    /** Return radius */
    <%! public double getRadius() {
        return radius;
    }

    /** Set a new radius */
     public double setRadius(double radius) {
        this.radius = radius;
    }

     @Override /** Return area */
    public double getArea() {
        return radius * radius * Math.PI;
    }

    /** Return diameter */
    public double getDiameter() {
        return 2 * radius;
    }

    @Override /** Return perimeter */
    public double getPerimeter() {
        return 2 * radius * Math.PI;
    }

    /* Print the circle info */
    public String printCircle() {
        System.out.println("The circle is created " + getDateCreated() +
                " and the radius is " + radius);
    }


} %>

</body>
</html>
