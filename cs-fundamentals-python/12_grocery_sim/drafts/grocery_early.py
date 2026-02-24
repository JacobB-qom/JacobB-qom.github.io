from qu import Queue
import random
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
        self.timeRemaining = new.getCustomer()*900/self.customer

    def stamp(self, time):
        self.timestamp = time
    def getStamp(self):
        return self.timestamp
    def getCustomer(self):
        return self.customer
    def wait(self, current):
        return current - self.timestamp

def run(time, customers):
    checkout = Checkout(customers)
    line = Queue()
    wait1 = random.randrange(1,5)
    waiting = []
    check = random.randrange(5,15)
    for min in range(time):
        if check == 15:
            line.enqueue(customers)
        if not checkout.busy() and not line.isEmpty():
            waiting.append(line.dequeue())
        checkout.tick()
    average = sum(waiting)/len(waiting)
    print(average)
    
def main():
    for i in range(10):
        run(1000,10)
main()