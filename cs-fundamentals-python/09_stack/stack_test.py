from stack import Stack

def main():
    s = Stack()
    print("is s empty?", s.isEmpty())
    s.push(4)
    s.push("dog")
    print("after two pushes whats on top?", s.peek())
    s.push(True)
    print("After another push how mnay are in the stack?", s.size())
    print("Check if empty:", s.isEmpty())
    s.push(8.4)
    print("Another push then pop: ", s.pop())
    print("Another pop:", s.pop())
    print("Check size again: ", s.size())

main()
