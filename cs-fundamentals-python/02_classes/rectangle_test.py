from rectangle import Rectangle

def main():

    width = int(input("width: "))
    height = int(input("height: "))
    area = Rectangle(width, height)
    perimeter = Rectangle(width, height)
    print("Area: " , area.getArea())
    print("Perimeter: " , perimeter.getPerimeter())

main()
    
