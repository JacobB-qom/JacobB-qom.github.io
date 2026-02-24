from TriangleSub import Triangle


def main():
    side1 = 1
    side2 = 2
    side3 = 3
    t = Triangle(1,2,3)
    print(t.getArea())
    print(t.getPerimeter())
    print(t.toString())
    color = "red"
    triangle.setColor(color)
    filled = 1
    isFilled = (filled)
    triangle.isFilled(isFilled)

    if side1 + side2 <= side3 or side1 + side3 <= side2 or side2 + side3 <= side1:
        print("the input cant form a triangle")
        return

    print(t.isFilled())
    print(t.getColor())

    
main()
