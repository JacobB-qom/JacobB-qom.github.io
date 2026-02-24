from node import Node
class LLQueue:
    #first in first out
    def __init__(self):
        self.head = None
        self.tail = None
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
    def length(self):
        current = self.head
        count = 0
        while current != None:
            count += 1
            current = current.getNext()
        return count
    def printList(self):
        current = self.head
        while current != None:
            print(current.getData(), end = " ")
            current = current.getNext()
        print()
