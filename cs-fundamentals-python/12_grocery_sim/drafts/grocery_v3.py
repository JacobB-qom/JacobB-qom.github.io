from qu import Queue
import random


class Checkout:
# adding customers to a queue
    def __init__(self, customer):
        self.cust = customer     
        self.currenttask = None
        self.timeremaining = 0
    def minute(self):
        if self.currenttask != None:
            self.timeremaining -= 1
        if self.timeremaining <=  0:
            self.currenttask = None
    def busy(self):
        if self.currenttask != None:
            return True
        else:
            return False
    def nextCust(self, nextCust):
        self.currenttask = nextCust
        self.timeremaining = random.randrange(5,15) - random.randrange(1,5)

class Task:
    def __init__(self, time):
        self.timestamp = time
        self.cust = 0
    def getStamp(self):
        return self.timestamp
    def getCust(self):
        return self.cust
    def waitTime(self, currenttime):
        return currenttime - self.timestamp
    
def run(minutes, customers):
    checker = Checkout(customers)
    line = Queue()
    wait = []
    for min in range(minutes):
        if newcus():
            task = Task(minutes)
            line.enqueue(task)
            if not checker.busy() and not line.isEmpty():
                next = line.dequeue()
                wait.append(next.waitTime(min))
                checker.nextCust(next)
            checker.minute()
            average = sum(wait)/len(wait)
    print("wait: ", average, "minutes", "customers remaining: ", line.size())
def newcus():
    num = random.randrange(1,100)
    if num == 99:
        return True
    else:
        return False
def main():
    for i in range(10):
        run(190, 40)
main()