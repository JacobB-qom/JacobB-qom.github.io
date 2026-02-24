from node import Node
class LLStack:
    def __init__(self):
        self.head = None

    def isEmpty(self):
        return self.head == None

    def push(self, item):
        temp = Node(item)
        temp.setNext(self.head)
        self.head = temp

    def pop(self):
       item = self.head.getData()
       self.head = self.head.getNext()
       return item

    def peek(self):
       return self.head.getData()

    def size(self):
        current = self.head
        count = 0
        while current != None:
            count += 1
            current = current.getNext()
        return count