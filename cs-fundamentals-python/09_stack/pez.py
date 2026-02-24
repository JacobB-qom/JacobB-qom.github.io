from stack import Stack
import random

def main():
    pez = Stack()
    colors = ["red", "yellow", "blue", "orange", "purple"]
    print("Here are the colors as they come out of the pez dispenser: ")
    numPez = 0
    for count in range(10):
        colorNum = random.randint(0, 4)
        color = colors[colorNum]
        print(color)
        if color != "yellow":
            pez.push(color)
            numPez += 1

        print("Here are the colors in reverse order, minus yellow")
    for count in range(numPez):
         print(pez.pop())
main()
