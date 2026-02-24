from ll_queue import LLQueue

def main():
    myStack = LLQueue()
    # [FIXED by Claude] Extra parentheses made this a tuple print — was: print(("Is stack empty: ", ...))
    print("Is stack empty: ", myStack.isEmpty())
    myStack.push(65)
    myStack.push(99)
    print("Added 2 items")
    print("Size of stack: ", myStack.length())
    myStack.push(67)
    myStack.push(33)
    print("Added 2 more")
    print("is stack empty: ", myStack.isEmpty())
    print("size of stack:", myStack.length())
    print(myStack.pop())

main()


    
    
