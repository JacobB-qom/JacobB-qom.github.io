from node import Node

class UnorderedList:
    def __init__(self):
        self.head = None

    def isEmpty(self):
        return self.head == None

    def add(self, item):
        temp = Node(item)
        temp.setNext(self.head)
        self.head = temp

    def size(self):
        current = self.head
        count = 0
        while current != None:
            count += 1
            current = current.getNext()
        return count

    def search(self, item):
        current = self.head
        found = False
        while current != None and not found:
            if current.getData() == item:
                found = True
            else:
                current = current.getNext()
        return found

    def remove(self, item):
        # [FIXED by Claude]
        # Original issue: the else branch was `previous.setNext(current.getNext())`
        #   which modifies the list instead of advancing the traversal pointers.
        #   It also crashes with AttributeError when previous is None (i.e. on
        #   the first node), and creates an infinite loop because current never moves.
        # Fix applied: else branch now advances both previous and current forward.
        current = self.head
        previous = None
        found = False
        while not found:
            if current.getData() == item:
                found = True
            else:
                previous = current
                current = current.getNext()
        if previous == None:
            self.head = current.getNext()
        else:
            previous.setNext(current.getNext())
