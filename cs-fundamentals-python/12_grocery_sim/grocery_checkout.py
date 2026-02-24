# Jacob Brenner
# May 01, 2023
# CS222
# this simulates a self checkout at a grocery store




import random
from qu import Queue
class Checkout:
    def __init__(self, customers):
        self.customer = customers
        self.currentTask = None
        self.timeRemaining = 0

    def tick(self):
        if self.currentTask != None:
            self.timeRemaining -= 1
        if self.timeRemaining <= 0:
            self.currentTask = None

    def busy(self):
        if self.currentTask != None:
            return True
        else:
            return False
        
    def nextInLine(self, new):
        self.currentTask = new
        #5-15 mins below
        self.timeRemaining = new.getCustomer()*random.randrange(300,900)/self.customer

class Task:
    def __init__(self, time):
        self.timestamp = time
        self.customers = 1
    def getStamp(self):
        return self.timestamp
    def getCustomer(self):
        return self.customers
    def wait(self, current):
        return current - self.timestamp
    
def waitline(seconds, customers):
    checkout = Checkout(customers)
    line = Queue()
    waiting = []
    for current in range(seconds):
        if newCustomer():
            task = Task(current)
            line.enqueue(task)
            if not checkout.busy() and not line.isEmpty():
                next = line.dequeue()
                waiting.append(next.wait(current))
                checkout.nextInLine(next)
            checkout.tick()
            average = sum(waiting)/len(waiting)
    print("average wait %6.2f secs %3d customers remaining." \
       % (average, line.size()), "checker took:", task.getStamp(), "seconds")

def newCustomer():
    # when num == 99, a new customer arrived
    num = random.randrange(1,100)
    if num == 99:
        return True
    else:
        return False
def main():
    customers = random.randint(60,300) #1-5 mins
    for i in range(10):
        waitline(600, customers)
main()