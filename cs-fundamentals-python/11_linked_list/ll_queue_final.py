from node import Node
# Jacob Brenner
# CS222
# Using a slightly modified version of the add method from the ordered list, the linked list now functions as a queue
# None shows up after the printlist in the test, i dont know why
class LLQueue:
    def __init__(self):
        self.head = None
    def isEmpty(self):
        return self.head == None
    def enqueue(self, item):
        current = self.head
        previous = None
        stop = False
        while current != None and not stop:
            if current.getData() == None:
                stop = True
            else:
                previous = current
                current = current.getNext()
        temp = Node(item)
        if previous == None:
            temp.setNext(self.head)
            self.head = temp
        else:
            temp.setNext(current)
            previous.setNext(temp)
    def dequeue(self):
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